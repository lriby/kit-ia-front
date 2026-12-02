# Kit IA do Front

Um kit para nutricionistas montarem, com a ajuda do Claude, duas coisas:

1. **Seu manual pessoal (CLAUDE.md):** ensina o Claude a falar e trabalhar do seu jeito, em todas as conversas. Uns 15 minutos.
2. **Seu segundo cérebro:** uma pasta de notas (ideias, projetos, pessoas, estudos, decisões) que o Claude organiza para você. Ela fica no seu computador, dentro da nuvem que você já usa (iCloud, OneDrive ou Google Drive), para ter cópia de segurança. Uns 40 minutos, dá para fazer em partes.

O Claude te conduz em tudo, passo a passo. Se algo der errado no caminho, é só contar para ele: ele resolve com você.

Você precisa do plano **Pro** do Claude (ou maior).

## Como instalar
1. Instale o **VS Code** (gratuito): code.visualstudio.com → Download → instalar.
2. Abra o VS Code e clique no ícone de **Extensões** (*Extensions*) na barra da esquerda (quatro quadradinhos). Procure **Claude Code**, escolha a da **Anthropic** e clique em **Instalar** (*Install*).
3. Clique no ícone do Claude que apareceu e entre com a sua conta do Claude.
4. No VS Code: **Arquivo → Abrir Pasta…** (*File → Open Folder…*) → **Documentos** → **Abrir**. Se ele perguntar se você confia nos autores da pasta, clique em **Sim, confio nos autores** (*Yes, I trust the authors*). Se o computador perguntar se o VS Code pode acessar a pasta Documentos, clique em **Permitir**.
5. No Claude, escreva:

   **Lê as instruções de github.com/lriby/kit-ia-front, instala o kit do Front e me conduz.**

Pronto. Ele baixa o kit para a sua pasta Documentos e começa pelo manual pessoal.

_O VS Code e o Claude podem aparecer em inglês: os nomes em inglês estão entre parênteses. Quando o Claude pedir permissão para fazer algo, clique no botão de permitir (*Yes* ou *Allow*)._

_Sem VS Code? Também funciona no app do Claude (claude.ai/download), na aba **Code**, escolhendo a pasta Documentos._

## Depois
- **Parou no meio?** Abra o Claude de novo e escreva **continua a montagem do meu cérebro**. O progresso fica salvo.
- **Saiu versão nova do kit?** Escreva **atualiza o kit do Front**.
- **Quer conferir se ficou tudo certo?** Depois da montagem, escreva **confere o meu kit do Front**. O Claude olha tudo, sem mudar nada, e diz o que vale ajustar.
- **Skills prontas:** o kit traz 3 "POPs" prontos para o Claude. Para instalar, escreva **instala as skills prontas do kit do Front**. Funcionam a partir da próxima conversa.
  - **/prontuario:** cole a transcrição da consulta e receba o resumo para o prontuário.
  - **/relatorio:** do prontuário, gera uma apresentação bonita para enviar ao paciente.
  - **/handoff:** quando a conversa ficar longa, gera o resumo para continuar numa conversa nova.

## Bom saber
- **Dados de pacientes não entram** no segundo cérebro (LGPD): ficam no sistema do consultório. E não cole dados de pacientes nas conversas com o Claude. A exceção é o prontuário: peça o consentimento do paciente para gravar a consulta e para usar uma ferramenta de IA no resumo.
- **Privacidade da sua conta:** antes de usar o Claude com qualquer coisa de paciente, abra claude.ai/settings/data-privacy-controls (Configurações › Privacidade) e desligue a chave de ajudar a melhorar os modelos (em inglês, *Help improve our AI models*), a opção que deixa as suas conversas serem usadas para treinar os modelos.
- **A IA pode inventar** números, estudos e referências com toda a confiança. Confira antes de usar com paciente ou em conteúdo.
- O arquivo "exemplo de manual pessoal" mostra como fica um manual pronto.

