---
name: bomdia
description: Resumo da manhã de {{NOME}} em uma página só. Use quando a pessoa disser /bomdia, "bom dia", "o que temos pra hoje?" ou pedir o resumo do dia. Lê o Quente.md do Cérebro, a agenda e o e-mail, e atualiza sempre a mesma página.
---

# /bomdia

Página de 30 segundos com o formato do dia. Falar com {{NOME}} em português, sem jargão, curto.

## 1. Juntar (nesta ordem)
1. `~/Cerebro/Quente.md`: agenda da semana, combinados abertos, quem a pessoa está esperando. Conferir a data com `date`. Se o Quente.md tem mais de 1 dia, avisar na resposta.
2. Google Agenda: hoje e amanhã (00:00 de hoje até 23:59 de amanhã), só as agendas da seção Google de `~/Cerebro/CLAUDE.md`.
3. Gmail: não lidos dos últimos 2 dias, pelo critério da seção Google de `~/Cerebro/CLAUDE.md`, ignorando promoção, notícia e aviso automático. Interessam pedidos de pessoas e vencimentos reais.
4. Juntar a agenda do Google com a do Quente.md. Compromisso que só está no Quente.md entra no desenho (hora sem duração: ponto pequeno).

Não há acesso ao WhatsApp. Dizer isso em uma linha no fim se algo pode ter ficado de fora.

## 2. Escolher "Precisa de você"
Até 5 itens, só o que custa algo se ficar para amanhã: alguém esperando, prazo próximo, pagamento. Vêm do Quente.md (combinados abertos e "esperando alguém"), das tarefas com data em `~/Cerebro` (`grep -rn "\- \[ \]"`), do e-mail e da agenda. Cada item com link quando houver.
Sem botões na página.

## 3. Montar a página
Partir de `assets/modelo.html` (já traz a fonte embutida, o visual e o desenho do terreno; o conteúdo dele é só exemplo). Trocar só o conteúdo: data, título (uma frase, como uma amiga entregando o dia), terreno (altura = carga; ponto escuro em cada compromisso; sol laranja só um), três trechos do dia, lista "Precisa de você". Escrever o HTML num arquivo temporário (a pasta temporária da sessão).

## 4. Publicar: sempre o mesmo artefato
- A URL fica em `artefato.txt` (nesta pasta). Se existe: publicar com `action: publish`, `url` dessa URL e o mesmo arquivo. Ler antes (`action: read`) se a conversa ainda não leu nem publicou esse artefato.
- Sem a ferramenta de publicar páginas (Artifact) nesta conversa: gravar o HTML em `~/Cerebro/paginas/bomdia.html` (mesmo arquivo sempre, substituindo) e abrir no navegador (`open` no Mac, `start` no Windows). Comece o arquivo por `<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">` (o modelo não traz esse começo e, sem ele, os acentos saem trocados no Safari).
- Se `artefato.txt` não existe (primeira vez) ou a URL não abre mais: publicar um novo (ícone `sun`) e gravar a URL em `artefato.txt`.
- Nunca criar outro artefato além desse e nunca apagar sem a pessoa pedir.

## 5. Responder
Link da página, agenda do dia em 3 linhas, itens de "Precisa de você" numerados, e a linha do que ficou de fora.

## Sem Google nesta conversa
Se as ferramentas de Agenda e Gmail não aparecerem nesta conversa: siga só com o Cérebro e diga em uma linha que a agenda e o e-mail ficaram de fora.
