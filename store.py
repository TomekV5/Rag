"""Embedding модел + векторна база данни (ChromaDB)."""
from functools import lru_cache

import chromadb
from sentence_transformers import SentenceTransformer

import config


@lru_cache(maxsize=None)  # зареждаме модела само веднъж
def get_model():
    return SentenceTransformer(config.EMBED_MODEL)


@lru_cache(maxsize=None)
def get_collection():
    client = chromadb.PersistentClient(path=config.DB_DIR)
    return client.get_or_create_collection(config.COLLECTION)


def embed(texts, kind):
    """Превръща текстове във вектори.

    kind = "passage" при индексиране и "query" при въпрос (изискване на e5 моделите).
    Векторите са нормализирани, затова подреждането по разстояние
    съвпада с подреждането по косинусова близост.
    """
    prefixed = [f"{kind}: {t}" for t in texts]
    return get_model().encode(prefixed, normalize_embeddings=True).tolist()
