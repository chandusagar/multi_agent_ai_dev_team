from langgraph.graph import StateGraph, END
from typing import TypedDict

from app.agents.planner import planner_agent
from app.agents.validator import validate_plan
from app.agents.executor import executor_agent


class AgentState(TypedDict):
    input: str
    plan: dict
    validated: bool
    error: str
    tool_result: dict


def build_graph():
    workflow = StateGraph(AgentState)

    workflow.add_node("planner", planner_agent)
    workflow.add_node("validator", validate_plan)
    workflow.add_node("executor", executor_agent)

    workflow.set_entry_point("planner")

    workflow.add_edge("planner", "validator")
    workflow.add_edge("validator", "executor")
    workflow.add_edge("executor", END)

    return workflow.compile()