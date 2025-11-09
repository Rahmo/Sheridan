"""Test Ollama API directly to debug the issue"""
import requests
import time

base_url = "http://localhost:11434"
model = "llama3.1:8b"

# Test 1: Using /api/generate (what OllamaProvider uses)
print("Test 1: Using /api/generate endpoint...")
prompt = "user: Explain FastAPI in one sentence\nassistant:"
payload = {
    "model": model,
    "prompt": prompt,
    "stream": False
}

print(f"Sending: {payload}")
start = time.time()
try:
    resp = requests.post(f"{base_url}/api/generate", json=payload, timeout=30)
    elapsed = time.time() - start
    print(f"✓ Response received in {elapsed:.2f}s")
    print(f"Status: {resp.status_code}")
    result = resp.json()
    print(f"Response: {result.get('response', 'NO RESPONSE KEY')[:200]}")
except requests.exceptions.Timeout:
    print(f"✗ Timed out after 30 seconds")
except Exception as e:
    print(f"✗ Error: {e}")

print("\n" + "="*50 + "\n")

# Test 2: Using /api/chat endpoint (alternative)
print("Test 2: Using /api/chat endpoint...")
payload2 = {
    "model": model,
    "messages": [{"role": "user", "content": "Explain FastAPI in one sentence"}],
    "stream": False
}

print(f"Sending: {payload2}")
start = time.time()
try:
    resp = requests.post(f"{base_url}/api/chat", json=payload2, timeout=30)
    elapsed = time.time() - start
    print(f"✓ Response received in {elapsed:.2f}s")
    print(f"Status: {resp.status_code}")
    result = resp.json()
    print(f"Response: {result.get('message', {}).get('content', 'NO CONTENT')[:200]}")
except requests.exceptions.Timeout:
    print(f"✗ Timed out after 30 seconds")
except Exception as e:
    print(f"✗ Error: {e}")
