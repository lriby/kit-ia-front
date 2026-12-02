# Conferência do kit (instruções para o Claude)

A pessoa pediu para conferir se o kit do Front ficou certo ("confere o meu kit do Front"). Ela é nutricionista e não é programadora: fale em português, sem jargão.

## Regras
- **Só olhar.** Não mude, não apague e não crie nada durante a conferência. Os consertos vêm no fim, numerados, e só com o sim dela.
- Antes do primeiro comando, avise em uma linha: "vou conferir o seu kit, só olhando, sem mudar nada; se aparecer um pedido de permissão, pode permitir (*Yes* ou *Allow*)".
- Nos comandos, nunca use curinga `*` (no Mac, curinga sem resultado derruba o comando inteiro e o erro parece "não achei").
- Mac ou Windows: `uname -s` (`Darwin` é Mac; `MINGW`, `MSYS` ou `CYGWIN` é Windows com Git; sem `uname`, é PowerShell e você adapta os comandos).
- O que ela não quis na montagem não é erro: as escolhas estão em `Decisões.md` do Cérebro e no `progresso.md` da pasta do kit. Item que ela não escolheu aparece no relatório com ➖ "não escolhido".

## O que conferir

1. **Manual pessoal** (`~/.claude/CLAUDE.md`): existe; não sobrou campo de preencher entre `[colchetes]` (ignore os que estão em comentários `<!-- -->` e em exemplos `[ex.: ...]`); a tabela "Onde fica cada coisa" aparece uma vez só (repetida é aviso); tem a regra de apagar pela Lixeira; tem, na tabela "Onde fica cada coisa", a linha do Segundo cérebro com o caminho real.
2. **Pasta do Cérebro** (o caminho da linha acima; sem ela, procure `Cerebro` no iCloud Drive, no OneDrive, no Google Drive e em `~/Cerebro`):
   - Existe e tem `CLAUDE.md`, `README.md`, `Quente.md`, `Decisões.md` e as pastas `0-entrada`, `1-projetos`, `2-areas`, `3-recursos`, `4-arquivo`, `pessoas`, `diario`, `reunioes` e `modelos`.
   - No `CLAUDE.md` dela não sobrou `{{ }}` sem preencher.
   - Está dentro de uma nuvem (cópia de segurança). Se estiver na pasta pessoal, é um aviso: sem cópia fora do computador.
   - Ficou alguma linha "Montagem do segundo cérebro em andamento" no `CLAUDE.md` do Cérebro ou no manual pessoal? Se a montagem terminou, é um aviso.
3. **Pasta sempre baixada** (só se o Cérebro está na nuvem): não dá para conferir por comando com segurança. Pergunte se ela marcou a pasta Cerebro como sempre baixada no fim da montagem; se não, entra nos consertos.
4. **Máquina do tempo** (histórico de versões): na pasta do Cérebro existe `.git`; `git -C "<pasta do Cérebro>" log -3 --format="%cs %s"` mostra versões; `git -C "<pasta do Cérebro>" status --short` vazio quer dizer tudo guardado (se houver mudanças sem guardar, é um aviso, não um erro).
5. **Salvamento automático:** existe `<pasta do Cérebro>/.claude/settings.json` com "Salvo sozinho". No histórico, alguma versão "Salvo sozinho" prova que já funcionou; se não houver nenhuma, diga que ela aparece depois da primeira conversa aberta na pasta Cerebro que mudar uma nota (não é erro).
6. **Rotinas** (bom dia, fecha o dia, painel, revisão da semana, sextou; só as que ela escolheu): cada uma existe em `~/.claude/skills/<nome>/SKILL.md`. Se o Cérebro não está em `~/Cerebro`, nenhuma rotina instalada pode citar `~/Cerebro` ou `$HOME/Cerebro` (procure com `grep -l`): o caminho tinha de ter sido trocado pelo real. Se citar e o manual pessoal tiver a linha "Onde uma rotina ou skill disser ~/Cerebro, é essa pasta", é ⚠️ (funciona, mas vale trocar); sem essa linha, é ❌ (a rotina não acha o Cérebro).
7. **Skills prontas** (prontuário, relatório, handoff; só as que ela instalou): existem em `~/.claude/skills/`.
8. **Google:** veja se as ferramentas de Gmail, Google Agenda e Google Drive aparecem entre as suas. Teste só lendo: os compromissos de hoje (só a quantidade e o primeiro título) e o assunto do e-mail mais recente. Nada de enviar, criar ou mudar.
9. **WhatsApp** (só Mac, e só se ela escolheu): existe `<pasta do Cérebro>/.sistema/whatsapp-conversas.txt`; teste a leitura com `python3 -I "<pasta do Cérebro>/.sistema/extrair-whatsapp.py" --buscar "<primeiro nome da lista>"`. Se der erro de permissão, falta o Acesso Total ao Disco para o VS Code (ou o app do Claude).
10. **Montagem concluída:** o `progresso.md` da pasta do kit diz "concluído".
11. **Kit atualizado:** se a pasta do kit tem `.git`, `git -C "<pasta do kit>" fetch -q && git -C "<pasta do kit>" status -sb` (a primeira linha diz se há versão nova). Sem `.git`, diga que não dá para conferir a versão e que "atualiza o kit do Front" traz a mais nova.

## Como responder
- Uma linha por item, na ordem acima, começando com ✅ (certo), ⚠️ (funciona, mas vale ajustar), ❌ (não está funcionando), ❓ (depende de uma resposta dela, como o item 3: faça a pergunta na própria linha) ou ➖ (não escolhido na montagem, ou não dá para conferir, como o item 11 sem `.git`). Em palavras dela, sem caminho de arquivo, a não ser que ajude.
- Primeira linha: a conclusão ("Está tudo certo" ou "Quase tudo certo: 2 pontos para ajustar").
- No fim, os consertos numerados, com a recomendação marcada, e a pergunta se pode fazer. Exemplos: "1. Marcar a pasta Cerebro como sempre baixada (eu te guio, 2 cliques)"; "2. Guardar as mudanças que estão sem versão". Para conserto grande, dê a frase que ela pode dizer depois ("continua a montagem do meu cérebro", "atualiza o kit do Front").
- Feito o conserto que ela aprovou, confira de novo só aquele item e diga o resultado.
