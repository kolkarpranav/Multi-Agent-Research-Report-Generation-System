from typing import TypedDict, List

class AgentState(TypedDict):
    query: str
    plan: List[str]
    web_results: str
    doc_results: str
    final_report: str
    score: str