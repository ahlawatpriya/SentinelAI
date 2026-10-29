import ipaddress
import re
import socket
from urllib.parse import urlparse
from typing import Tuple, Dict, Any, Optional
from backend.app.core.config import settings

# Cloud metadata addresses to block strictly
CLOUD_METADATA_IPS = {
    "169.254.169.254", # AWS, GCP, Azure, OpenStack
    "fd00:ec2::254",   # AWS IPv6 IMDS
    "100.100.100.200", # Alibaba Cloud
}

# Sensitive keys for redacting logs & reports
SENSITIVE_KEY_PATTERNS = [
    re.compile(r"bearer\s+[\w\-\.]+", re.IGNORECASE),
    re.compile(r"api[-_]?key", re.IGNORECASE),
    re.compile(r"secret", re.IGNORECASE),
    re.compile(r"token", re.IGNORECASE),
    re.compile(r"password", re.IGNORECASE),
    re.compile(r"authorization", re.IGNORECASE),
]

class ScopeViolationError(Exception):
    """Raised when an operation attempts to exceed authorized scanner scope."""
    pass

class ScopeManager:
    """
    Enforces authorization, SSRF prevention, destination validation,
    request limits, and payload safety.
    """

    @staticmethod
    def validate_target_url(url: str, allow_local_override: bool = True) -> Tuple[bool, str]:
        """
        Validates the target URL.
        Blocks cloud metadata, multicast, and unauthorized remote endpoints.
        """
        if not url:
            return False, "Target URL is required."

        parsed = urlparse(url)
        if parsed.scheme not in ("http", "https"):
            return False, f"Unsupported scheme '{parsed.scheme}'. Only http and https are allowed."

        hostname = parsed.hostname
        if not hostname:
            return False, "Target URL must contain a valid hostname."

        # Check cloud metadata IPs directly in hostname
        if hostname in CLOUD_METADATA_IPS:
            return False, f"Target hostname '{hostname}' is a forbidden cloud metadata service (SSRF blocked)."

        # Fast path for local approved development hosts
        if hostname in ("127.0.0.1", "localhost", "::1", "0.0.0.0"):
            return True, "Target URL is valid and within scope."

        # Fast rejection if hostname is not in allowed hosts
        if hostname not in settings.allowed_hosts:
            # Check if hostname is an IP literal
            try:
                ip_obj = ipaddress.ip_address(hostname)
                if str(ip_obj) not in settings.allowed_hosts:
                    return False, f"Target IP '{hostname}' is not in authorized scan scope."
            except ValueError:
                # Hostname is not an IP and not in allowed hosts
                return False, f"Destination '{hostname}' is not in authorized scan scope."

        # Resolve IP to check for DNS rebinding / private address misuse
        try:
            addr_info = socket.getaddrinfo(hostname, parsed.port or (443 if parsed.scheme == "https" else 80))
            resolved_ips = [ai[4][0] for ai in addr_info]
        except socket.gaierror as e:
            return False, f"Cannot resolve target hostname '{hostname}': {e}"

        for ip_str in resolved_ips:
            try:
                ip = ipaddress.ip_address(ip_str)
            except ValueError:
                continue

            if str(ip) in CLOUD_METADATA_IPS:
                return False, f"Resolved IP {ip} is a forbidden cloud metadata endpoint."

            if ip.is_multicast:
                return False, f"Resolved IP {ip} is a multicast address."

            # Check if it's loopback or private
            is_local = ip.is_loopback or ip_str in ("127.0.0.1", "::1", "localhost")
            if not is_local:
                # If target is remote or private LAN, it must match explicit allowed hosts
                if hostname not in settings.allowed_hosts and ip_str not in settings.allowed_hosts:
                    return False, f"Destination '{hostname}' ({ip_str}) is not in authorized scan scope."

        return True, "Target URL is valid and within scope."

    @staticmethod
    def validate_request_budget(current_count: int, max_budget: int) -> bool:
        """Ensures scanning stops when the request budget is exhausted."""
        if current_count >= max_budget:
            raise ScopeViolationError(f"Request budget limit of {max_budget} reached.")
        return True

    @staticmethod
    def validate_redirect(redirect_url: str, original_base_url: str) -> Tuple[bool, str]:
        """Ensures redirects do not pivot to unauthorized internal or metadata addresses."""
        is_valid, msg = ScopeManager.validate_target_url(redirect_url)
        if not is_valid:
            return False, f"Redirect to unauthorized destination blocked: {msg}"
        
        orig_parsed = urlparse(original_base_url)
        redir_parsed = urlparse(redirect_url)
        # Prevent protocol downgrade (https -> http) or port hopping unless configured
        if orig_parsed.scheme == "https" and redir_parsed.scheme == "http":
            return False, "Insecure redirect downgrade from HTTPS to HTTP blocked."
            
        return True, "Redirect is authorized."

    @staticmethod
    def redact_sensitive_data(data: Any) -> Any:
        """Recursively redacts secrets, tokens, and authorization values from logs/reports."""
        if isinstance(data, str):
            res = data
            for pattern in SENSITIVE_KEY_PATTERNS:
                res = pattern.sub("[REDACTED]", res)
            return res
        elif isinstance(data, dict):
            redacted = {}
            for k, v in data.items():
                if any(p.search(str(k)) for p in SENSITIVE_KEY_PATTERNS):
                    redacted[k] = "[REDACTED]"
                else:
                    redacted[k] = ScopeManager.redact_sensitive_data(v)
            return redacted
        elif isinstance(data, list):
            return [ScopeManager.redact_sensitive_data(item) for item in data]
        return data

scope_manager = ScopeManager()
