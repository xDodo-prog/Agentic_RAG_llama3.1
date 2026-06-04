from langgraph.graph import StateGraph, START, END

from state import AgentState
from nodes import (
    route_question_node,
    retrieve_node,
    grade_documents_node,
    web_search_node,
    generate_node,
    evaluation_answer_node,
)


def route_after_router(state):
    if state["route"] == "web_search":
        return "web_search"
    return "retrieve"


def route_after_grading(state):
    if state["decision"] == "web_search":
        return "web_search"
    return "generate"


def route_after_evaluation(state):
    decision = state.get("decision", "accept")
    attempts = state.get("attempts", 0)

    print(f"Evaluation decision: {decision}, attempts: {attempts}")

    if decision == "accept":
        return "accept"

    if attempts >= 2:
        return "accept"

    if decision == "web_search":
        return "web_search"

    if decision == "retry":
        return "retry"

    return "accept"


graph_builder = StateGraph(AgentState)

graph_builder.add_node("route_question", route_question_node)
graph_builder.add_node("retrieve", retrieve_node)
graph_builder.add_node("grade_documents", grade_documents_node)
graph_builder.add_node("web_search", web_search_node)
graph_builder.add_node("generate", generate_node)
graph_builder.add_node("evaluate_answer", evaluation_answer_node)

graph_builder.add_edge(START, "route_question")

graph_builder.add_conditional_edges(
    "route_question",
    route_after_router,
    {
        "retrieve": "retrieve",
        "web_search": "web_search",
    }
)


graph_builder.add_edge("retrieve", "grade_documents")

graph_builder.add_conditional_edges(
    "grade_documents",
    route_after_grading,
    {
        "generate": "generate",
        "web_search": "web_search",
    }
)

graph_builder.add_edge("web_search", "generate")
graph_builder.add_edge("generate", "evaluate_answer")

graph_builder.add_conditional_edges(
    "evaluate_answer",
    route_after_evaluation,
    {
        "accept": END,
        "retry": "generate",
        "web_search": "web_search",
    }
)

graph = graph_builder.compile()


def run_graph(question: str):
    return graph.invoke({
        "question": question,
        "route": "",
        "documents": [],
        "context": "",
        "answer": "",
        "evaluation": "",
        "decision": "",
        "attempts": 0,
    })
