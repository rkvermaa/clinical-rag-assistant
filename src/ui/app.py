"""
Streamlit UI for Clinical RAG Assistant - Chat Interface
"""
import streamlit as st
import sys
sys.path.append('.')

from src.graph.sql_rag_workflow import run_query

# Page config
st.set_page_config(
    page_title="Clinical RAG Assistant",
    page_icon="🏥",
    layout="wide"
)

# Title
st.title("🏥 Clinical RAG Assistant")
st.markdown("Ask questions about patient health data and get AI-powered insights")

# Sidebar with example queries
with st.sidebar:
    st.header("📋 Example Queries")
    st.markdown("""
    **Single Patient:**
    - What is patient 5's age and BMI?
    - Show me patient 10's health profile

    **Aggregations:**
    - What is the average BMI of patients who smoke?
    - How many patients have high stress levels?
    - Average hemoglobin level in female patients

    **Comparisons:**
    - Show patients with high stress and low activity
    - Find patients with abnormal blood pressure
    - Compare BMI between smokers and non-smokers

    **General:**
    - What health conditions are tracked?
    - How many patients are in the database?
    """)

    st.divider()
    st.markdown("**💡 Tip:** Uses SQL agent to query SQLite database with intelligent joins!")

    # Clear chat button in sidebar
    if st.button("🗑️ Clear Chat History", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages from history on app rerun
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# React to user input
if prompt := st.chat_input("Ask a question about patient health data..."):
    # Display user message in chat message container
    with st.chat_message("user"):
        st.markdown(prompt)

    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Generate response
    with st.chat_message("assistant"):
        with st.spinner("🤔 Analyzing query and retrieving data..."):
            try:
                response = run_query(prompt)
                st.markdown(response)

                # Add assistant response to chat history
                st.session_state.messages.append({"role": "assistant", "content": response})
            except Exception as e:
                error_msg = f"❌ Error: {str(e)}"
                st.error(error_msg)
                st.session_state.messages.append({"role": "assistant", "content": error_msg})

# Footer
st.divider()
st.caption("Powered by SQL Agent + LangGraph + Gemini | Clinical Health Data Analysis System")
