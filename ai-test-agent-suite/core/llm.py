class MockLLM:
    """A mock LLM adapter.

    In production, replace this class with a real LLM client.
    The interface is intentionally simple so agents can be migrated easily.
    """

    def generate(self, prompt: str) -> str:
        return f"[MOCK_LLM_RESPONSE]\nPrompt length: {len(prompt)} chars"
