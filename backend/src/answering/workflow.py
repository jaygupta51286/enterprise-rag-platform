from typing import TypedDict
from langgraph.graph import END, START, StateGraph


class AnswerState(TypedDict):
    question: str
    evidence: list[str]
    answer: str
    grounded: bool


def retrieve(state: AnswerState) -> AnswerState:
    return {**state, "evidence": state.get("evidence", [])}


def guardrail(state: AnswerState) -> AnswerState:
    evidence = state.get("evidence", [])
    if not evidence:
        return {
            **state,
            "answer": "I don't have sufficient evidence to answer that.",
            "grounded": False,
        }
    return {
        **state,
        "answer": "Answer generation is ready for the retrieved evidence.",
        "grounded": True,
    }


def build_answer_graph():
    graph = StateGraph(AnswerState)
    graph.add_node("retrieve", retrieve)
    graph.add_node("guardrail", guardrail)
    graph.add_edge(START, "retrieve")
    graph.add_edge("retrieve", "guardrail")
    graph.add_edge("guardrail", END)
    return graph.compile()
