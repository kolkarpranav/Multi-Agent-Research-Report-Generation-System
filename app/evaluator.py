from app.services.llm import llm

def evaluator_node(state):
    query = state["query"]
    report = state["final_report"]

    prompt = f"""
    Evaluate this report based on:

    1. Relevance to user query
    2. Completeness
    3. Clarity
    4. Hallucination Risk
    5. Overall Score out of 10

    User Query:
    {query}

    Report:
    {report}

    Return clean structured evaluation.
    """

    response = llm.invoke(prompt)

    return {
        "score": response.content
    }