"""Всички настройки на едно място."""
import os
from pathlib import Path

# --- Данни ---
REPO_URL = "https://github.com/dair-ai/Prompt-Engineering-Guide"
REPO_DIR = Path("data/Prompt-Engineering-Guide")  # тук се клонира репозиторито
DB_DIR = "chroma_db"                              # тук се пази векторната БД
COLLECTION = "prompt_guide"

# --- Chunking ---
CHUNK_SIZE = 1800        # максимална дължина на един chunk (в символи)
CHUNK_OVERLAP = 200      # припокриване, за да не губим смисъл на границите
MIN_TO_SUMMARIZE = 500   # по-кратките текстове не се обобщават (пестим време)

# --- Модели ---
EMBED_MODEL = "intfloat/multilingual-e5-small"      # малък, многоезичен, безплатен
LLM_PROVIDER = os.getenv("LLM_PROVIDER", "ollama")  # "ollama" (локално) или "openai"
LLM_MODEL = os.getenv("LLM_MODEL", "qwen3.5:4b")
NUM_CTX = 16384          # контекстен прозорец (само за Ollama)

# --- Търсене ---
TOP_K = 5                # колко пасажа подаваме на LLM
FETCH_K = 30             # колко кандидата вадим преди филтрирането
MAX_PER_PAGE = 2         # максимум пасажи от една и съща страница

OCR_LANG = "eng"         # език за Tesseract
