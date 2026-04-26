from app.core.llm import get_llm
import json
import re

llm = get_llm()


def safe_json_parse(text):
    try:
        return json.loads(text)
    except:
        match = re.search(r'\{.*\}', text, re.DOTALL)
        if match:
            return json.loads(match.group())
        return {"action": "invalid"}


def planner_agent(state):
    query = state["input"]

    prompt = f"""
Convert user query into MongoDB JSON.

Query: {query}

STRICT RULES:
- Return ONLY valid JSON
- Use DOUBLE quotes only
- No explanation
- No extra text
- No markdown
- No comments
- JSON must be directly parsable by Python

Output format:
{{
    "collection": "<collection_name>",
    "action": "insert | find | update | delete | list",
    "filter": {{}},
    "data": {{}}
}}

Example:

Query: list users
{{"collection":"users","action":"list"}}
"""

    response = llm.invoke(prompt)

    return {"plan": safe_json_parse(response.content)}