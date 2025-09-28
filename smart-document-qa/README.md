# Smart Document Q&A Assistant

🚀 **AI-Powered Document Analysis Tool** | Built with Local LLM & LangChain

A fully local, privacy-focused document question-answering system that uses Llama 3.2 3B to provide intelligent answers about your PDF documents. No API costs, no data leaks - complete business automation solution.

## 🎯 **Professional Showcase**

**This project demonstrates my expertise in:**
- ✅ **LLM Integration** - Local Llama 3.2 3B implementation
- ✅ **LangChain Pipelines** - Advanced document processing workflows
- ✅ **RAG Systems** - Retrieval-Augmented Generation for accurate answers
- ✅ **Vector Databases** - ChromaDB for efficient semantic search
- ✅ **Business Automation** - Practical AI solutions for document processing
- ✅ **Cost Optimization** - Zero ongoing API costs

## 🛠 **Technical Stack**

- **AI Model:** Llama 3.2 3B (local)
- **Framework:** LangChain + LangChain Community
- **Embeddings:** all-MiniLM-L6-v2 (local)
- **Vector Store:** ChromaDB
- **Web Interface:** Streamlit
- **PDF Processing:** PyPDF

## 📦 **Installation & Setup**

```bash
# Clone repository
git clone https://github.com/yourusername/smart-document-qa.git
cd smart-document-qa

# Create virtual environment
python3 -m venv document_ai_env
source document_ai_env/bin/activate

# Install dependencies
pip install -r requirements.txt

# Ensure Ollama with Llama 3.2 3B is running
ollama pull llama3.2:3b
