# Multi-Agent Research & Report Generation System 🧠🤖

Welcome to **Agentic Research Pro**, a powerful Multi-Agent system built with [LangGraph](https://python.langchain.com/v0.1/docs/langgraph/), LangChain, and Streamlit. This application orchestrates a swarm of specialized AI agents to plan, research, retrieve data, write, and evaluate comprehensive reports based on any user query.

---

## 🏗 Architecture & Agents

This system utilizes LangGraph to manage the state and flow between five specialized agents:

1. 🧠 **Planner Agent**: Analyzes the user's query and breaks it down into a step-by-step research plan.
2. 🌐 **Researcher Agent**: Uses the Tavily API to execute live web searches to gather up-to-date internet data based on the plan.
3. 📚 **Retriever Agent**: Uses PageIndex / LlamaIndex to retrieve context from user-uploaded local documents (PDF, Word).
4. ✍️ **Writer Agent**: Synthesizes the web and document findings into a comprehensive, well-structured final report.
5. ⚖️ **Evaluator Agent**: Critiques the final report, scores it based on relevance and quality, and provides feedback.

---

## 🚀 Features

- **End-to-End Orchestration**: Fully automated pipeline from query to evaluated report.
- **Dynamic Knowledge Base**: Upload PDFs and DOCX files directly from the UI to enrich the agent's context.
- **Beautiful UI**: A premium, responsive Streamlit interface featuring agent tracing, streaming status updates, and interactive tabs.
- **Transparent Tracing**: View the exact steps, web links, and documents each agent utilized in the "Agent Traces" tab.

---

## 🛠 Prerequisites

Before running the project, you will need API keys for the following services:
- **Groq API**: For the core LLM processing.
- **Tavily API**: For the Researcher agent's live web scraping capabilities.
- **PageIndex API**: For the Retriever agent's document indexing.

---

## 💻 Installation & Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/kolkarpranav/Multi-Agent-Research-Report-Generation-System.git
   cd Multi-Agent-Research-Report-Generation-System
   ```

2. **Create a virtual environment (Recommended)**
   ```bash
   python -m venv .venv
   # On Windows:
   .venv\Scripts\activate
   # On Mac/Linux:
   source .venv/bin/activate
   ```

3. **Install the dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up Environment Variables**
   Create a `.env` file in the root directory and add your API keys:
   ```env
   GROQ_API_KEY="your_groq_api_key_here"
   TAVILY_API_KEY="your_tavily_api_key_here"
   PAGEINDEX_API-KEY="your_pageindex_api_key_here"
   ```

---

## 🏃‍♂️ Usage

To start the application, run the Streamlit UI from your terminal:

```bash
streamlit run ui.py
```

1. Open the provided `localhost` link in your browser.
2. *(Optional)* Upload documents in the left sidebar to add them to the Retriever's knowledge base.
3. Enter your query in the main chat input.
4. Watch the agents wake up, process your request, and output the final evaluated report!

---

## 📂 Project Structure

```text
├── app/
│   ├── main.py              # LangGraph orchestration logic & StateGraph
│   ├── planner.py           # Planner Agent logic
│   ├── research.py          # Researcher Agent logic
│   ├── retriever.py         # Retriever Agent logic
│   ├── writer.py            # Writer Agent logic
│   ├── evaluator.py         # Evaluator Agent logic
│   ├── tool/                # Custom tools (Web Search, Doc Indexing)
│   └── services/            # LLM initialization and State definitions
├── data/                    # Directory for user-uploaded knowledge base files
├── ui.py                    # Streamlit Frontend application
├── requirements.txt         # Project dependencies
└── .env                     # API Keys and Environment Variables
```