---

## Para o Claude

Você está lendo isto porque a pessoa pediu para instalar, atualizar ou usar o "kit do Front". Ela é nutricionista e não é programadora: fale em português, sem jargão, uma ação por vez. Se algo falhar, resolva com ela: você é o suporte (ela não tem outra pessoa a quem recorrer).

**A pasta do kit** é a pasta `Kit IA do Front` dentro da pasta Documentos que a pessoa abriu nesta conversa (no Windows com OneDrive, a Documentos pode estar em `OneDrive/Documentos`: é ali mesmo). Se a pasta aberta não for a Documentos, use `~/Documents/Kit IA do Front`. Numa conversa futura, se não souber onde ela está, procure `Kit IA do Front` na pasta aberta, em `~/Documents` e na pasta Documentos de dentro do OneDrive.

**Instalar**
1. Antes de qualquer comando, avise em uma linha o que vai fazer e que, se aparecer um pedido de permissão (do Claude ou do computador), ela deve permitir (o botão pode estar em inglês: *Yes* ou *Allow*).
2. Se a pasta do kit já existir, não sobrescreva: vá para "Atualizar".
3. Veja se há git **sem abrir janela**: no Mac, `xcode-select -p >/dev/null 2>&1 && git --version || echo "sem git"` (nunca rode `git` antes dessa conferência: num Mac sem as ferramentas da Apple, ele abre uma janela de instalação sem aviso); no Windows, `git --version`.
4. Baixe, dentro da pasta Documentos:
   - Com git: `git clone https://github.com/lriby/kit-ia-front.git "Kit IA do Front"`.
   - Sem git (não instale o git agora): baixe `https://github.com/lriby/kit-ia-front/archive/refs/heads/main.zip` e descompacte com `ditto -x -k <zip> .` no Mac (o `unzip` do Mac quebra nos arquivos com acento no nome) ou com `Expand-Archive` do PowerShell no Windows. Renomeie a pasta `kit-ia-front-main` para `Kit IA do Front` e apague o zip.
5. Confira o que chegou: `README.md`, `1 - Monte seu CLAUDE.md.md`, `2 - Monte seu Cérebro.md`, `3 - Confira se deu tudo certo.md`, `exemplo de manual pessoal.md` e as pastas `molde`, `rotinas` e `skills-prontas`. Se faltar algo, apague o que baixou e baixe de novo.
6. Comece: se não existir `~/.claude/CLAUDE.md` (ou se ele ainda for o modelo, com os `[colchetes]` sem preencher), siga `1 - Monte seu CLAUDE.md.md`; se existir preenchido, siga `2 - Monte seu Cérebro.md`. Os dois estão na pasta do kit e foram escritos para você.

**Atualizar:** se a pasta do kit tiver `.git`, `git -C "<pasta do kit>" pull`; se não, baixe o zip de novo (como em "Instalar") e substitua os arquivos, **preservando** o `progresso.md`. Conte em uma linha o que mudou. Depois compare `rotinas/` e `skills-prontas/` do kit com as pastas de mesmo nome em `~/.claude/skills/`: o que estiver instalado e diferente, ofereça atualizar (só com o sim dela), repondo o que já tinha sido preenchido no lugar dos `{{ }}` e sem mexer no `artefato.txt`.

**Conferir:** siga `3 - Confira se deu tudo certo.md`, na pasta do kit. Se o arquivo não existir, atualize o kit antes (como em "Atualizar").

**Continuar a montagem:** leia o `progresso.md` da pasta do kit e siga o `2 - Monte seu Cérebro.md` de onde parou.

**Skills prontas:** copie as pastas de `skills-prontas/` (na pasta do kit) para `~/.claude/skills/` (sem sobrescrever uma que já exista; se existir, pergunte). Diga que funcionam a partir da próxima conversa e repita o cuidado com dados de pacientes.
