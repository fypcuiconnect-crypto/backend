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

## Secrets / environment (no `.env` file in this repo)

Configure variables on your host (**Hugging Face Space**, **Vercel/server**, **Docker**, etc.). Do **not** commit real keys or add a `.env` file to git.

| Variable | Required | Purpose |
|----------|----------|---------|
| **`HF_TOKEN`** | Recommended | Hub token for embedding/model downloads; mirrored by `space_credentials.py` into `HUGGING_FACE_HUB_TOKEN`. |
| **`MONGODB_URI`** | Yes | Full MongoDB URI (`mongodb+srv://...`) — see `database.py`. |
| **`GROQ_API_KEYS`** | Yes | Comma-separated Groq API keys (`app.py`). |
| **`GEMINI_API_KEYS`** | For web search | Comma-separated Google AI keys when chat uses Google Search (`chatbot.py`). |
| **`JWT_SECRET_KEY`** | Production | Strong secret for JWT signing — see `security.py`. |

**First boot** may take several minutes: dependencies install, the BGE model downloads, and the FAISS index may build from bundled CSVs (prebuilt `faiss_kb/*.faiss` files are not committed).
