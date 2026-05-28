import streamlit as st
import ollama

from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import OllamaEmbeddings

# Page title
st.title("My Local RAG Chatbot")

# Load embedding model
embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)

# Load vector database
db = Chroma(
    persist_directory="chroma_db",
    embedding_function=embeddings
)

# User input
question = st.text_input(
    "Ask a question from your AI knowledge base"
)

# Button click
if st.button("Ask"):

    # Search similar chunks
    docs = db.similarity_search(question, k=3)

    # Combine retrieved text
    context = "\n\n".join(
        [doc.page_content for doc in docs]
    )

    # Create prompt
    prompt = f"""
Answer ONLY from the provided context.

Context:
{context}

Question:
{question}
"""

    # Ask local LLM
    response = ollama.chat(
        model="llama3",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    # Display answer
    st.write(response["message"]["content"])