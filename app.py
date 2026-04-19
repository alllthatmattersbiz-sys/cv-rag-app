import streamlit as st
from langchain.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.vectorstores import Chroma
from langchain.embeddings import HuggingFaceEmbeddings
from langchain.chains import RetrievalQA
from langchain_anthropic import ChatAnthropic
import tempfile

st.title("📄 Chat with CVs")

uploaded_file = st.file_uploader("Upload a CV (PDF)", type="pdf")

if uploaded_file:

    # Save file temporarily
    with tempfile.NamedTemporaryFile(delete=False) as tmp:
        tmp.write(uploaded_file.read())
        file_path = tmp.name

    # Load PDF
    loader = PyPDFLoader(file_path)
    docs = loader.load()

    # Split text into chunks
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=100
    )
    chunks = splitter.split_documents(docs)

    # Embeddings (turn text into searchable meaning)
    embeddings = HuggingFaceEmbeddings()

    # Vector database
    db = Chroma.from_documents(chunks, embeddings)

    retriever = db.as_retriever()

    # Claude LLM (Anthropic)
    llm = ChatAnthropic(model="claude-haiku-4-5-20251001")
    # RAG chain
    qa = RetrievalQA.from_chain_type(
        llm=llm,
        retriever=retriever
    )

    query = st.text_input("Ask something about the CV")

    if query:
        result = qa.run(query)
        st.write("### Answer")
        st.write(result)