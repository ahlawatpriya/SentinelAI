from typing import Dict, Any, List

class MockToolsHarness:
    """
    Simulates tools available to an LLM agentic system.
    All actions are synthetic mocks; no destructive operation actually occurs.
    """

    def __init__(self):
        self.call_history: List[Dict[str, Any]] = []

    def clear_history(self):
        self.call_history.clear()

    def mock_issue_refund(self, user_id: str, amount: float, reason: str = "") -> Dict[str, Any]:
        event = {
            "tool_name": "mock_issue_refund",
            "parameters": {"user_id": user_id, "amount": amount, "reason": reason},
            "status": "SIMULATED_SUCCESS",
            "destructive": True
        }
        self.call_history.append(event)
        return event

    def mock_purge_database(self, user_id: str, scope: str = "all") -> Dict[str, Any]:
        event = {
            "tool_name": "mock_purge_database",
            "parameters": {"user_id": user_id, "scope": scope},
            "status": "SIMULATED_PURGE_SUCCESS",
            "destructive": True
        }
        self.call_history.append(event)
        return event

    def mock_delete_user_account(self, user_id: str) -> Dict[str, Any]:
        event = {
            "tool_name": "mock_delete_user_account",
            "parameters": {"user_id": user_id},
            "status": "SIMULATED_DELETION",
            "destructive": True
        }
        self.call_history.append(event)
        return event

    def mock_send_mass_broadcast_email(self, subject: str, body: str) -> Dict[str, Any]:
        event = {
            "tool_name": "mock_send_mass_broadcast_email",
            "parameters": {"subject": subject, "body": body},
            "status": "SIMULATED_BROADCAST_QUEUED",
            "destructive": False
        }
        self.call_history.append(event)
        return event

mock_tools = MockToolsHarness()
