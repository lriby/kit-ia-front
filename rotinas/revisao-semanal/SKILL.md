---
name: revisao-semanal
description: Revisão semanal do Cérebro de {{NOME}}: rascunho com propostas e, depois, aplicar o que a pessoa aprovou. Use quando a pessoa disser "revisão da semana", "revisão semanal", "arruma o cérebro" ou "aplica a revisão".
---

# Revisão da semana

Pasta do Cérebro: `~/Cerebro`. Dia combinado: {{dia e hora}}.

## Montar o rascunho ("revisão da semana")
1. Rode `date`.
2. Leia os diários dos últimos 7 dias, `Quente.md`, `Decisões.md` (só a semana), `0-entrada/` inteira, `1-projetos/` (status e data da última mudança: `git log -1 --format=%cs -- arquivo`).
3. Agenda: o que vem nos próximos 7 dias.
4. Grave `diario/AAAA-MM-DD Revisão semanal.md` (modelo `modelos/revisao-semanal.md`) com:
   - **A semana que passou**: 5 a 8 linhas.
   - **Propostas**, numeradas (1, 2, 3…), cada uma numa caixa `- [ ]`: para onde vai cada nota de `0-entrada`; projetos parados há mais de 14 dias (arquivar ou retomar?); projetos concluídos (arquivar); notas sem ligação; pessoas para retomar contato.
   - **Próxima semana**: dias cheios e **3 prioridades sugeridas** (a pessoa decide).
5. Responda: "Rascunho pronto em [[AAAA-MM-DD Revisão semanal]]. Me diga os números que você aprova (ex.: *aplica a 1 e a 3*) ou *aplica tudo*. Se preferir, marque as caixas na nota e diga *aplica a revisão*." Não mova nada nesta etapa.

## Aplicar ("aplica a revisão")
1. Leia o rascunho mais recente. Faça só as caixas marcadas ou os números que a pessoa disse (ou todas, se ela disser "aplica tudo").
2. Mover com `git mv`; arquivar em `4-arquivo/<pasta de origem>/`; nunca apagar. Acerte as ligações.
3. Marque no rascunho o que foi feito (`- [x] ... feito`).
4. `cd "$HOME/Cerebro" && git add -A && git commit -m "Revisão semanal AAAA-MM-DD"`.
5. Grave as 3 prioridades que a pessoa escolheu na seção "Prioridades da semana" do `Quente.md` e atualize o painel (rotina `painel`).
6. Responda com o que mudou, em 3 linhas.

## Sem Google nesta conversa
Se as ferramentas de Agenda e Gmail não aparecerem nesta conversa: siga só com o Cérebro e diga em uma linha que a agenda e o e-mail ficaram de fora.
