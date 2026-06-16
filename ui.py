import streamlit as st
import os
import sys

# Ensure the app module can be imported
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from app.main import graph

st.set_page_config(
    page_title="Agentic Research Pro",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for Premium Design
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.gradient-text {
    background: linear-gradient(90deg, #bb86fc 0%, #03dac5 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    font-weight: 800;
    font-size: 3rem;
    margin-bottom: 0px;
    padding-bottom: 0px;
}

.subtext {
    color: #a0a0a0;
    font-size: 1.1rem;
    margin-top: 0px;
    padding-top: 5px;
    margin-bottom: 30px;
}

div.stTabs [data-baseweb="tab-list"] {
    gap: 24px;
}

div.stTabs [data-baseweb="tab"] {
    height: 50px;
    white-space: pre-wrap;
    background-color: transparent;
    border-radius: 4px;
    color: #e0e0e0;
    font-size: 1.1rem;
    font-weight: 600;
}

div.stTabs [aria-selected="true"] {
    color: #bb86fc;
}

.stStatusWidget {
    border: 1px solid rgba(187, 134, 252, 0.3);
    border-radius: 8px;
    background: rgba(30, 30, 30, 0.6);
    backdrop-filter: blur(10px);
}
</style>
""", unsafe_allow_html=True)

# ----------------- SIDEBAR -----------------
with st.sidebar:
    st.markdown("## 📁 Knowledge Base")
    st.markdown("Upload PDFs or Word Documents to feed into the Retriever agent (PageIndex).")
    
    uploaded_files = st.file_uploader("Drop files here", type=["pdf", "doc", "docx"], accept_multiple_files=True)
    
    if uploaded_files:
        os.makedirs("data", exist_ok=True)
        for uploaded_file in uploaded_files:
            file_path = os.path.join("data", uploaded_file.name)
            with open(file_path, "wb") as f:
                f.write(uploaded_file.getbuffer())
        st.success(f"✅ {len(uploaded_files)} file(s) indexed securely.")
        
    st.markdown("---")
    st.markdown("### Agent Architecture")
    st.markdown("1. 🧠 **Planner**: Outlines research steps")
    st.markdown("2. 🌐 **Researcher**: Scrapes live web data")
    st.markdown("3. 📚 **Retriever**: Navigates local documents")
    st.markdown("4. ✍️ **Writer**: Synthesizes the final report")
    st.markdown("5. ⚖️ **Evaluator**: Critiques and scores the work")

# ----------------- MAIN UI -----------------
st.markdown("<h1 class='gradient-text'>Agentic Research Pro</h1>", unsafe_allow_html=True)
st.markdown("<p class='subtext'>Your multi-agent swarm for deep-dive analysis.</p>", unsafe_allow_html=True)

query = st.chat_input("Enter your research query... (e.g. Analyze the EV market in India)")

if query:
    st.chat_message("user").write(query)
    
    # Run the graph and stream results
    final_state = None
    
    with st.status("🚀 Agents are waking up...", expanded=True) as status:
        accumulated_state = {"query": query}
        for event in graph.stream({"query": query}):
            for node_name, state_update in event.items():
                st.write(f"✅ **{node_name.capitalize()}** completed its task.")
                accumulated_state.update(state_update)
                status.update(label=f"🔄 Processing: {node_name.capitalize()}...", state="running")
                
        status.update(label="✨ Analysis Complete!", state="complete", expanded=False)

    # ----------------- RESULTS -----------------
    if accumulated_state and "final_report" in accumulated_state:
        tab1, tab2, tab3 = st.tabs(["📝 Final Report", "🎯 Evaluation", "🔍 Agent Traces"])
        
        with tab1:
            st.markdown("<div class='glass-container'>", unsafe_allow_html=True)
            st.markdown(accumulated_state.get("final_report", "No report generated."))
            st.markdown("</div>", unsafe_allow_html=True)
            
        with tab2:
            st.markdown("<div class='glass-container'>", unsafe_allow_html=True)
            st.markdown("### AI Critique & Scoring")
            st.markdown(accumulated_state.get("score", "No evaluation available."))
            st.markdown("</div>", unsafe_allow_html=True)
            
        with tab3:
            st.markdown("<div class='glass-container'>", unsafe_allow_html=True)
            with st.expander("🧠 Planner's Strategy"):
                for step in accumulated_state.get("plan", []):
                    st.markdown(f"- {step}")
            with st.expander("🌐 Researcher's Web Findings"):
                st.markdown(accumulated_state.get("web_results", "No web results."))
            with st.expander("📚 Retriever's Doc Findings"):
                st.markdown(accumulated_state.get("doc_results", "No doc results."))
            st.markdown("</div>", unsafe_allow_html=True)
