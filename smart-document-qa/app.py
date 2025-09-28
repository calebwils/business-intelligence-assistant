import streamlit as st
import ollama
from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
import tempfile
import os

st.title("📄 Smart Document Q&A Assistant")
st.write("Upload a PDF and ask questions about its content!")

# Initialize embeddings model
@st.cache_resource
def load_embeddings():
    return HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

embeddings = load_embeddings()

# PDF processing function
def process_pdf(uploaded_file):
    # Save uploaded file temporarily
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_file:
        tmp_file.write(uploaded_file.getvalue())
        tmp_path = tmp_file.name
    
    # Load and split PDF
    loader = PyPDFLoader(tmp_path)
    documents = loader.load()
    
    # Split text into chunks
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )
    chunks = text_splitter.split_documents(documents)
    
    # Clean up temporary file
    os.unlink(tmp_path)
    
    return chunks

# Function to get answer from Llama
def get_answer(question, context_chunks):
    # Combine context chunks
    context = "\n\n".join([chunk.page_content for chunk in context_chunks])
    
    # Create prompt for Llama
    prompt = f"""Based on the following document content, answer the user's question.
    
Document Content:
{context}

Question: {question}

Answer: """
    
    # Get response from Llama
    response = ollama.generate(model='llama3.2:3b', prompt=prompt)
    return response['response']

st.write("### Step 1: Upload your PDF document")
uploaded_file = st.file_uploader("Choose a PDF file", type="pdf")

if uploaded_file is not None:
    st.success("PDF uploaded successfully!")
    
    # Process the PDF
    with st.spinner("Processing PDF..."):
        chunks = process_pdf(uploaded_file)
        st.write(f"Document processed into {len(chunks)} chunks")
    
    # Create vector store
    with st.spinner("Creating search database..."):
        vector_store = Chroma.from_documents(chunks, embeddings)
    
    st.write("### Step 2: Ask questions about your document")
    question = st.text_input("Enter your question:")
    
    if question:
        with st.spinner("Searching for answers..."):
            # Find relevant chunks
            relevant_chunks = vector_store.similarity_search(question, k=3)
            
            # Get answer from Llama
            answer = get_answer(question, relevant_chunks)
        
        st.write("### Answer:")
        st.write(answer)
        
        st.write("### Relevant Context:")
        for i, chunk in enumerate(relevant_chunks):
            st.write(f"**Chunk {i+1}:** {chunk.page_content[:200]}...")