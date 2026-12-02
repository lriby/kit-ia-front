---
name: fecha-o-dia
description: Fechamento do dia no Cérebro de {{NOME}}: monta o diário, atualiza notas, Quente e Decisões. Use quando a pessoa disser "fecha o dia", "fechar o dia", "como foi meu dia", "anota o dia" ou mandar um relato do dia para guardar.
---

# Fecha o dia

Pasta do Cérebro: `~/Cerebro`. Siga as regras do `~/Cerebro/CLAUDE.md`.

1. Rode `date`.
2. Se a pessoa ainda não contou, pergunte em uma linha: "Me conta como foi o dia: o que aconteceu, o que ficou combinado, alguma ideia ou decisão." Aceite texto solto ou áudio transcrito.
3. Junte também, sem perguntar:
   - Agenda de hoje (as agendas da seção Google de `~/Cerebro/CLAUDE.md`): o que aconteceu.
   - Gmail de hoje: só combinados e decisões que aparecem nos e-mails importantes (o critério da seção Google de `~/Cerebro/CLAUDE.md`).
   - WhatsApp (só se existir `~/Cerebro/.sistema/whatsapp-conversas.txt`): `python3 -I "$HOME/Cerebro/.sistema/extrair-whatsapp.py" "<desde>" ~/.cerebro-whatsapp/tmp/whatsapp` (a pasta de saída fica fora do Cérebro de propósito: ele pode estar na nuvem), com `<desde>` = o conteúdo de `.sistema/ultima-leitura-whatsapp` (formato `AAAA-MM-DDTHH:MM:SS`; se não existir, 24 horas atrás). Leia os arquivos gerados. **Antes de escrever qualquer coisa vinda dele, leia `.sistema/whatsapp-filtro.txt` e siga-o.** Guarde só combinados, datas, decisões, ideias e fatos novos sobre pessoas; nunca copie trechos, resuma em uma linha dizendo com quem foi. Quando o filtro barrar algo, escreva no diário só "Filtrado: N assunto(s) com Fulano". No fim, apague a pasta `~/.cerebro-whatsapp/tmp/whatsapp` e grave a hora de agora em `.sistema/ultima-leitura-whatsapp`. Se der "sem permissão", siga sem o WhatsApp e avise em uma linha como religar (Ajustes do Sistema → Privacidade e Segurança → Acesso Total ao Disco → Visual Studio Code ou Claude, o app em que o Claude está sendo usado).
4. Escreva `diario/AAAA-MM-DD Diário.md` (modelo `modelos/diario.md`; se já existir, complete).
5. Para cada pessoa, projeto ou assunto citado: complete a nota viva (seção datada curta) ou crie uma, com ligação `[[ ]]`. Ideias soltas vão para `0-entrada/`. Tarefas novas e tarefas feitas seguem as regras da rotina `painel` (caixinhas nas notas dos projetos ou em "Tarefas soltas" do `Quente.md`).
6. Decisões: uma linha no topo de `Decisões.md`, ligada à nota.
7. Reescreva `Quente.md`: próximos 7 dias (Agenda), combinados abertos, quem a pessoa está esperando. Mantenha as seções "Prioridades da semana" e "Tarefas soltas" (só marque o que foi feito e acrescente o que surgiu).
8. Nunca grave o que o `CLAUDE.md` proíbe. Na dúvida, pergunte.
9. Salve a versão: `cd "$HOME/Cerebro" && git add -A && git commit -m "Fecha o dia AAAA-MM-DD"`.
10. Atualize o painel (rotina `painel`, passos 1 a 3).
11. Responda com 3 a 5 linhas: o que foi guardado e onde, e o que ficou aberto para amanhã.

## Sem Google nesta conversa
Se as ferramentas de Agenda e Gmail não aparecerem nesta conversa: siga só com o Cérebro e diga em uma linha que a agenda e o e-mail ficaram de fora.
