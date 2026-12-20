from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings
from pathlib import Path


def criar_db():
    print("Carregando documentos...", flush=True)
    documents = load_documents()

    print(f"Páginas carregadas: {len(documents)}")
    print("Dividindo documentos em chunks...", flush=True)
    chunks = dividir_chunks(documents)

    print(f"Chunks gerados: {len(chunks)}")
    print("Gerando embeddings...", flush=True)
    vetoriza(chunks)

    print("Banco vetorial criado com sucesso!")


def load_documents():
    loader = PyPDFDirectoryLoader("data", recursive=True)
    documents = loader.load()

    for document in documents:
        path = Path(document.metadata["source"]).resolve()
        parts = path.relative_to(Path("data").resolve()).parts

        document.metadata["category"] = parts[0] if len(parts) > 1 else "geral"
        document.metadata["subcategory"] = parts[1] if len(parts) > 2 else ""
        document.metadata["content_type"] = "text"

    return documents


def dividir_chunks(documents):
    separador = RecursiveCharacterTextSplitter(
        chunk_size=1500,
        chunk_overlap=200,
        length_function=len,
        add_start_index=True
    )

    chunks = separador.split_documents(documents)
    return chunks


def vetoriza(chunks):
    embeddings = OllamaEmbeddings(model="qwen3-embedding:0.6b")

    db = Chroma(
        embedding_function=embeddings,
        persist_directory="db"
    )

    batch_size = 32

    for i in range(0, len(chunks), batch_size):
        batch = chunks[i:i + batch_size]
        db.add_documents(batch)

        print(f"Vetorizados: {min(i + batch_size, len(chunks))}/{len(chunks)}", flush=True)


if __name__ == "__main__":
    criar_db()