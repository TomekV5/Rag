"""Достъп до езиковия модел: локален (Ollama) или OpenAI API."""
import config


def stream_llm(messages):
    """Връща отговора на модела на части (streaming)."""
    if config.LLM_PROVIDER == "openai":
        from openai import OpenAI  # ключът се чете от OPENAI_API_KEY
        stream = OpenAI().chat.completions.create(
            model=config.LLM_MODEL, messages=messages, stream=True)
        for chunk in stream:
            if chunk.choices and chunk.choices[0].delta.content:
                yield chunk.choices[0].delta.content
    else:
        import ollama
        stream = ollama.chat(
            model=config.LLM_MODEL,
            messages=messages,
            stream=True,
            think=False,  # без "разсъждения" - много по-бързо
            options={"temperature": 0.1, "num_ctx": config.NUM_CTX},
        )
        for chunk in stream:
            yield chunk["message"]["content"]


def ask_llm(system, user):
    """Кратък вариант: една инструкция + един въпрос -> целият отговор."""
    messages = [{"role": "system", "content": system},
                {"role": "user", "content": user}]
    return "".join(stream_llm(messages)).strip()
