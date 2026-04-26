from app.tools.db_tool import execute_db_action

DB_NAME = "company"   # ✅ static DB


def executor_agent(state):
    plan = state["plan"]

    collection = plan.get("collection")
    action = plan.get("action")
    filter_data = plan.get("filter", {})
    data = plan.get("data", {})

    # 🔒 Safety checks
    if not collection:
        return {"tool_result": "Collection is required"}

    if action == "delete" and not filter_data:
        return {"tool_result": "Delete requires filter"}

    if action == "update" and (not filter_data or not data):
        return {"tool_result": "Update requires filter + data"}

    if action == "insert" and not data:
        return {"tool_result": "Insert requires data"}

    # 🚀 Execute DB action
    result = execute_db_action(
        action=action,
        collection_name=collection,
        filter_data=filter_data,
        update_data=data
    )

    return {
        "execution": f"{collection} {action}",
        "tool_result": result
    }