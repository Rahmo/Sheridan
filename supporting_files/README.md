# Supporting Test Files

This folder contains test scripts to verify and debug the LLM orchestrator components.

## Test Scripts

### 1. `test_providers.py`
Tests the provider classes directly (Ollama and Claude) to verify they can connect and respond.

**Run:**
```bash
python supporting_files/test_providers.py
```

**What it tests:**
- Ollama connection and model availability
- Claude API key loading
- Basic chat functionality for both providers

---

### 2. `test_ollama_direct.py`
Tests Ollama API endpoints directly to debug connection issues.

**Run:**
```bash
python supporting_files/test_ollama_direct.py
```

**What it tests:**
- `/api/generate` endpoint (used by OllamaProvider)
- `/api/chat` endpoint (alternative)
- Response times and error handling

---

### 3. `test_api.py`
Tests the FastAPI `/chat` endpoint to verify the full API works end-to-end.

**Run:**
```bash
python supporting_files/test_api.py
```

**What it tests:**
- FastAPI server is running and responding
- Request/response flow through the API
- Provider selection and routing

**Prerequisites:**
- FastAPI server must be running: `uvicorn app:app --reload`

---

### 4. `test_claude_models.py`
Tests which Claude models are available with your API key.

**Run:**
```bash
python supporting_files/test_claude_models.py
```

**What it tests:**
- Tests multiple Claude model versions
- Shows which models are accessible with your API key
- Helps identify the correct model name to use

**Prerequisites:**
- `api_key.txt` file must exist with valid Claude API key

---

## Quick Test Sequence

To verify everything is working:

1. **Test Ollama:**
   ```bash
   python supporting_files/test_ollama_direct.py
   ```

2. **Test Providers:**
   ```bash
   python supporting_files/test_providers.py
   ```

3. **Start FastAPI Server:**
   ```bash
   uvicorn app:app --reload
   ```

4. **Test API (in another terminal):**
   ```bash
   python supporting_files/test_api.py
   ```

---

## Troubleshooting

### Ollama Issues
- Make sure Ollama is running: `ollama serve`
- Verify model is downloaded: `ollama pull llama3.1:8b`

### Claude Issues
- Ensure `api_key.txt` exists in project root
- Run `test_claude_models.py` to find valid model names
- Check API key has proper permissions

### API Issues
- Verify FastAPI server is running on port 8000
- Check server logs for errors
- Ensure no firewall blocking localhost:8000
