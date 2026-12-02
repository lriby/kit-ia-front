---
name: "prontuario"
description: "Gera o resumo de uma consulta nutricional para montar o prontuário do paciente. Use este skill sempre que o usuário colar uma transcrição de consulta e pedir um resumo, prontuário, registro ou anotação da consulta. Também acione quando o usuário disser \"anota essa consulta\", \"resume essa consulta\" ou \"monta o prontuário\"."
---

# Skill: Prontuário de Consulta

Quando acionado, siga este fluxo:

## Passo 0: Cuidado com os dados do paciente (LGPD)

- Se a transcrição trouxer sobrenome, CPF, telefone, e-mail ou endereço do paciente, não repita no prontuário e avise em uma linha: "da próxima vez, dá para tirar esses dados antes de colar".
- Do nome, use só o primeiro nome (nunca o nome completo): o nome completo a nutricionista põe depois, no sistema do consultório.
- Não grave a transcrição nem o prontuário em arquivo ou no segundo cérebro: o prontuário vai para o sistema do consultório.
- Lembre, só na primeira vez da conversa: gravar a consulta pede o consentimento do paciente.

---

## Passo 1: Identificar o tipo de consulta

Se o tipo de consulta não estiver claro na transcrição ou no pedido do usuário, pergunte antes de gerar o prontuário:

"Essa é uma primeira consulta ou um retorno?"

Aguarde a resposta antes de continuar.

---

## Passo 2: Gerar o prontuário no chat

Gere o prontuário como texto diretamente na conversa, sem criar arquivo.

### Regras de formatação

- Use apenas o que aparecer na transcrição. Se uma informação não foi mencionada, omita o tópico inteiro — não deixe campos vazios.
- Não invente nem infira nada que não esteja na transcrição.
- Prefira bullet points a texto corrido sempre que houver dois ou mais itens.
- Quando houver informação suficiente sobre recordatório alimentar ou rotina (horários, refeições, treinos por dia da semana), monte uma tabela com os dias da semana.
- Sempre escolha a formatação que deixar a informação mais clara e fácil de consultar.
- No cabeçalho, só o primeiro nome do paciente, se mencionado na transcrição.

---

## Estrutura para PRIMEIRA CONSULTA

**Prontuário — Primeira Consulta**
**Data:** [data mencionada ou deixar em branco]
**Paciente:** [só o primeiro nome, se mencionado]

---

**Objetivo**
- Meta principal do paciente
- Motivação ou contexto que o trouxe à consulta

---

**Dados antropométricos**
- Peso:
- Altura:
- IMC:
- % gordura:
- Massa muscular:
- Outros dados coletados:
- Pendências: [exames ou medidas solicitadas para próxima consulta]

---

**Histórico clínico**
- Condições de saúde:
- Medicamentos em uso:
- Histórico familiar relevante:
- Cirurgias ou internações relevantes:

---

**Exames laboratoriais**
Liste apenas os exames com alterações relevantes mencionados na consulta.
- [Exame]: [resultado e relevância clínica]

---

**Comportamento alimentar**
- Relação com a comida:
- Comer emocional:
- Restrições ou aversões:
- Preferências alimentares:
- Histórico de dietas anteriores:

---

**Recordatório alimentar**
Se houver informação suficiente por dia da semana, monte a tabela abaixo. Caso contrário, use bullet points descrevendo os padrões relatados.

| Refeição | Dias úteis | Fim de semana |
|---|---|---|
| Café da manhã | | |
| Lanche manhã | | |
| Almoço | | |
| Lanche tarde | | |
| Jantar | | |
| Ceia | | |

---

**Rotina**
Se houver informação suficiente por dia da semana, monte a tabela abaixo. Caso contrário, use bullet points descrevendo a rotina relatada.

| | Seg | Ter | Qua | Qui | Sex | Sáb | Dom |
|---|---|---|---|---|---|---|---|
| Treino | | | | | | | |
| Horário treino | | | | | | | |
| Trabalho | | | | | | | |
| Dorme | | | | | | | |
| Acorda | | | | | | | |

Tipo de treino: [descrever]

---

**Conduta definida**

*Abordagem geral*
- [Estratégia definida pelo nutricionista]

*[Orientações específicas — ex: almoço, jantar, lanches]*
- [Bullet points com as orientações passadas]

*Suplementação*
- [Suplemento]: [dose e horário]

*Monitoramento*
- [O que o paciente vai acompanhar e reportar]

---

**Metas e próximos passos**
- Metas até o próximo retorno:
- Data do retorno:

---

**Observações**
Qualquer informação relevante que não se encaixa nos tópicos acima.

---

## Estrutura para RETORNO

**Prontuário — Retorno**
**Data:** [data mencionada ou deixar em branco]
**Paciente:** [só o primeiro nome, se mencionado]

---

**Dados antropométricos**
- Peso atual:
- Peso anterior:
- Variação:
- Outros dados coletados:

---

**Evolução desde a última consulta**
- Como o paciente se sentiu no período:
- Principais mudanças observadas:

---

**Adesão ao plano**
- O que foi seguido:
- O que não foi seguido e por quê:

---

**Dificuldades relatadas**
- Obstáculos práticos:
- Obstáculos emocionais ou comportamentais:

---

**Exames novos**
Liste apenas os exames com alterações relevantes trazidos nessa consulta.
- [Exame]: [resultado e relevância clínica]

---

**Informações clínicas novas**
Liste apenas mudanças em relação ao que já constava no prontuário anterior.
- Mudanças em condições de saúde:
- Mudanças em medicamentos:
- Outras informações novas:

---

**Recordatório alimentar**
Se houver informação suficiente por dia da semana, monte a tabela abaixo. Caso contrário, use bullet points descrevendo os padrões relatados.

| Refeição | Dias úteis | Fim de semana |
|---|---|---|
| Café da manhã | | |
| Lanche manhã | | |
| Almoço | | |
| Lanche tarde | | |
| Jantar | | |
| Ceia | | |

---

**Rotina atual**
Se houver informação suficiente por dia da semana, monte a tabela abaixo. Caso contrário, use bullet points descrevendo a rotina relatada.

| | Seg | Ter | Qua | Qui | Sex | Sáb | Dom |
|---|---|---|---|---|---|---|---|
| Treino | | | | | | | |
| Horário treino | | | | | | | |
| Trabalho | | | | | | | |
| Dorme | | | | | | | |
| Acorda | | | | | | | |

---

**Ajustes no plano**

*Abordagem geral*
- [O que mudou na estratégia e por quê]

*[Orientações ajustadas — ex: almoço, jantar, lanches]*
- [Bullet points com os ajustes feitos]

*Suplementação*
- Alterações em relação à prescrição anterior:

---

**Metas e próximos passos**
- Metas até o próximo retorno:
- Data do retorno:

---

**Observações**
Qualquer informação relevante que não se encaixa nos tópicos acima.
