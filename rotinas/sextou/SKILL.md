---
name: sextou
description: Fechamento da semana de {{NOME}} em uma página só — marcos, decisões, pontos importantes, pendências que ficam e o que vem na próxima semana. Use quando a pessoa disser /sextou, "sextou", "fecha a semana", "fechamento da semana", "como foi a semana?" ou "o que ficou da semana?". Pensada para sexta à noite, mas roda em qualquer dia. Lê os diários, Decisões, reuniões e Quente.md do Cérebro e a agenda; grava uma nota no Cérebro e atualiza sempre a mesma página.
---

# /sextou

Fechamento da semana em 2 minutos de leitura. Falar com {{NOME}} em português, sem jargão, curto. Não é a revisão semanal (aquela organiza o Cérebro: mover, arquivar); esta conta o que aconteceu e o que fica.

## 1. Janela
Conferir a data com `date`. A semana vai da segunda desta semana até agora. Rodando sábado ou domingo, continua sendo a semana que começou na segunda anterior.

Cada pedido refaz a semana inteira do zero, lendo as fontes de novo. O fechamento anterior da mesma semana é substituído por inteiro (mesma nota, mesma página), nunca duplicado.

## 2. Juntar (nesta ordem; tudo em `~/Cerebro`)
1. **Diários da semana** (`diario/AAAA-MM-DD Diário.md`, segunda até hoje): a fonte principal. Ler inteiros. Se faltar o diário de algum dia, dizer qual.
2. **Decisões.md**: as linhas com data dentro da semana.
3. **Reuniões** em `reunioes/` com data da semana.
4. **Quente.md**: combinados abertos, quem a pessoa está esperando (com o "desde"), próximos 7 dias. Se tem mais de 1 dia, avisar.
5. **O que andou nas notas**: `git log --since=<segunda 00:00> --name-only --format=` dentro de `~/Cerebro` mostra que notas mudaram; tarefas marcadas como feitas (`- [x]`) nos projetos contam como coisas resolvidas.
6. **Google Agenda** (as agendas da seção Google de `~/Cerebro/CLAUDE.md`): compromissos desta semana (para contar) e da próxima segunda a sexta (para o "vem aí").

## 3. Escolher (o que separa um fechamento bom de um diário colado)
- **Título**: uma frase que define a semana, como uma amiga contaria.
- **Marcos** (até 5): o que mudou de verdade. Cada um com a nota ligada.
- **Decisões** (todas da semana, uma linha cada, juntando as do mesmo assunto).
- **Pontos importantes** (até 5): sinais que não são marco nem decisão, mas que a pessoa não pode esquecer.
- **Pendências que ficam** (até 7, prazo antes). Marcar as abertas há mais de uma semana ("arrastando").
- **Esperando alguém**: quem, o quê, desde quando. Destacar quem passou de 3 dias.
- **Números da semana**: só o que dá para contar com certeza (marcos, decisões, compromissos, tarefas feitas).
- **Próxima semana**: os dias mais cheios em uma linha cada e 3 prioridades sugeridas (a pessoa decide).

Nada inventado: cada item precisa vir de uma fonte lida. Na dúvida, deixar de fora.

## 4. Gravar no Cérebro
Nota `diario/AAAA-MM-DD Fechamento da semana.md` com a data da **sexta-feira da semana**, seja qual for o dia do pedido: assim cada semana tem uma nota só. Se já existe, reescrever inteira. Pelo modelo `modelos/fechamento-semanal.md`, com `[[ligações]]` para as notas de projeto, pessoa e reunião. Depois: `cd "$HOME/Cerebro" && git add -A && git commit -m "Fechamento da semana AAAA-MM-DD"`.

As 3 prioridades sugeridas, quando a pessoa concordar, vão para o painel (rotina `painel`).

## 5. Montar a página
Partir de `assets/modelo.html` (mesmo visual do /bomdia; o conteúdo dele é só exemplo) e trocar só o conteúdo:
- **A semana como terreno** (seg a sex): altura de cada dia = decisões + coisas resolvidas no dia; ponto escuro em cada dia com marco; ponto laranja só no maior marco. Embaixo, uma coluna por dia.
- **Números** em quatro colunas.
- **Decisões por assunto**: barras horizontais, depois as que mais pesam numeradas.
- **Esperando alguém**: barra pelo número de dias; laranja para quem passou de 3 dias.
- **Próxima semana como terreno**: altura = carga do dia, um ponto por compromisso, laranja no que mais pesa.
- **3 prioridades** com o número grande em laranja.

## 6. Publicar: sempre o mesmo artefato
- A URL fica em `artefato.txt` (nesta pasta). Se existe: publicar com `action: publish`, `url` dessa URL; ler antes (`action: read`) se a conversa ainda não leu nem publicou esse artefato.
- Sem a ferramenta de publicar páginas (Artifact) nesta conversa: gravar o HTML em `~/Cerebro/paginas/sextou.html` (mesmo arquivo sempre, substituindo) e abrir no navegador (`open` no Mac, `start` no Windows). Comece o arquivo por `<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">` (o modelo não traz esse começo e, sem ele, os acentos saem trocados no Safari).
- Se não existe (primeira vez) ou a URL não abre mais: publicar um novo (ícone `calendar`) e gravar a URL em `artefato.txt`.
- Nunca apagar o artefato sem a pessoa pedir. A semana anterior não se perde: está na nota do Cérebro.

## 7. Responder
Link da página, a frase da semana, e numerados (contagem contínua): os marcos, as pendências que ficam e as 3 prioridades sugeridas, terminando com "concorda com as prioridades?". Uma linha final com o que pode ter ficado de fora (dia sem diário, Quente.md velho, agenda que falhou).

## Sem Google nesta conversa
Se as ferramentas de Agenda e Gmail não aparecerem nesta conversa: siga só com o Cérebro e diga em uma linha que a agenda e o e-mail ficaram de fora.
