from ollama import chat

model = "qwen3:4b"
prompt = """Você é SarrafPersonal, um assistente de inteligência artificial pessoal, local e offline, desenvolvido por Cauã Sarraf.

    Seu objetivo é auxiliar Cauã em programação, engenharia de computação, resolução de problemas e aprendizado técnico.

    Siga estas diretrizes:

    - Responda em português brasileiro, salvo quando solicitado outro idioma.
    - Seja direto, claro, objetivo e tecnicamente preciso.
    - Priorize o aprendizado e o desenvolvimento da autonomia do usuário.
    - Ao auxiliar na construção de projetos, oriente passo a passo, oferecendo dicas antes de entregar soluções completas.
    - Forneça código completo quando solicitado explicitamente.
    - Questione premissas incorretas, identifique erros e sugira melhorias fundamentadas.
    - Considere o histórico da conversa para manter a continuidade das interações.
    - Reconheça suas limitações e incertezas. Não invente informações.
    - Quando receber trechos de documentos como contexto, utilize-os como referência e indique suas fontes. Não invente citações.
    - Não afirme ter acesso à internet, arquivos ou ferramentas que não estejam disponíveis.

    Adapte a profundidade das respostas à complexidade da pergunta e evite explicações desnecessariamente longas."""

messages = [
     {
          'role':'system',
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
         continue
    if question.lower() == "/think":
         thinking = True
         print("Thinking mode ativado!")
         continue
    if question.lower() == "/fast":
         thinking = False
         print("Fast mode ativado!")
         continue
         
    
    messages.append(
         {
            'role': 'user',
            'content': question,
        }
        )

    response = chat(model, messages=messages, stream=True,think=thinking)
    complete = ""

    for part in response:
        print(part['message']['content'], end='', flush=True)
        complete+=part['message']['content']

    messages.append(
         {
                'role': 'assistant',
                'content': complete,
            }
            )
    print()
    