from app.services.llm import llm

def planner_node(state):
    query = state["query"]

    prompt = f"""
    Break this user request into clear research steps:
    {query}

    Return only bullet points.
    """

    response = llm.invoke(prompt)

    steps = response.content.split("\n")
    clean_steps = [s.strip("- ").strip() for s in steps if s.strip()]

    return {"plan": clean_steps}