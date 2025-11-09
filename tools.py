from typing import Dict, Any, Callable
import json, re, datetime

ToolFn = Callable[[Dict[str, Any]], Dict[str, Any]]

def get_time_tool(args: Dict[str, Any]) -> Dict[str, Any]:
    return {"now": datetime.datetime.now().isoformat()}

TOOLS: Dict[str, ToolFn] = {
    "get_time": get_time_tool,
}

def maybe_call_tool(text: str) -> Dict[str, Any] | None:
    """
    Convention: the model returns a JSON block like:
    {"tool_name":"get_time","args":{}}
    We detect it and execute locally.
    """
    try:
        match = re.search(r"\{.*\"tool_name\".*\}", text, flags=re.S)
        if not match:
            return None
        payload = json.loads(match.group(0))
        tool = TOOLS.get(payload.get("tool_name"))
        if not tool:
            return {"error": "unknown_tool"}
        return tool(payload.get("args", {}))
    except Exception as e:
        return {"error": str(e)}
