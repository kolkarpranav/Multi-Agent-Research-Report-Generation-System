from app.services.llm import llm

def writer_node(state):
    query = state["query"]
    web_data = state["web_results"]
    doc_data = state["doc_results"]

    prompt = f"""
    You are a professional research analyst.

    User Query:
    {query}

    Web Findings:
    {web_data}

    Document Findings:
    {doc_data}

    Write a clean professional report with:

    1. Executive Summary
    2. Key Insights
    3. Important Trends
    4. Final Conclusion
    """

    response = llm.invoke(prompt)

    return {
        "final_report": response.content
    }