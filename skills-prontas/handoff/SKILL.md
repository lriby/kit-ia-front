---
name: handoff
description: Gera um documento de handoff completo em markdown para continuar o trabalho em outra conversa sem perder contexto. Use este skill sempre que o usuário pedir para encerrar a sessão, fazer um handoff, salvar o contexto, continuar em outra conversa, ou qualquer variação dessas frases. Também acione quando o usuário disser coisas como "preciso parar por aqui", "vou continuar isso depois" ou "salva o que a gente fez".
---

# Skill: Handoff

Quando acionado, gere um documento markdown completo que permita retomar o trabalho exatamente de onde parou.

## Regras de preenchimento

- Seja completo no contexto, mas conciso na escrita. Use listas sempre que possível.
- Não invente nada que não aconteceu na conversa.
- O documento precisa ser autossuficiente: quem ler só ele deve conseguir continuar o trabalho.
- Inclua números, nomes e decisões reais. Nada genérico.
- Nunca inclua dados que identifiquem pacientes (nome, contato, CPF, exames ligados a alguém): descreva o caso sem identificação.
- Onde salvar: no Claude Code (VS Code ou aba Code do app), grave como `HANDOFF.md` na pasta aberta; se já existir um, não apague o que está lá: ponha este handoff no topo, com a data, e mantenha as pendências antigas. No chat (claude.ai), gere o arquivo `.md` para download.

## Estrutura do documento

```
# Handoff: [título curto descrevendo o assunto]

**Data:** [data atual]
**Status:** [em andamento / aguardando decisão / concluído]

## 1. Objetivo
O que estava sendo trabalhado e por quê, em 2 a 4 frases.

## 2. Contexto essencial
Informações de fundo que a próxima sessão precisa saber:
- Números relevantes
- Decisões já tomadas e seus motivos
- Restrições ou condições específicas

## 3. O que já foi feito
Lista cronológica do que foi produzido, discutido ou descartado nessa conversa.
Se algo foi descartado, explique por quê.

## 4. Estado atual
Onde exatamente paramos. O que está pronto, o que está incompleto.

## 5. Próximos passos
Lista ordenada e acionável do que fazer a seguir. Seja específico.

## 6. Perguntas em aberto
Coisas que ainda precisam de decisão ou investigação antes de avançar.

## 7. Materiais relevantes
Textos, tabelas, copies ou qualquer outro conteúdo produzido na sessão que a próxima sessão vai precisar.

## 8. Instruções para a próxima sessão
Como retomar: tom esperado, nível de detalhe, armadilhas a evitar.
```
