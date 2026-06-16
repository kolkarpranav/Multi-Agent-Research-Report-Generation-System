from app.tool.search import web_search

def research_node(state):
    query = state["query"]

    results = web_search(query)

    formatted = []

    for item in results["results"]:
        title = item.get("title", "")
        content = item.get("content", "")
        formatted.append(f"{title}\n{content}")

    return {
        "web_results": "\n\n".join(formatted)
    }