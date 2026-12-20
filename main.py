from ollama import chat
from prompt_loader import load_prompt

model = "qwen3:4b"
prompt = load_prompt("system")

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
    