# from app.core.config import get_settings

# settings = get_settings()

# print("App Name:", settings.app_name)
# print("Environment:", settings.app_env)
# print("GROQ API Key:", settings.groq_api_key)
# print("Gemini API Key:", settings.gemini_api_key)

from app.services.ingestion import load_file, chunk_documents
from pathlib import Path
from app.rag.vectorstore import add_documents

docs = load_file(Path("data/sample_kb/company_it_handbook.md"))
chunks = chunk_documents(docs)

add_documents(chunks)