print("Olá, Seja bem vindo ao Sarraf Personal Assist! O que vamos construir hoje ?")

pergunta = True

while pergunta:
    pergunta = input("Me escreva: ").strip()
    if pergunta.upper() == "/SAIR":
            pergunta = False
    print(f"O usuário disse: {pergunta}")