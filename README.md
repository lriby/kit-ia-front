# Kit IA do Front

Um kit para nutricionistas montarem, com a ajuda do Claude, duas coisas:

1. **Seu manual pessoal (CLAUDE.md):** ensina o Claude a falar e trabalhar do seu jeito, em todas as conversas. Uns 15 minutos.
2. **Seu segundo cérebro:** uma pasta de notas no seu computador (ideias, projetos, pessoas, estudos, decisões) que o Claude organiza para você. Uns 40 minutos, dá para fazer em partes.

O Claude te conduz em tudo, passo a passo. Se algo der errado no caminho, é só contar para ele: ele resolve com você.

Você precisa do plano **Pro** do Claude (ou maior).

## Como instalar
1. Instale o **VS Code** (gratuito): code.visualstudio.com → Download → instalar.
2. Abra o VS Code e clique no ícone de **Extensões** na barra da esquerda (quatro quadradinhos). Procure **Claude Code**, escolha a da **Anthropic** e clique em **Instalar**.
3. Clique no ícone do Claude que apareceu e entre com a sua conta do Claude.
4. No VS Code: **Arquivo → Abrir Pasta…** → **Documentos** → **Abrir**.
5. No Claude, escreva:

   **Instala o kit do Front (github.com/lriby/kit-ia-front) e me conduz.**

Pronto. Ele baixa o kit para a sua pasta Documentos e começa pelo manual pessoal.

_Sem VS Code? Também funciona no app do Claude (claude.ai/download), na aba **Code**, escolhendo a pasta Documentos._

## Depois
- **Parou no meio?** Abra o Claude de novo e escreva **continua a montagem do meu cérebro**. O progresso fica salvo.
- **Saiu versão nova do kit?** Escreva **atualiza o kit do Front**.
- **Skills prontas:** o kit traz 3 "POPs" prontos para o Claude. Para instalar, escreva **instala as skills prontas do kit do Front**. Funcionam a partir da próxima conversa.
  - **/prontuario:** cole a transcrição da consulta e receba o resumo para o prontuário.
  - **/relatorio:** do prontuário, gera uma apresentação bonita para enviar ao paciente.
  - **/handoff:** quando a conversa ficar longa, gera o resumo para continuar numa conversa nova.

## Bom saber
- **Dados de pacientes não entram** no segundo cérebro (LGPD): ficam no sistema do consultório. E não cole dados de pacientes nas conversas com o Claude. A exceção é o prontuário: peça o consentimento do paciente para gravar a consulta e tire CPF, telefone e endereço da transcrição antes de colar.
- **A IA pode inventar** números, estudos e referências com toda a confiança. Confira antes de usar com paciente ou em conteúdo.
- O arquivo "exemplo de manual pessoal" mostra como fica um manual pronto.

---

## Para o Claude

Você está lendo isto porque a pessoa pediu para instalar, atualizar ou usar o "kit do Front". Ela é nutricionista e não é programadora: fale em português, sem jargão, uma ação por vez.

**Instalar**
1. Confira se `~/Documents/Kit IA do Front` já existe. Se existir, não sobrescreva: vá para "Atualizar".
2. Baixe para `~/Documents/Kit IA do Front`:
   - Com git disponível (no Mac, confira antes com `xcode-select -p >/dev/null 2>&1`, porque rodar `git` sem as ferramentas da Apple abre uma janela de instalação): `git clone https://github.com/lriby/kit-ia-front.git ~/Documents/"Kit IA do Front"`.
   - Sem git: baixe `https://github.com/lriby/kit-ia-front/archive/refs/heads/main.zip`, descompacte e renomeie a pasta `kit-ia-front-main` para `Kit IA do Front`, dentro de `~/Documents`.
   - Antes de baixar, avise que pode aparecer um pedido de permissão e que ela deve clicar em **Sim**.
3. Comece: se não existir `~/.claude/CLAUDE.md`, siga `~/Documents/Kit IA do Front/1 - Monte seu CLAUDE.md.md`; se existir, siga `2 - Monte seu Cérebro.md`. Os dois arquivos estão escritos para você.

**Atualizar:** se a pasta tiver `.git`, `git -C ~/Documents/"Kit IA do Front" pull`; se não, baixe o zip de novo e substitua os arquivos, **preservando** o `progresso.md`. Conte em uma linha o que mudou.

**Continuar a montagem:** leia `~/Documents/Kit IA do Front/progresso.md` e siga o `2 - Monte seu Cérebro.md` de onde parou.

**Skills prontas:** copie as pastas de `~/Documents/Kit IA do Front/skills-prontas/` para `~/.claude/skills/` (sem sobrescrever uma que já exista; se existir, pergunte). Diga que funcionam a partir da próxima conversa e repita o cuidado com dados de pacientes.
