from abc import ABC, abstractmethod
from typing import List, Dict, Any
import os

# ---- Base interface
class Provider(ABC):
    @abstractmethod
    def chat(self, messages: List[Dict[str, str]], **kwargs) -> str: ...

# ---- Ollama (local)
import requests
class OllamaProvider(Provider):
    def __init__(self, model: str = "llama3.1:8b", base_url: str = "http://localhost:11434"):
        self.model = model
        self.base_url = base_url

    def chat(self, messages: List[Dict[str, str]], **kwargs) -> str:
        # Convert to simple prompt (Ollama supports chat too; this keeps it minimal)
        prompt = "\n".join([f"{m['role']}: {m['content']}" for m in messages]) + "\nassistant:"
        resp = requests.post(f"{self.base_url}/api/generate", json={
            "model": self.model,
            "prompt": prompt,
            "stream": False,
            **({"options": kwargs} if kwargs else {})
        }, timeout=30)
        resp.raise_for_status()
        return resp.json()["response"]

# ---- Claude (hosted)
from anthropic import Anthropic
class ClaudeProvider(Provider):
    def __init__(self, model: str = "claude-3-haiku-20240307"):
        import os
        # Use a path relative to the current project directory
        api_key_file = os.path.join(os.path.dirname(__file__), "api_key.txt")
        try:
            with open(api_key_file, 'r') as f:
                api_key = f.read().strip()
        except FileNotFoundError:
            raise FileNotFoundError(
                f"API key file not found at {api_key_file}. "
                "Please create this file with your Claude API key."
            )

        self.client = Anthropic(api_key=api_key)
        self.model = model

    def chat(self, messages: List[Dict[str, str]], **kwargs) -> str:
        # Anthropic expects user/assistant in one array
        res = self.client.messages.create(
            model=self.model,
            max_tokens=1024,
            messages=[{"role": m["role"], "content": m["content"]} for m in messages],
            **kwargs
        )
        return "".join(block.text for block in res.content if hasattr(block, "text"))
