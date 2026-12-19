# SarrafPersonal

Um Agente IA local e offline pessoal para mim, Cauã Sarraf

Ele deve me auxiliar a codar, alem de utilizar thinking para eventuais duvidas. Ele fará isso consultando um banco de dados vetorial fazendo recuperação de arquivos(RAG).

## Critérios de sucesso

- **Consultar PDFs:** ao fazer uma pergunta sobre um PDF importado, o assistente deve recuperar trechos relevantes e responder indicando o arquivo e a página utilizados.
- **Funcionar offline:** após a instalação das dependências e o download dos modelos, deve ser possível importar PDFs e fazer perguntas sem conexão com a internet.
- **Rodar sob demanda:** o assistente deve iniciar apenas quando eu o abrir e, ao encerrar, finalizar os processos que iniciou e liberar a memória ocupada pelos modelos.
- **Alternar entre modos:** deve permitir escolher entre respostas rápidas e modo thinking para questões que exigem mais análise.

## Known Issues

- O modelo Qwen3 4B continua gerando raciocínio mesmo
  quando o parâmetro `think=False` é enviado ao Ollama.
- Os comandos `/fast` e `/think` alteram corretamente
  o estado interno da aplicação, mas a alternância
  efetiva entre os modos ainda precisa ser validada.