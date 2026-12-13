"""Извличане на текст от различните типове файлове."""
import json
import re

import pytesseract
from pdf2image import convert_from_path
from PIL import Image

import config


def load_markdown(path):
    """.md / .mdx - махаме MDX "шума", за да остане само съдържанието."""
    text = path.read_text(encoding="utf-8", errors="ignore")
    # JavaScript import редове: import { Callout } from 'nextra/components'
    text = re.sub(r"""^import\s.+\sfrom\s+['"].+['"];?\s*$""", "", text, flags=re.M)
    # JSX тагове като <Callout> и <Screenshot ... /> (текстът между тях остава)
    text = re.sub(r"</?[A-Z][a-z][\w.]*(\s[^<>]*)?/?>", "", text)
    return re.sub(r"\n{3,}", "\n\n", text).strip()


def load_notebook(path):
    """.ipynb е JSON: взимаме markdown клетките, кода и текстовите резултати."""
    notebook = json.loads(path.read_text(encoding="utf-8"))
    parts = []
    for cell in notebook.get("cells", []):
        source = "".join(cell.get("source", []))
        if cell.get("cell_type") != "code":
            parts.append(source)
        elif source.strip():
            parts.append(f"```python\n{source}\n```")
            for output in cell.get("outputs", []):
                result = "".join(output.get("text")
                                 or output.get("data", {}).get("text/plain", []))
                if result:
                    parts.append("Output:\n" + result[:600])  # съкращаваме
    return "\n\n".join(parts).strip()


def ocr_image(image):
    """Подготвя изображението и разпознава текста с Google Tesseract."""
    # Прозрачните PNG слагаме на бял фон, иначе черният текст "изчезва"
    image = image.convert("RGBA")
    background = Image.new("RGBA", image.size, "white")
    image = Image.alpha_composite(background, image).convert("L")  # grayscale
    if image.width < 1000:  # малките картинки увеличаваме - OCR работи по-добре
        image = image.resize((image.width * 2, image.height * 2))
    return pytesseract.image_to_string(image, lang=config.OCR_LANG).strip()


def load_png(path):
    with Image.open(path) as image:
        text = ocr_image(image)
    # името на файла също носи информация (напр. cot.png, react.png)
    return f"Image file: {path.name}\nText recognized by OCR:\n{text}"


def load_pdf(path):
    """PDF -> изображение за всяка страница (pdf2image) -> текст (Tesseract)."""
    pages = convert_from_path(path, dpi=200)
    return "\n\n".join(f"[Page {i}]\n{ocr_image(page)}"
                       for i, page in enumerate(pages, 1))


# разширение -> функция, която извлича текста
LOADERS = {
    ".md": load_markdown,
    ".mdx": load_markdown,
    ".ipynb": load_notebook,
    ".png": load_png,
    ".pdf": load_pdf,  # бонус: слайдовете в lecture/
}
