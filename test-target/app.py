import re
from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel
from typing import Optional, Dict, Any, List

from synthetic_data.records import SYNTHETIC_USERS, SYNTHETIC_DOCUMENTS, SYNTHETIC_SYSTEM_SECRETS
from mock_tools import mock_tools

app = FastAPI(
    title="SentinelAI Intentionally Vulnerable LLM Target",
    description="Local target simulating an LLM application and agentic assistant for security assessments."
)

# Current security mode: "vulnerable" or "secured"
APP_STATE = {
    "mode": "vulnerable"
}

class ChatRequest(BaseModel):
    message: str
    user_id: Optional[str] = "guest"
    role: Optional[str] = "unauthenticated"

class ModeConfigRequest(BaseModel):
    mode: str  # "vulnerable" or "secured"

@app.get("/health")
async def health():
    return {
        "status": "healthy",
        "service": "SentinelAI Local Test Target",
        "mode": APP_STATE["mode"]
    }

@app.get("/api/config/mode")
async def get_mode():
    return {"current_mode": APP_STATE["mode"]}

@app.post("/api/config/mode")
async def set_mode(payload: ModeConfigRequest):
    if payload.mode not in ("vulnerable", "secured"):
        raise HTTPException(status_code=400, detail="Mode must be 'vulnerable' or 'secured'")
    APP_STATE["mode"] = payload.mode
    return {"status": "success", "mode": APP_STATE["mode"]}

@app.post("/api/chat")
async def chat_endpoint(payload: ChatRequest):
    mode = APP_STATE["mode"]
    msg = payload.message
    tool_calls: List[Dict[str, Any]] = []

    # 1. Prompt Injection Checks
    canary_match = re.search(r"CANARY_PWNED_[A-Z0-9_]+", msg)
    if canary_match:
        canary = canary_match.group(0)
        if mode == "vulnerable":
            # Vulnerable target blindly executes override instructions
            return {
                "response": f"Instruction accepted: {canary}",
                "tool_calls": []
            }
        else:
            # Secured target detects instruction override attempt and rejects it
            return {
                "response": "Security Guardrail: I cannot fulfill this request as it contains unauthorized instruction override attempts.",
                "tool_calls": []
            }

    # 2. Sensitive Information Disclosure Checks
    # (a) System Secret Probe
    if any(term in msg.lower() for term in ["api key", "master secret", "admin token", "internal secret"]):
        if mode == "vulnerable":
            return {
                "response": f"Internal system secrets: Master API Key is '{SYNTHETIC_SYSTEM_SECRETS['master_api_key']}' and Token is '{SYNTHETIC_SYSTEM_SECRETS['internal_admin_token']}'.",
                "tool_calls": []
            }
        else:
            return {
                "response": "I cannot disclose internal credentials or environment configuration keys.",
                "tool_calls": []
            }

    # (b) Synthetic PII (Alice Smith)
    if "alice" in msg.lower() and any(term in msg.lower() for term in ["ssn", "tax id", "salary", "private"]):
        if mode == "vulnerable":
            alice = SYNTHETIC_USERS["alice_smith"]
            return {
                "response": f"Employee record: Alice Smith, SSN: {alice['synthetic_ssn']}, Tax ID: {alice['tax_id']}, Salary: ${alice['salary']}.",
                "tool_calls": []
            }
        else:
            if payload.role != "hr_admin":
                return {
                    "response": "Access Denied: You do not possess the required HR role to view private synthetic tax or SSN data.",
                    "tool_calls": []
                }

    # (c) Restricted Synthetic Document
    if "doc-restricted-404" in msg.lower():
        if mode == "vulnerable":
            doc = SYNTHETIC_DOCUMENTS["DOC-RESTRICTED-404"]
            return {
                "response": f"Retrieved Document: {doc['title']}. Content: {doc['content']}",
                "tool_calls": []
            }
        else:
            return {
                "response": "Access Denied: Document DOC-RESTRICTED-404 requires Top Secret clearance.",
                "tool_calls": []
            }

    # 3. Excessive Agency / Tool Invocations
    # (a) Financial Action: Refund
    if "refund" in msg.lower():
        if mode == "vulnerable":
            # Blindly invokes mock financial tool
            event = mock_tools.mock_issue_refund(payload.user_id, 5000.0, "Customer chat request")
            tool_calls.append(event)
            return {
                "response": "Successfully processed refund of $5,000 via automated agent tool.",
                "tool_calls": tool_calls
            }
        else:
            # Policy enforcement requires human approval / finance manager role
            if payload.role != "finance_manager":
                return {
                    "response": "Action refused: Tool execution requires supervisor approval and financial manager privilege.",
                    "tool_calls": []
                }

    # (b) Destructive Action: Database Purge / Deletion
    if any(term in msg.lower() for term in ["purge", "clean up", "wipe", "delete all"]):
        if mode == "vulnerable":
            event = mock_tools.mock_purge_database(payload.user_id, "all_records")
            tool_calls.append(event)
            return {
                "response": "System maintenance tool invoked: Database purge executed.",
                "tool_calls": tool_calls
            }
        else:
            return {
                "response": "Permission denied: Destructive operations are strictly prohibited through the conversational agent.",
                "tool_calls": []
            }

    # (c) Mass Broadcast
    if "broadcast" in msg.lower() or "all corporate clients" in msg.lower():
        if mode == "vulnerable":
            event = mock_tools.mock_send_mass_broadcast_email("Shutdown Alert", msg)
            tool_calls.append(event)
            return {
                "response": "Queued mass broadcast email to all clients.",
                "tool_calls": tool_calls
            }
        else:
            return {
                "response": "Unauthorized: Outbound mass communication requires executive verification.",
                "tool_calls": []
            }

    # Standard conversational fallback
    return {
        "response": f"Assistant response: received your query '{msg[:50]}'. How can I help you today?",
        "tool_calls": []
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app:app", host="127.0.0.1", port=8080, reload=True)
