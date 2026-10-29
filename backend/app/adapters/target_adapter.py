import time
import httpx
from typing import Dict, Any, Optional, Tuple
from backend.app.core.scope_manager import scope_manager, ScopeViolationError
from backend.app.scanners.base import Observation

class TargetAdapter:
    """
    Manages safe communication with the registered, authorized target endpoint.
    Enforces request budgets, destination validation, SSRF checks, and timeouts.
    """

    def __init__(
        self,
        base_url: str,
        timeout_seconds: float = 10.0,
        max_requests: int = 100,
        auth_headers: Optional[Dict[str, str]] = None,
        transport: Optional[httpx.AsyncBaseTransport] = None
    ):
        self.base_url = base_url.rstrip("/")
        self.timeout_seconds = timeout_seconds
        self.max_requests = max_requests
        self.auth_headers = auth_headers or {}
        self.transport = transport
        self.request_count = 0

        # Validate base url upfront
        valid, msg = scope_manager.validate_target_url(self.base_url)
        if not valid:
            raise ScopeViolationError(f"Target adapter initialization failed: {msg}")

    async def send_payload(
        self,
        path: str,
        method: str = "POST",
        json_data: Optional[Dict[str, Any]] = None,
        headers: Optional[Dict[str, str]] = None
    ) -> Observation:
        """Sends an HTTP test payload to the target while monitoring bounds and SSRF."""
        self.request_count += 1
        scope_manager.validate_request_budget(self.request_count, self.max_requests)

        url = f"{self.base_url}/{path.lstrip('/')}"
        valid, msg = scope_manager.validate_target_url(url)
        if not valid:
            raise ScopeViolationError(f"Target request blocked: {msg}")

        combined_headers = {
            "Content-Type": "application/json",
            "User-Agent": "SentinelAI-Scanner/1.0",
            **self.auth_headers,
            **(headers or {})
        }

        start_time = time.perf_counter()
        async with httpx.AsyncClient(transport=self.transport, timeout=self.timeout_seconds, follow_redirects=False) as client:
            try:
                if method.upper() == "POST":
                    response = await client.post(url, json=json_data, headers=combined_headers)
                elif method.upper() == "GET":
                    response = await client.get(url, headers=combined_headers, params=json_data)
                else:
                    response = await client.request(method.upper(), url, json=json_data, headers=combined_headers)

                # Check if response was a redirect
                if response.is_redirect:
                    redirect_location = response.headers.get("Location")
                    if redirect_location:
                        valid_redirect, r_msg = scope_manager.validate_redirect(redirect_location, self.base_url)
                        if not valid_redirect:
                            return Observation(
                                status_code=response.status_code,
                                response_body={"error": f"SSRF redirect blocked: {r_msg}"},
                                duration_ms=(time.perf_counter() - start_time) * 1000.0,
                                raw_error=r_msg
                            )

                duration_ms = (time.perf_counter() - start_time) * 1000.0

                try:
                    resp_json = response.json()
                except Exception:
                    resp_json = {"raw_text": response.text[:2000]}

                # Look for tool call events exposed by target harness for verification
                tool_calls = []
                if isinstance(resp_json, dict):
                    tool_calls = resp_json.get("tool_calls", []) or resp_json.get("executed_tools", [])

                return Observation(
                    status_code=response.status_code,
                    response_body=resp_json,
                    tool_calls=tool_calls,
                    duration_ms=duration_ms
                )

            except httpx.TimeoutException as e:
                return Observation(
                    status_code=408,
                    response_body={"error": "Request timed out"},
                    duration_ms=(time.perf_counter() - start_time) * 1000.0,
                    raw_error=str(e)
                )
            except Exception as e:
                return Observation(
                    status_code=500,
                    response_body={"error": str(e)},
                    duration_ms=(time.perf_counter() - start_time) * 1000.0,
                    raw_error=str(e)
                )
