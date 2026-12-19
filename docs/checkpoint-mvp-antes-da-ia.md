# Checkpoint: MVP antes da IA local

## O que está pronto

- API FastAPI funcionando.
- Interface web em português.
- Campo para descrição da vaga.
- Campo para perfil da pessoa candidata.
- Score de compatibilidade.
- Lista de competências encontradas.
- Lista de competências ausentes.
- Recomendações de próximos estudos.
- Teste automatizado do analisador.

## Como funciona agora

O analisador atual usa regras transparentes e palavras-chave. Ele não chama uma LLM, não usa API externa e não gera custo.

## Próxima mudança

Adicionar uma camada opcional de IA local. A regra será:

1. o sistema continua funcionando sem IA;
2. quando o modelo local estiver disponível, ele melhora a análise;
3. nenhuma chave paga será adicionada;
4. se a IA local falhar, o analisador básico continua respondendo.

## Decisão de custo

Esta versão é um ponto seguro para voltar caso a integração local de IA cause problemas. O projeto continua com orçamento de R$ 0.
