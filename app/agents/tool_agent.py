from app.tools.db_tool import get_product_details

def tool_agent(state):
    user_input = state["input"].lower()

    # Detect product name
    if "shirt" in user_input:
        product = "shirt"
    elif "jeans" in user_input:
        product = "jeans"
    else:
        return {"tool_result": "Product not found"}

    # Call REAL tool
    result = get_product_details(product)

    return {
        "tool_result": result
    }