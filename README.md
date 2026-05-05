---
title: Backend
emoji: 🤖
colorFrom: gray
colorTo: blue
sdk: docker
app_port: 7860
---

# COMSATS Chatbot — FastAPI backend

Docker Space running **FastAPI** + **Uvicorn** on port **7860**. Open `/docs` for Swagger.

## Secrets / environment variables

Set these in **Hugging Face Space → Settings → Variables and secrets** (or your host’s env). Do **not** commit real keys to git.

| Variable | Required | Purpose |
|----------|----------|---------|
| **`HF_TOKEN`** | Recommended | Hub token for embedding/model downloads (`space_credentials.py`). |
| **`MONGODB_URI`** | Yes | Full MongoDB connection string (`mongodb+srv://...`). |
| **`GROQ_API_KEYS`** | Yes | Comma-separated Groq API keys (rotation / fallback). First key used for LangChain `ChatGroq`. |
| **`GEMINI_API_KEYS`** | For web search | Comma-separated Google AI API keys used when users enable Google Search in chat. |
| **`JWT_SECRET_KEY`** | Production | Strong secret for JWT signing (see `security.py`). |

**First boot** may take several minutes: dependencies install, the BGE embedding model downloads, and the FAISS index is built from the bundled CSV files (nothing under `faiss_kb/*.faiss` is committed).
