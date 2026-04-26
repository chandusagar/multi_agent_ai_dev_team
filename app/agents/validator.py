ALLOWED_ACTIONS = ["insert", "find", "update", "delete", "list"]

def validate_plan(state):
    plan = state["plan"]

    if plan.get("action") not in ALLOWED_ACTIONS:
        return {"error": "Invalid action"}

    if not plan.get("database") or not plan.get("collection"):
        return {"error": "Missing database or collection"}

    # Prevent dangerous deletes
    if plan.get("action") == "delete" and not plan.get("filter"):
        return {"error": "Delete requires filter"}

    return {"validated": True}