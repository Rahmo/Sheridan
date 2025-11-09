"""Quick test script to debug provider issues"""
import requests
from providers import OllamaProvider, ClaudeProvider

def test_ollama():
    print("Testing Ollama connection...")
    try:
        # Check if Ollama is running
        resp = requests.get("http://localhost:11434/api/tags", timeout=5)
        print(f"✓ Ollama is running")
        print(f"Available models: {resp.json()}")
        
        # Test chat
        provider = OllamaProvider()
        result = provider.chat([{"role": "user", "content": "Say hello"}])
        print(f"✓ Ollama chat works: {result[:100]}")
    except requests.exceptions.ConnectionError:
        print("✗ Ollama is NOT running on localhost:11434")
        print("  Start Ollama with: ollama serve")
    except Exception as e:
        print(f"✗ Ollama error: {e}")

def test_claude():
    print("\nTesting Claude connection...")
    try:
        provider = ClaudeProvider()
        print("✓ Claude API key loaded")
        # Uncomment to test actual API call (costs money)
        # result = provider.chat([{"role": "user", "content": "Say hello"}])
        # print(f"✓ Claude chat works: {result[:100]}")
    except FileNotFoundError as e:
        print(f"✗ {e}")
    except Exception as e:
        print(f"✗ Claude error: {e}")

if __name__ == "__main__":
    test_ollama()
    test_claude()
