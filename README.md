# AI-Powered Investor Intelligence Platform

An AI-powered financial document analysis platform that uses **Retrieval-Augmented Generation (RAG)** to help users extract financial insights and interact with company annual reports using natural language.

<img width="1906" height="945" alt="RAGproject" src="https://github.com/user-attachments/assets/5024af81-e07e-47ed-a4ab-a40c439522f2" />

## Overview

Analyzing financial annual reports manually can be time-consuming, especially when dealing with large documents containing complex financial information.

This project explores how Large Language Models (LLMs), document processing, semantic search, and RAG can be combined to make financial document analysis more efficient.

The application is designed to process annual reports, extract important financial metrics, retrieve relevant information, and generate context-aware responses using Azure OpenAI.

## Key Features

- **Annual Report Processing:** Upload and process company annual reports in PDF format.
- **PDF to Markdown Conversion:** Extract document content using PyMuPDF4LLM.
- **Semantic Chunking:** Divide documents into meaningful chunks using LangChain.
- **Embedding Generation:** Generate text embeddings using Azure OpenAI.
- **Semantic Search:** Integrate Azure AI Search for document indexing and retrieval.
- **RAG-based Chatbot:** Enable natural-language interaction with financial documents using LLM-generated responses.
- **Financial KPI Extraction:** Extract important metrics such as revenue, net income, cash flow, debt, and operating margin.
- **Database Integration:** Store structured financial information using PostgreSQL.

## RAG Architecture

The application follows a Retrieval-Augmented Generation workflow:

```text
       Annual Report (PDF)
               |
               v
       PDF Text Extraction
          (PyMuPDF4LLM)
               |
               v
        Semantic Chunking
           (LangChain)
               |
               v
        Embedding Generation
          (Azure OpenAI)
               |
               v
        Azure AI Search
        (Indexing & Retrieval)
               |
               v
       Retrieve Relevant Context
               |
               v
       LLM Response Generation
          (Azure OpenAI)
               |
               v
       Context-Aware Answer
```

### How RAG Works in This Project

1. **Document Ingestion:** Financial annual reports are uploaded and processed.
2. **Text Extraction:** PDF content is converted into Markdown for further processing.
3. **Chunking:** Documents are divided into smaller, semantically meaningful sections.
4. **Embeddings:** Azure OpenAI generates vector representations of document chunks.
5. **Indexing:** Document content, embeddings, and metadata are prepared for Azure AI Search.
6. **Retrieval:** Relevant information is retrieved based on the user's query.
7. **Generation:** Azure OpenAI uses the retrieved context to generate relevant responses.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python 3.12+ |
| Backend Framework | FastAPI |
| LLM Integration | Azure OpenAI |
| Embeddings | Azure OpenAI Embeddings |
| RAG Framework | LangChain |
| Search Service | Azure AI Search |
| PDF Processing | PyMuPDF4LLM |
| Database | PostgreSQL |
| Package Manager | UV |
| Containerization | Docker |
| Cloud & Deployment | Azure, ACR, AKS, Kubernetes |

## Project Structure

```text
AI-Powered-Investor-Intelligence-Platform/
│
├── .github/workflows/  # GitHub Actions workflows
├── config/             # Application configuration
├── data/               # Financial report data
├── database/           # Database integration
├── ingestion/          # Document ingestion and processing
├── k8s/                # Kubernetes configuration
├── llm/                # LLM integrations
├── notes/              # Project notes
├── rag/                # RAG implementation
├── routes/             # FastAPI routes
├── static/             # Static assets
├── templates/          # HTML templates
├── vectorstore/        # Search and vector storage
│
├── app.py
├── main.py
├── requirements.txt
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.12+
- UV Package Manager

### 1. Install UV

**Windows**

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

**macOS/Linux**

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Verify installation:

```bash
uv --version
```

### 2. Clone the Repository

```bash
git clone https://github.com/shivanshumallik/AI-Powered-Investor-Intelligence-Platform.git

cd AI-Powered-Investor-Intelligence-Platform
```

### 3. Create a Virtual Environment

```bash
uv venv
```

### 4. Activate the Virtual Environment

**Windows**

```bash
.venv\Scripts\activate
```

**macOS/Linux**

```bash
source .venv/bin/activate
```

### 5. Install Dependencies

```bash
uv pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file in the project root and configure the required credentials.

These may include:

- Azure OpenAI endpoint, API key, and model deployment settings.
- Azure AI Search endpoint, API key, and index configuration.
- PostgreSQL database connection details.

Never commit API keys, passwords, or `.env` files to GitHub.

### 7. Run the Application

```bash
python app.py
```

The application is configured to run locally on port 8000.

## Learning Outcomes

Working on this project helped me gain practical exposure to:

- Understanding and implementing Retrieval-Augmented Generation (RAG).
- Integrating Large Language Models through Azure OpenAI APIs.
- Processing and preparing unstructured PDF documents for LLM applications.
- Understanding semantic chunking and embedding generation.
- Working with vector-based document search and retrieval concepts.
- Connecting AI services with a FastAPI backend.
- Understanding how cloud services and databases fit into an AI application architecture.

## Future Improvements

- Improve retrieval accuracy and relevance.
- Implement and validate hybrid search.
- Add source references to generated responses.
- Expand automated testing and error handling.
- Complete and validate independent cloud deployment.

## Learning Resources & Acknowledgements

This project was developed as a hands-on learning exercise while following an existing RAG-based project implementation and learning resources.

**Original Project Repository:**
[AI-Powered Investor Intelligence Platform – Sandesh Hase](https://github.com/Sandesh-hase/AI-Powered-Investor-Intelligence-Platform)

**YouTube Tutorial:**
[Watch the RAG Project Tutorial](https://youtu.be/BBP6J_G9Ong?si=GNkL5LermKLcsqyn)

Credit goes to the original creator and tutorial author for the project guidance and learning resources.

---

**Note:** This repository is a learning and implementation project. Running the complete application requires the appropriate Azure services, database configuration, and environment variables. A successful local run does not imply that the application is currently hosted publicly or deployed to AKS.
