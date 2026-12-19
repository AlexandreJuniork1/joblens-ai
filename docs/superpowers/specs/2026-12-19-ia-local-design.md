# Integração de IA Local — Design

## Intenção

Adicionar uma análise opcional com LLM local ao JobLens AI sem custo, sem chave externa e sem quebrar o analisador básico.

## Objetivos

- Usar Ollama em `http://127.0.0.1:11434` quando disponível.
- Manter a análise determinística como fallback.
- Retornar respostas em português.
- Não adicionar serviços pagos ou dados externos.
- Mostrar na interface se a análise usou IA local ou regras básicas.

## Fora do escopo

- RAG e banco de dados nesta etapa.
- Deploy online.
- API da OpenAI, Anthropic ou qualquer serviço pago.

## Abordagens consideradas

1. API paga: descartada por violar o orçamento de R$ 0.
2. Modelo local via Ollama: escolhida por funcionar sem cobrança e evoluir para RAG depois.
3. Modelo embutido no navegador: descartado por compatibilidade e desempenho incertos.

## Desenho escolhido

O endpoint executa o analisador básico primeiro. Se Ollama responder, a resposta local complementa a análise. Se não responder, a API retorna o resultado básico sem erro para o usuário.

## Regra de comunicação

Toda entrega deve explicar de forma objetiva: o que foi feito, para que serve, resultado e próximo passo.
