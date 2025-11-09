"""Test the FastAPI endpoint directly"""
import requests

url = "http://localhost:8000/chat"
payload = {
    "messages": [{"role": "user", "content": "Explain FastAPI in one sentence"}],
    "provider": "local",
    "force_tools": False
}

print("Sending request to API...")
try:
    response = requests.post(url, json=payload, timeout=30)
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")
except requests.exceptions.ConnectionError:
    print("ERROR: Cannot connect to http://localhost:8000")
    print("Make sure FastAPI is running with: uvicorn app:app --reload")
except requests.exceptions.Timeout:
    print("ERROR: Request timed out after 30 seconds")
    print("Check if Ollama is responding slowly")
except Exception as e:
    print(f"ERROR: {e}")
