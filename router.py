from typing import List, Dict
from providers import OllamaProvider, ClaudeProvider, Provider

class Router:
    def __init__(self):
        self.providers: dict[str, Provider] = {
            "local": OllamaProvider(),
            "claude": ClaudeProvider(),
        }

    def pick(self, messages: List[Dict[str, str]]) -> Provider:
        user_text = " ".join(m["content"] for m in messages if m["role"] == "user").lower()
        # Heuristics: force local for privacy/offline; use Claude for long reasoning
        if "offline" in user_text or "private" in user_text:
            return self.providers["local"]
        if len(user_text) > 1200 or "detailed plan" in user_text:
            return self.providers["claude"]
        return self.providers["local"]
