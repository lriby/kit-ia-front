---
name: painel
description: Painel de {{NOME}}: uma página com as prioridades da semana, os projetos ativos e o próximo passo de cada um, os próximos 7 dias, as tarefas soltas, quem a pessoa está esperando e as áreas. Use quando a pessoa disser "painel", "atualiza o painel", "meus projetos", "minhas prioridades", "o que tenho pendente" ou "feito: ...". Também roda no fim do "fecha o dia", do "sextou" e da revisão semanal.
---

# Painel

Substitui um app de tarefas. **As tarefas moram nas notas do Cérebro** (`~/Cerebro`), como caixinhas `- [ ]`; o painel só mostra. Assim cada coisa mora num lugar só e a pessoa pode marcar como feita na própria nota ou pedindo aqui.

## Como as tarefas são escritas (vale para todas as rotinas)
- Tarefa de um projeto: na seção "Próximos passos" da nota do projeto, em ordem. A primeira caixa aberta é o **próximo passo**.
- Tarefa solta (não é de projeto): na seção "Tarefas soltas" do `Quente.md`.
- Prazo, quando houver, no fim da linha: `- [ ] Pedir orçamento da diagramação · até 2026-11-20`.
- "Feito: X": achar a caixa (`grep -rn "\- \[ \]" "$HOME/Cerebro"`), marcar `- [x]` e acrescentar ` · feito 2026-11-10`. Se houver dúvida entre duas, perguntar.
- Prioridades da semana: seção "Prioridades da semana" do `Quente.md` (3 itens). Vêm da revisão semanal ou do /sextou, quando a pessoa concorda.

## 1. Juntar
1. `date`.
2. `Quente.md`: prioridades, tarefas soltas, esperando alguém, próximos 7 dias.
3. Cada nota de `1-projetos/` com `status: ativo`: nome, área (cabeçalho `area`), prazo, próximos passos (contar `- [x]` e `- [ ]`), e há quantos dias não muda (`git log -1 --format=%cs -- "arquivo"`; sem histórico, a data do arquivo).
4. `2-areas/`: a última data em que alguma nota de cada área mudou.
5. Google Agenda de hoje até 6 dias depois (as agendas da seção Google de `~/Cerebro/CLAUDE.md`), juntando com o Quente.md.

## 2. Preencher os dados
A página desenha tudo sozinha (calendário da semana, anéis de progresso, régua de prazos, bolhas das áreas, selos de estado). **Você só troca o bloco `<script id="dados" type="application/json">`** de `assets/modelo.html`; o resto do arquivo não muda. O conteúdo que vem no modelo é exemplo.

Campos (datas `AAAA-MM-DD`, horas `HH:MM`, JSON válido). Toda data vai completa: se a nota trouxer só o mês ("até março"), use o último dia do mês; sem data, `null` em `prazo` e a data de hoje em `desde`. As linhas de exemplo do molde do `Quente.md` (com "AAAA-MM-DD" escrito) não são itens.
- `atualizado`: agora, `AAAA-MM-DDTHH:MM`. `hoje`: a data de hoje.
- `frase`: uma frase sobre a semana, como uma amiga diria.
- `areas`: cada pasta de `2-areas/`: `nome` (curto: uma ou duas palavras, até uns 12 caracteres, como "Conteúdo" e não "Conteúdo e Instagram", porque vai dentro de uma bolha; use esse mesmo nome em todos os campos `area` abaixo), `notas` (quantos arquivos .md, sem README), `ultima` (a data da última mudança em alguma nota da área). A ordem define a cor de cada área (até 6 cores; mantenha sempre a mesma ordem).
- `prioridades`: as 3 do `Quente.md`: `titulo`, `detalhe` (uma linha), `area`.
- `projetos`: os ativos: `nome`, `area`, `proximo` (primeira caixa aberta), `depois` (a segunda), `prazo` (ou `null`), `feitas`, `total`, `mudou` (última mudança da nota).
- `agenda`: compromissos de hoje até 6 dias depois: `dia`, `inicio`, `fim` (ou `null`), `titulo`, `area` (a área que mais combina; se nenhuma, deixe `null`). Dia inteiro sem horário: não entra no calendário; se importar, vira tarefa com prazo.
- `tarefas`: as soltas, abertas: `titulo`, `prazo` (ou `null`), `area`.
- `esperando`: `quem`, `oque`, `desde`.
Nada inventado; o que não tiver fonte fica de fora (lista vazia `[]` vira uma mensagem simpática na página).

## 3. Publicar
- Copie `assets/modelo.html` para um arquivo temporário da sessão, troque só o bloco de dados e confira que o JSON é válido (`python3 -c "import json,re,sys;s=open(sys.argv[1]).read();json.loads(re.search(r'id=\"dados\"[^>]*>(.*?)</script>',s,re.S).group(1))" arquivo.html`). Sem `python3` (Windows; ou Mac em que `xcode-select -p` falha, onde rodar `python3` abriria uma janela de instalação): não instale nada; confira relendo o bloco (aspas, vírgulas e chaves).
- A URL fica em `artefato.txt` (nesta pasta). Se existe: publicar com `action: publish` e `url`; ler antes (`action: read`) se a conversa ainda não leu nem publicou esse artefato. Se não existe ou não abre mais: publicar um novo (ícone `list`), gravar a URL em `artefato.txt` e oferecer fixar na barra lateral do claude.ai.
- Sem a ferramenta de publicar páginas (Artifact) nesta conversa: gravar o HTML em `~/Cerebro/paginas/painel.html` (mesmo arquivo sempre, substituindo) e abrir no navegador (`open` no Mac, `start` no Windows). Comece o arquivo por `<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">` (o modelo não traz esse começo e, sem ele, os acentos saem trocados no Safari).
- Nunca criar outro painel e nunca apagar sem a pessoa pedir.
- Se mudou alguma nota (ex.: "feito: …"): `cd "$HOME/Cerebro" && git add -A && git commit -m "Painel: <resumo>"`.

## 4. Responder
Link do painel e, em até 4 linhas numeradas, o que mais pede atenção agora.

## Sem Google nesta conversa
Se as ferramentas de Agenda e Gmail não aparecerem nesta conversa: siga só com o Cérebro e diga em uma linha que a agenda e o e-mail ficaram de fora.
