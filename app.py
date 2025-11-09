from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Dict
from router import Router
from tools import maybe_call_tool

app = FastAPI(title="Local+Cloud LLM Orchestrator")
router = Router()

class Msg(BaseModel):
    role: str
    content: str

class ChatReq(BaseModel):
    messages: List[Msg]
    provider: str | None = None
    force_tools: bool = False

@app.post("/chat")
def chat(req: ChatReq):
    try:
        provider = router.providers.get(req.provider) if req.provider else router.pick([m.dict() for m in req.messages])
        reply = provider.chat([m.dict() for m in req.messages])

        # Optional simple tool loop: if model emits a tool call JSON, execute and return both
        tool_result = maybe_call_tool(reply) if req.force_tools else None
        if tool_result:
            # Feed the tool result back to the same provider for final answer
            msgs = req.messages + [Msg(role="assistant", content=reply), Msg(role="user", content=f"TOOL_RESULT: {tool_result}")]
            final = provider.chat([m.dict() for m in msgs])
            return {"provider": provider.__class__.__name__, "reply": final, "tool_result": tool_result}

        return {"provider": provider.__class__.__name__, "reply": reply}
    except Exception as e:
        return {"error": str(e), "type": type(e).__name__}
