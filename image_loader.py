from pathlib import Path
from ollama import chat
from langchain_core.documents import Document
from prompt_loader import load_prompt
import pymupdf

MODEL = "qwen2.5vl:3b"
DATA_PATH = Path("data")


def extract_images(pdf_path):
    with pymupdf.open(pdf_path) as pdf:
        for page in pdf:
            if page.get_images() or page.get_drawings() or not page.get_text().strip():
                pixmap = page.get_pixmap(dpi=150, alpha=False)
                image = pixmap.tobytes("png")

                yield page.number, image


def describe_image(image):
    prompt = load_prompt("image_description")

    response = chat(
        model=MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt,
                "images": [image]
            }
        ]
    )

    return response["message"]["content"].strip()


def load_image_documents():
    documents = []

    for pdf_path in DATA_PATH.rglob("*.pdf"):
        parts = pdf_path.relative_to(DATA_PATH).parts

        print(f"Processando imagens: {pdf_path}")

        for page_number, image in extract_images(pdf_path):
            print(f"Analisando página {page_number + 1}")

            description = describe_image(image)

            if not description or description == "NO_VISUAL_CONTENT":
                continue

            document = Document(
                page_content=description,
                metadata={
                    "source": str(pdf_path),
                    "page": page_number,
                    "category": parts[0] if len(parts) > 1 else "geral",
                    "subcategory": parts[1] if len(parts) > 2 else "",
                    "content_type": "image_description"
                }
            )

            documents.append(document)

    return documents