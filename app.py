import os

import space_credentials  # noqa: F401 — sets HF hub env before embeddings load

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from langchain_groq import ChatGroq
from langchain_community.embeddings import HuggingFaceBgeEmbeddings

from chatbot import Comsatsbot
from database import admins_collection, chats_collection, users_collection
from routes import admin, chathistory, query, users


def _env_csv_keys(name: str) -> list[str]:
    raw = os.environ.get(name, "").strip()
    if not raw:
        return []
    return [x.strip() for x in raw.split(",") if x.strip()]


app = FastAPI(
    swagger_ui_parameters={"persistAuthorization": True},
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

model_name = "BAAI/bge-small-en"
model_kwargs = {"device": "cpu"}
encode_kwargs = {"normalize_embeddings": True}
hf = HuggingFaceBgeEmbeddings(
    model_name=model_name,
    model_kwargs=model_kwargs,
    encode_kwargs=encode_kwargs,
)

api_keys = _env_csv_keys("GROQ_API_KEYS")
gemini_api_keys = _env_csv_keys("GEMINI_API_KEYS")

if not api_keys:
    raise RuntimeError(
        "GROQ_API_KEYS is not set. Provide one or more comma-separated Groq API keys "
        "(e.g. in Hugging Face Space secrets or your shell)."
    )

llm = ChatGroq(
    temperature=0,
    groq_api_key=api_keys[0],
    model_name="llama3-70b-8192",
)

paths = ["FYP Supervisor Feedback.csv", "urdu_data.csv", "english_data.csv", "csvv.csv"]

chatbot = Comsatsbot(hf, llm, api_keys, chats_collection, paths, gemini_api_keys)

app.state.chatbot = chatbot
app.state.users_collection = users_collection
app.state.admins_collection = admins_collection

app.include_router(admin.router)
app.include_router(users.router)
app.include_router(query.router)
app.include_router(chathistory.router)
