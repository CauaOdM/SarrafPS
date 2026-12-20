from ollama import chat
from prompt_loader import load_prompt
from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings

DB_PATH = "db"
EMBEDDING_MODEL = "qwen3-embedding:0.6b"
MODEL = "qwen3:4b"

embedding_function = OllamaEmbeddings(model=EMBEDDING_MODEL)

db = Chroma(
    persist_directory=DB_PATH,
    embedding_function=embedding_function
)

prompt = load_prompt("system")
rag_template = load_prompt("rag")

messages = [
    {
        'role': 'system',
        'content': prompt
    }
]

thinking = False

while True:
    question = input("chat: ").strip()

    if not question:
        continue

    if question.lower() == "/exit":
        print("Até mais!")
        break

    if question.lower() == "/clear":
        messages = messages[0:1]
        print("Histórico limpo!")
        continue

    if question.lower() == "/think":
        thinking = True
        print("Thinking mode ativado!")
        continue

    if question.lower() == "/fast":
        thinking = False
        print("Fast mode ativado!")
        continue

    results = db.similarity_search_with_relevance_scores(
        question,
        k=3
    )

    texts_result = []

    for document, score in results:
        texto = f"""
                    Fonte: {document.metadata['source']}
                    Página: {document.metadata['page'] + 1}
                    Conteúdo: {document.page_content}
                    """
        texts_result.append(texto)

    know = "\n\n-----\n\n".join(texts_result)

    if not know:
        know = "Nenhum contexto recuperado."

    rag_prompt = rag_template.format(
        context=know,
        question=question
    )

    request_messages = messages + [
        {
            'role': 'user',
            'content': rag_prompt
        }
    ]

    response = chat(
        MODEL,
        messages=request_messages,
        stream=True,
        think=thinking
    )

    complete = ""

    for part in response:
        print(part['message']['content'], end='', flush=True)
        complete += part['message']['content']

    messages.append(
        {
            'role': 'user',
            'content': question
        }
    )

    messages.append(
        {
            'role': 'assistant',
            'content': complete
        }
    )

    print()