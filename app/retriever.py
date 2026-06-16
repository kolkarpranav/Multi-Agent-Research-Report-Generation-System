from app.tool.pageindextool import retrieve_docs

def retriever_node(state):
    query = state["query"]

    docs = retrieve_docs(query)

    return {
        "doc_results": docs
    }