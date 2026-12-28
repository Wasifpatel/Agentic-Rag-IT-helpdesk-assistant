# Agentic RAG – IT Helpdesk Assistant

An AI-powered IT Helpdesk Assistant built using **LangGraph, FastAPI, Pinecone, Groq, Gemini, and Tavily**. It uses Agentic RAG to answer IT support queries using internal company documents and external web search when necessary.

## Features

- **Agentic RAG:** Intelligent retrieval and decision-making using LangGraph.
- **Private Knowledge Base:** Retrieves company documents using Pinecone.
- **Web Search Fallback:** Uses Tavily when internal knowledge is insufficient.
- **Query Rewriting:** Improves weak queries and retries retrieval.
- **Grounded Responses:** Generates answers based on retrieved evidence.
- **Document Ingestion:** Upload and index PDF, TXT, MD, and DOCX files.
- **Decision Tracing:** Displays the workflow and information sources used.

## Tech Stack

| Component | Technology |
|---|---|
| LLM | Groq |
| Embeddings | Google Gemini |
| Agent Workflow | LangGraph |
| Vector Database | Pinecone |
| Web Search | Tavily |
| Backend | FastAPI |
| Frontend | HTML, CSS, JavaScript |
| Audit Logging | SQLite |

## Project Structure

```text
├── app/
│   ├── api/
│   ├── core/
│   ├── rag/
│   └── services/
├── data/
├── static/
│   ├── css/
│   └── js/
├── templates/
├── tests/
├── uploads/
├── .env
├── requirements.txt
├── ingest_sample_kb.py
└── run.py
```


## How It Works

1. Receives a user query.
2. Routes the query using LangGraph.
3. Retrieves relevant information from Pinecone.
4. Evaluates the retrieved evidence.
5. Uses Tavily if internal knowledge is insufficient.
6. Rewrites queries and retries when necessary.
7. Generates a grounded response with source information.

