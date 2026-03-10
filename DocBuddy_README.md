
# 🤖 DocBuddy — AI Document Assistant

## Overview
DocBuddy is an AI-powered document assistant that allows users to upload a PDF and ask questions about its content.

The application extracts text from uploaded documents, indexes the content in Azure AI Search, retrieves relevant sections based on the user’s question, and generates an answer using an LLM through LangChain.

The goal of this project is to demonstrate a Retrieval-Augmented Generation (RAG) workflow that combines document search with AI-generated responses.

---

# Core Features

| Feature | Description |
|-------|-------------|
| PDF Upload | Users can upload PDF documents through the web interface |
| Document Indexing | Extracted text is indexed into Azure AI Search |
| Intelligent Search | Questions retrieve relevant document context |
| AI Answer Generation | AI generates answers using retrieved content |
| Interactive UI | Built with Streamlit for a simple user experience |
| Error Handling | Warns users when questions are unrelated to the document |

---

# How the System Works

| Step | Process |
|----|----|
| 1 | User uploads a PDF document |
| 2 | The system extracts text using PyPDF |
| 3 | Extracted text is indexed in Azure AI Search |
| 4 | User asks a question about the document |
| 5 | Azure AI Search retrieves relevant text |
| 6 | LangChain sends the context to the LLM |
| 7 | The AI generates an answer shown in the UI |

---

# System Architecture

DocBuddy uses a Retrieval-Augmented Generation (RAG) pipeline that combines document retrieval with AI-based answer generation.

![DocBuddy Architecture](Assets/Architecture.png)

---

# Application Screenshots

### Welcome Screen
![Welcome Page](Assets/Welcome.png)

### Upload Document
![Upload Page](Assets/Upload.png)

### AI Generated Answer
![Answer Page](Assets/Answer.png)

---

# Technical Stack

## Backend

| Component | Technology |
|------|------|
| Programming Language | Python |
| Framework | Streamlit |
| AI Framework | LangChain |
| Search Engine | Azure AI Search |
| LLM Provider | OpenAI API |

---

## Document Processing

| Component | Tool |
|------|------|
| PDF Text Extraction | PyPDF |
| Document Indexing | Azure Search SDK |
| Search Retrieval | Azure AI Search |
| AI Response Generation | LangChain + LLM |

---

# Project Structure

```
azure-ai-search-pdf-rag
│
├── Assets
│   ├── Welcome.png
│   ├── Upload.png
│   ├── Answer.png
│   └── architecture.png
│
├── data
│   └── sample.pdf
│
├── app.py
├── index_documents.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

# Installation

### Clone the repository

```
git clone https://github.com/MythriReddy-Yampati/DocBuddy-ai.git
cd docbuddy-ai
```

### Install dependencies

```
pip install -r requirements.txt
```

---

# Environment Setup

Create a `.env` file and add the required API keys.

```
AZURE_SEARCH_ENDPOINT=your_endpoint
AZURE_SEARCH_KEY=your_key
OPENAI_API_KEY=your_openai_key
```

### Step 1 — Index the documents

```
python index_documents.py
```

### Step 2 — Start the web app

```
streamlit run app.py
```

Then open:

```
http://localhost:8501
```

---

# Future Improvements

Possible enhancements for the project include:

- Multi-document support
- Chat-style conversation interface
- Vector embedding search
- Document summarization
- Cloud deployment

---

# Author

Mythri Reddy

This project demonstrates a simple AI-powered document question answering system using Azure AI Search, LangChain, and Streamlit.
