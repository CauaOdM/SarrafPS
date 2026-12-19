from ollama import chat

model = "qwen3:4b"


pergunta = True
while True:
    pergunta = input("O que você deseja saber ou fazer? ").strip()
    if pergunta.upper() == "/SAIR":
            pergunta = False
            print("Até mais!")
            break
    messages = [
    {
        'role': 'user',
        'content': pergunta,
    },
    ]

    response = chat(model, messages=messages, stream=True)

    for part in response:
        print(part['message']['content'], end='', flush=True)
    print()
    