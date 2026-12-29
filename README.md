# Agentic RAG – IT Helpdesk Assistant

An AI-powered IT Helpdesk Assistant built using **LangGraph, FastAPI, Pinecone, Groq, Gemini, and Tavily**. It uses Agentic RAG to answer IT support queries using internal company documents and external web search when necessary.

**Deployed on AWS EC2** with Docker and HTTPS. The server is kept off to save costs, so a live demo is available on request.

## Screenshots

### Home screen
![Home screen of the IT helpdesk assistant](docs/images/ui-home.png)

### Answer with agent trace
![Web search answer with the agent trace panel](docs/images/ui-answer.png)

## Architecture

![Agentic RAG architecture diagram](docs/images/architecture.png)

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
| Deployment | AWS EC2, Docker, Caddy, DuckDNS |

## Deployment

`Browser → DuckDNS → Caddy (HTTPS) → Docker container (FastAPI) on AWS EC2`

- **Server:** Ubuntu 24.04 on a `t3.small` instance in Mumbai (`ap-south-1`).
- **Container:** The app is built from the project's Dockerfile.
- **HTTPS:** Caddy obtains and renews the certificate.
- **Domain:** DuckDNS is updated automatically when the server starts.

## Project Structure

```text
├── app/
│   ├── api/
│   ├── core/
│   ├── rag/
│   └── services/
├── data/
├── docs/
│   └── images/
├── static/
│   ├── css/
│   └── js/
├── templates/
├── tests/
├── uploads/
├── .env              # local only, not committed
├── Dockerfile
├── requirements.txt
├── ingest_sample_kb.py
└── run.py
```

## How It Works

1. Receives a user query.
2. Routes the query using LangGraph (casual chat is answered directly).
3. Retrieves relevant information from Pinecone.
4. Evaluates the retrieved evidence.
5. Uses Tavily if internal knowledge is insufficient.
6. Rewrites queries and retries when the web evidence is also weak.
7. Generates a grounded response, or says when there is not enough evidence.