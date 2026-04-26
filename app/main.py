from fastapi import FastAPI
from app.graph.workflow import build_graph

app = FastAPI()

graph = build_graph()

@app.get("/ask")
def ask(query: str):
    result = graph.invoke({
        "input": query
    })

    return {
        "plan": result.get("plan"),
        "execution": result.get("execution"),
        "tool_result": result.get("tool_result")
    }