# app.py

import streamlit as st
from src.query_data import setup_qa_chain # We'll reuse our existing setup function

# Page configuration
st.set_page_config(page_title="Enterprise Q&A with RAG", page_icon="🤖")
st.title("Enterprise Q&A with RAG 🤖")
st.write("Ask questions about your internal documents. This system uses a local LLM to provide answers.")

# Initialize the QA chain
# We use st.cache_resource to load the model only once
@st.cache_resource
def load_qa_chain():
    return setup_qa_chain()

qa_chain = load_qa_chain()

# Input box for user question
question = st.text_input("Ask a question:", placeholder="What is Project Phoenix?")

if question:
    with st.spinner("Thinking..."):
        # Get the answer
        result = qa_chain.invoke({"query": question})

        # Display the answer
        st.subheader("Answer:")
        st.write(result["result"])

        # Display the sources
        st.subheader("Sources:")
        for source in result["source_documents"]:
            # We display the source and a snippet of the content
            st.info(f"Source: {source.metadata['source']}")
            st.code(source.page_content[:250] + "...") # Display first 250 chars