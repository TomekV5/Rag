# RAG чатбот за Prompt-Engineering-Guide

```
GitHub репо ──► текст (md/mdx/ipynb) ┐
               OCR (png, pdf)        ┴► chunking ► summarization ► embeddings ► ChromaDB
                                                                                  │
въпрос ► преформулиране ► търсене в ChromaDB ► топ пасажи ► LLM ► отговор + източници
```

## 1. Инсталация

Системни програми (не са Python пакети):

| ОС      | Команда                                              |
|---------|------------------------------------------------------|
| Ubuntu  | `sudo apt install git tesseract-ocr poppler-utils`   |
| macOS   | `brew install git tesseract poppler`                 |
| Windows | Tesseract (UB Mannheim installer) и Poppler; добавете ги в `PATH` и рестартирайте терминала |

```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## 2. Езиков модел

**Вариант А – локално с Ollama (безплатно, по подразбиране):**
```bash
ollama pull qwen3.5:4b        # по-мощен компютър: qwen3.5:9b
export OLLAMA_CONTEXT_LENGTH=16384   # по желание
```

**Вариант Б – OpenAI:**
```bash
export LLM_PROVIDER=openai
export OPENAI_API_KEY=sk-...
export LLM_MODEL=<модел, до който имате достъп>
```

## 3. Индексиране и чат

```bash
python ingest.py --langs en --limit 20   # бърз тест
python ingest.py --langs en              # само английски (препоръчително)
python ingest.py                         # всички езици - може да отнеме часове
python chatbot.py                        # уеб интерфейс (http://127.0.0.1:7860)
python chatbot.py --cli                  # в терминала
```

Индексирането е възобновяемо: при прекъсване пуснете `ingest.py` отново –
вече обработените файлове се прескачат, а променените се индексират наново.

## Файлове

| Файл           | Какво прави                                                        |
|----------------|--------------------------------------------------------------------|
| `config.py`    | Всички настройки (размер на chunk, модели, брой пасажи…)           |
| `loaders.py`   | Текст от `.md`/`.mdx`/`.ipynb`; OCR за `.png` и `.pdf` (pdf2image + Tesseract) |
| `ingest.py`    | Chunking → chunked summarization → embeddings → ChromaDB           |
| `store.py`     | Embedding модел и векторна база                                    |
| `llm.py`       | Връзка с Ollama / OpenAI                                           |
| `chatbot.py`   | Самият RAG чатбот                                                  |
