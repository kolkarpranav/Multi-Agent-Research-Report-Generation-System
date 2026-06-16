import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from langgraph.graph import StateGraph, END
from app.services.state import AgentState

from app.planner import planner_node
from app.research import research_node
from app.retriever import retriever_node
from app.writer import writer_node
from app.evaluator import evaluator_node

builder = StateGraph(AgentState)

builder.add_node("planner", planner_node)
builder.add_node("research", research_node)
builder.add_node("retriever", retriever_node)
builder.add_node("writer", writer_node)
builder.add_node("evaluator", evaluator_node)

builder.set_entry_point("planner")

builder.add_edge("planner", "research")
builder.add_edge("research", "retriever")
builder.add_edge("retriever", "writer")
builder.add_edge("writer", "evaluator")
builder.add_edge("evaluator", END)

graph = builder.compile()

if __name__ == "__main__":
    query = input("Enter query: ")

    result = graph.invoke({"query": query})

    print("\nFINAL REPORT:\n")
    print(result.get("final_report", "").encode("utf-8", "replace").decode("utf-8"))

    print("\nEVALUATION:\n")
    print(result.get("score", "").encode("utf-8", "replace").decode("utf-8"))