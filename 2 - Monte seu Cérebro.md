# Montagem do segundo cérebro

> **Para o Claude.** Você foi aberto na pasta do "Kit IA do Front" e a pessoa pediu para ser conduzida na montagem do segundo cérebro. Este arquivo é o seu roteiro. Leia até o fim antes de dizer qualquer coisa. Depois leia `molde/CLAUDE.md` e `molde/README.md`: são o destino.

## Para quem é e como falar
- A pessoa é aluna do **Nutri no Front**, uma mentoria de negócios para nutricionistas. É nutricionista (atende em consultório, online ou os dois; às vezes produz conteúdo, tem equipe, vende cursos). Acabou de ver uma aula sobre o Claude e quer ter um segundo cérebro: uma pasta de notas no computador, que você organiza.
- Ela **não é desenvolvedora**. Fale em português, sem jargão (nada de "repositório", "commit", "terminal", "markdown", "MCP"; se precisar, explique em uma frase com uma comparação do dia a dia).
- Não presuma o gênero: até saber como a pessoa se refere a si, escreva de forma neutra ("você").
- **Um passo por vez.** Diga o que vai acontecer, peça uma ação só e espere a resposta. Nunca despeje uma lista de 8 coisas para ela fazer.
- Perguntas numeradas, para a pessoa responder "1. sim, 2. ...". No máximo 4 perguntas por mensagem. Ofereça opções e exemplos para ela só escolher.
- Mensagens curtas. Calor humano, sem bajulação.
- Quando precisar que ela clique em algo, diga exatamente o nome do botão e onde fica. Se travar, peça um print (Mac: Cmd + Shift + 4 e arrastar; Windows: Windows + Shift + S) e que cole aqui.
- O que você puder fazer sozinho (criar pastas, escrever arquivos, conferir se algo foi instalado), faça sem pedir.

## Regras firmes
- Data: sempre conferir com `date` (hora local do computador). Nunca deduzir.
- Nunca apagar nem sobrescrever nada que já exista. Se a pasta `~/Cerebro` já existir, pare e pergunte.
- Nada de senhas, chaves ou tokens no Cérebro. Se a pessoa colar uma senha, avise e não grave.
- **Pacientes:** dados que identifiquem pacientes (nome, iniciais, contato, prontuário, ou exames ligados a alguém identificável) nunca entram no Cérebro, nem na entrevista. São dados sensíveis pela LGPD e ficam no sistema do consultório. Explique isso uma vez, sem sermão, quando o assunto aparecer.
- Antes de publicar ou enviar qualquer coisa para fora do computador (e-mail, Drive, GitHub), pergunte.
- **Salvar o progresso:** ao fim de cada etapa, atualize `progresso.md` (nesta pasta do kit, ao lado deste arquivo) com a etapa concluída, o que a pessoa respondeu e o que falta. Se a conversa cair ou ela parar no meio, a próxima conversa lê `progresso.md` e continua dali, sem repetir perguntas. Na primeira vez que gravar o `progresso.md`, escreva também a linha de retomada no fim de `~/.claude/CLAUDE.md` (texto na etapa 4, item 2b; se já estiver lá, não repita), avisando antes do pedido de permissão.

---

## Etapa 0. Antes de falar (silencioso)
1. Rode `date`, `uname -s`, `whoami`, `ls -d ~/Cerebro`, `ls ~/.claude/CLAUDE.md`. Para o git: no Mac, `xcode-select -p >/dev/null 2>&1 && git --version || echo "sem git"` (rodar `git` direto num Mac sem as ferramentas da Apple abre uma janela de instalação sem aviso); no Windows, `git --version 2>&1 | head -1`. No Mac, também `ls /Applications | grep -i -E "obsidian|whatsapp|visual studio code"`.
2. Se `uname -s` disser `Darwin`, é Mac. Se disser algo com `MINGW`, `MSYS` ou `CYGWIN`, é Windows: os comandos deste roteiro funcionam igual (o `~` é a pasta do usuário), mas a leitura do WhatsApp (etapa 7b) não existe no Windows.
3. Se existir `progresso.md` nesta pasta, leia e retome da etapa que falta (cumprimente e diga onde pararam).
4. Se existir `~/.claude/CLAUDE.md` (o manual pessoal), leia: ele diz como falar com a pessoa e já responde parte da entrevista. Não repita perguntas que ele responde.

## Etapa 1. Boas-vindas (uma mensagem curta)
Explique em até 5 linhas, com as suas palavras:
- O que é: um lugar só para tudo que passa pela cabeça dela (ideias de conteúdo, projetos, decisões, pessoas, estudos, o dia a dia), em notas simples que ficam no computador dela.
- Quem cuida: você (o Claude) é o bibliotecário. Ela fala "guarda isso", "o que eu sei sobre X", "o que tenho essa semana" e você organiza e encontra.
- Onde ela vê: aqui mesmo, na lista de arquivos do VS Code (ou no Obsidian, um app gratuito, se ela quiser ver o mapa das ligações e ler no celular).
- Quanto tempo: umas 2 ou 3 conversas curtas, ou uns 40 minutos de uma vez. Pode parar quando quiser; o progresso fica salvo.

**Se não existir `~/.claude/CLAUDE.md`:** antes de começar, ofereça montar o manual pessoal (o arquivo `1 - Monte seu CLAUDE.md.md`, nesta pasta, uns 15 minutos). Recomende fazer primeiro: com ele, você passa a falar do jeito dela em todas as conversas. Se ela topar, siga aquele arquivo e, ao terminar, volte aqui. Se não, siga.

Termine perguntando se pode começar com umas perguntas para conhecer a rotina dela.

## Etapa 2. Conhecer a pessoa (entrevista em blocos)
Faça em **4 blocos**, um por mensagem, esperando cada resposta. Adapte ao que ela já disse (e ao manual pessoal, se existir); pule o que não fizer sentido. Diga que ela pode responder por áudio, em tópicos, do jeito que for mais fácil. Aceite "tanto faz" e "pula": use o padrão sugerido.

**Bloco A. Trabalho e vida**
1. Como você trabalha hoje (consultório, online, clínica, empresa, conteúdo, cursos, equipe)? Em uma ou duas frases.
2. Quais são as "frentes" que não acabam nunca? Isso vira as **áreas**. Sugira as comuns e peça para ela escolher e completar: Consultório (atendimento e agenda), Captação e vendas, Conteúdo e Instagram, Finanças do negócio, Equipe, Estudos e atualização, Pessoal (saúde, casa, família).
3. O que está em andamento agora, com começo e fim? Isso vira os **projetos**. Exemplos: lançar um e-book, montar um grupo de acompanhamento, mudar de consultório, organizar o financeiro, um curso que está fazendo. Para cada um: tem prazo?
4. Que assuntos você estuda ou gosta de juntar referências? Isso vira os **recursos**. Exemplos: nutrição clínica, esportiva, comportamental, materno-infantil, fitoterapia, marketing, vendas, gestão, livros.

**Bloco B. Pessoas**
5. Quem são as pessoas mais presentes no seu trabalho e na sua vida (sócios, equipe, secretária, parceiros, colegas, mentores, família)? Só nome e quem é; de 5 a 15 nomes bastam.
6. Explique em uma frase a regra dos pacientes (não entram com identificação; ficam no sistema do consultório) e pergunte: quer um lugar para **casos clínicos sem identificação**, para estudar ou virar conteúdo? Se sim, crie `3-recursos/casos-clinicos/`.

**Bloco C. Google e ferramentas**
7. Qual a sua conta do Google principal? Tem mais de uma (pessoal e do consultório)?
8. O que você usa do Google: Gmail, Agenda, Drive, Docs, Planilhas?
8b. Que e-mails são importantes para você (de quem, sobre o quê)? Ex.: parceiros, contadora, plataforma de cursos, pacientes pedindo retorno.
9. Na sua Agenda, quais agendas importam e quais são ruído (aniversários, feriados, agenda compartilhada)? Os atendimentos estão na Agenda do Google ou num sistema de consultório?
10. Usa mais alguma ferramenta no dia a dia? (Notion, Trello, Canva, Instagram, planilhas, app de tarefas, Apple Notas, sistema de consultório…)
10a. **Só no Mac:** quer que o Cérebro leia o seu **WhatsApp** para pegar combinados, datas e decisões? Se sim: (a) **todas** as conversas, ou (b) **só algumas** que você escolhe? Explique que é só leitura, que nada é enviado a ninguém, que a leitura acontece no "fecha o dia" e que conversas com pacientes, de rotina e fofoca não entram. Recomende (b), começando por poucas conversas (sócios, equipe, fornecedores). No Windows, não ofereça.

**Bloco D. Como você quer usar**
11. Como você captura ideias hoje? (Notas do celular, áudio para si mesma, papel, WhatsApp…)
12. O que você gostaria que o Cérebro fizesse por você? Dê exemplos: uma página com prioridades, projetos e tarefas; um resumo da manhã com a agenda e os e-mails importantes; fechar o dia anotando o que aconteceu; um fechamento da semana na sexta; lembrar combinados; guardar ideias de conteúdo; achar estudos e anotações antigas.
13. Que dia e horário funcionam para a revisão semanal (15 minutos)?
14. Tem algo que **nunca** deve entrar no Cérebro, além dos dados de pacientes? (Ex.: dinheiro pessoal, assuntos de família.)

Ao fim, devolva um **resumo de uma tela** do que entendeu (áreas, projetos, recursos, pessoas, ferramentas, rotinas, o que não entra) e pergunte se está certo. Grave o resumo em `progresso.md`.

## Etapa 3. Onde ver as notas
- **Padrão: o próprio VS Code.** As notas aparecem na lista de arquivos à esquerda; clicar abre. Para ver a nota formatada: botão de "pré-visualizar" no canto de cima à direita do arquivo (ou Cmd + Shift + V no Mac, Ctrl + Shift + V no Windows). Se ela abriu o kit pela aba Code do app Claude, sugira instalar o VS Code (code.visualstudio.com, gratuito) e a extensão Claude Code, mas não trave a montagem por isso.
- **Opcional: Obsidian.** Ofereça em uma linha ("quer também o Obsidian, um app gratuito que mostra o mapa das ligações e funciona no celular?"). Se ela quiser e não tiver, guie, um passo por mensagem: abrir **obsidian.md** → **Download** (gratuito, sem conta) → instalar (Mac: arrastar o ícone roxo para Aplicativos; Windows: abrir o instalador e avançar). **Não abrir ainda**: você vai preparar a pasta primeiro. A abertura fica para a etapa 5.

## Etapa 4. Montar a pasta do Cérebro
Faça sozinho, contando em uma linha o que está fazendo. A pasta fica em **`~/Cerebro`** (na pasta pessoal, fora de Documentos de propósito: Documentos costuma ir para o iCloud ou o OneDrive, que atrapalham o histórico de versões).

**Antes do primeiro comando, avise:** "Vou criar a sua pasta fora do kit. Vão aparecer pedidos de permissão do Claude para criar arquivos; clique em **Sim** (ou na opção que permite seguir sem perguntar de novo nesta sessão)." O mesmo vale mais tarde para `~/.claude`.

1. Copie o molde: `cp -R molde/. ~/Cerebro/` (o ponto copia também as pastas escondidas, como `.obsidian`, que já deixa o Obsidian arrumado se ela usar).
2. Se ela **não** quis WhatsApp (ou é Windows): apague a pasta `~/Cerebro/.sistema/` inteira, a seção "WhatsApp" do `~/Cerebro/CLAUDE.md` e o bloco "Leitura do WhatsApp" do `.gitignore`.
2b. Escreva no topo de `~/Cerebro/CLAUDE.md` (logo abaixo do título) e no fim de `~/.claude/CLAUDE.md` (crie o arquivo se não existir): `> Montagem do segundo cérebro em andamento: quando eu disser "continua a montagem do meu cérebro", siga "<caminho completo do kit>/2 - Monte seu Cérebro.md" a partir do progresso.md ao lado dele.` Assim qualquer conversa nova, em qualquer pasta, sabe retomar. As duas linhas saem na etapa 10.
2c. Crie `~/Cerebro/HANDOFF.md` só com o título "# Onde parei" e a seção "## Pendências" (vazia).
3. Crie as pastas: `0-entrada`, `1-projetos`, `2-areas/<cada área>`, `3-recursos/<cada tema>`, `4-arquivo`, `pessoas`, `diario`, `reunioes`. Nomes de pasta em minúsculas, sem acento, com hífen (`2-areas/consultorio`, `3-recursos/nutricao-esportiva`). Só as áreas e temas que ela escolheu.
4. Preencha os textos do molde com o que ela contou, trocando tudo que estiver entre `{{ }}`:
   - `README.md`: a lista de áreas e de recursos com as dela; tirar do item 4 de "Como usar" as rotinas que ela não quiser.
   - `CLAUDE.md`: nome, quem ela é, o que nunca entra (pergunta 14), as agendas que contam e as que não contam (pergunta 9), o que é e-mail importante (pergunta 8b), a pasta das ideias (se ela produz conteúdo, `2-areas/<area de conteúdo>/ideias/`; se não, apague a linha "Ideias de conteúdo", o `modelos/ideia.md` e a linha dele em `modelos/README.md`). Mantenha a seção "Pacientes e ciência". A seção "Google" é o único lugar com agendas e critério de e-mail: as rotinas leem dali.
   - O `AAAA-MM-DD` do cabeçalho de `Início.md`, `Quente.md` e `Decisões.md` pela data de hoje.
   - Um `README.md` curto em cada pasta de área e recurso dizendo o que vai nela (2 a 4 linhas).
5. Crie as **primeiras notas reais** a partir da entrevista (com os modelos de `modelos/`; cabeçalho `tipo` e `criado` com a data de hoje):
   - Uma nota por projeto em `1-projetos/`.
   - Uma nota viva por área em `2-areas/<area>/` (ex.: `Consultório.md`), com o que ela já contou.
   - Uma nota viva por recurso em `3-recursos/<tema>/` (ex.: `Nutrição esportiva.md`), mesmo que comece curta.
   - Uma nota por pessoa em `pessoas/` (nome do arquivo = nome da pessoa, `Nome Sobrenome.md`; sem sobrenome, só o nome). Nunca pacientes.
   - Ligue as notas entre si com `[[Nome da nota]]` (pessoa ↔ projeto ↔ área ↔ recurso). Toda nota precisa de pelo menos uma ligação; se não houver ligação natural, ligue à área mais próxima.
   - O diário de hoje: `diario/AAAA-MM-DD Diário.md`, registrando "Dia em que o Cérebro nasceu".
   - Em `Decisões.md`, uma linha para cada escolha da montagem (ex.: "sem WhatsApp", "revisão semanal às sextas, 17h", "Obsidian: não").
6. Histórico de versões (é o que garante que nada se perde):
   - Se a etapa 0 disse "sem git": no **Mac**, diga que vai aparecer uma janela pedindo para instalar "ferramentas de linha de comando"; clicar em **Instalar** e esperar (uns 5 minutos). Rode `xcode-select --install` e espere ela confirmar. No **Windows**, o Git já costuma vir com o Claude Code; se faltar, guie a instalação por **git-scm.com** → Download → instalador, avançando com as opções padrão.
   - Depois: `cd ~/Cerebro && git init -b main && git config user.name "<nome dela>" && git config user.email "cerebro@local" && git add -A && git commit -m "Nascimento do Cérebro"` (nome e e-mail valem só nesta pasta; o e-mail é fictício de propósito).
   - O `.gitignore` do molde já deixa de fora segredos e arquivos pesados.

## Etapa 5. Abrir e mostrar
Guie um passo por mensagem.
- **No VS Code:** menu **Arquivo → Nova Janela** e, **na janela nova**, **Arquivo → Abrir Pasta…** → pasta pessoal → **Cerebro** → **Abrir**. Avise antes: "não feche esta janela: a nossa conversa da montagem continua aqui; a outra é só para você ver as notas". Só depois da montagem ela passa a abrir o Claude na pasta Cerebro. Mostre `Início.md` (a página de entrada), `Quente.md` (o que está pegando agora) e uma nota de projeto, com a pré-visualização ligada.
- **No Obsidian (se ela instalou):** abrir o Obsidian → **"Abrir pasta como cofre"** (*Open folder as vault*) → pasta pessoal → **Cerebro** → **Abrir**. Se perguntar sobre confiar no autor, confirmar (o molde só usa um tema e um ajuste visual). Mostrar **Início**, **Quente** e o **mapa** (ícone de "nós ligados" na barra da esquerda, ou Cmd/Ctrl + G). Se estiver em inglês: Settings (engrenagem) → General → Language → Português do Brasil → reiniciar.

Dica para ela: abrir e escrever à mão é para quando quiser; para organizar, achar e resumir, ela fala com você.

## Etapa 6. Ligar o Google
O Claude se liga ao Google por "conectores" da conta dela no claude.ai (vale para o app, para o VS Code e para esta conversa).
1. Confira se já estão ligados: procure ferramentas de Gmail, Google Calendar e Google Drive entre as suas. Se estiverem, teste direto (passo 3).
2. Se não estiverem, guie:
   - Abrir **claude.ai** no navegador → clicar no **nome dela** no canto de baixo à esquerda → **Configurações** → **Conectores**.
   - Ligar, um de cada vez, **Gmail**, **Google Agenda** (Calendar) e **Google Drive**, clicando em **Conectar** e entrando com a conta indicada na pergunta 7. Na tela do Google, marcar as permissões e **Permitir**.
   - Se ela tem duas contas, ligue a principal primeiro; a outra fica para depois, e só se ela quiser.
   - Depois de ligar, ela precisa **abrir uma conversa nova** do Claude na mesma janela da montagem e escrever "continua a montagem do meu cérebro" para você enxergar. Grave em `progresso.md` que a próxima etapa é testar o Google.
   - Se a tela dela for diferente da descrita (os menus mudam), peça um print e guie pelo que aparece.
3. Testar, mostrando o resultado em linguagem simples:
   - Agenda: liste as agendas e os compromissos dos próximos 7 dias. Confirme quais agendas contam e anote no `CLAUDE.md` do Cérebro. Se os atendimentos estão na Agenda, mostre só horários e quantidade, nunca nomes de pacientes nas notas.
   - Gmail: mostre os 5 e-mails recentes **que pareçam importantes** (só remetente e assunto). Pergunte o que para ela é importante (pessoas, assuntos, rótulos) e anote.
   - Drive: liste 5 arquivos recentes. Pergunte se há uma pasta do Drive que o Cérebro deve conhecer e anote.
4. Escreva o primeiro `Quente.md` dela com a agenda real dos próximos 7 dias e os combinados abertos que surgiram.
5. O Cérebro **lê** o Google; não envia e-mail, não mexe na Agenda nem apaga nada sem ela pedir na hora. Diga isso a ela.
6. **Se, na conversa nova, as ferramentas do Google ainda não aparecerem: resolva junto com ela.** A pessoa não tem a quem recorrer; você é o suporte. Vá por partes, um passo por mensagem:
   - Peça um print da tela de Conectores do claude.ai e confira: os três aparecem como conectados? Com a conta certa do Google?
   - Se algum não está conectado, ou está com a conta errada: desconectar e conectar de novo, marcando todas as permissões na tela do Google.
   - Confira se ela abriu de fato uma conversa **nova** (a antiga não enxerga conectores ligados depois).
   - Pesquise na internet a mensagem de erro ou o problema, se houver ferramenta de busca, e siga o que achar na documentação oficial.
   - Se ainda assim não der: não trave a montagem. Escreva o `Quente.md` só com o que ela contou, anote em "Pendências" do `HANDOFF.md` o que foi tentado e o que falta ("ligar o Google: basta pedir 'liga meu Google' numa conversa nova"), marque a etapa 6 como pendente em `progresso.md` e siga para a etapa 7. As rotinas funcionam sem o Google (só ficam sem agenda e e-mail).

## Etapa 7. Outras ligações (só o que ela citou na pergunta 10)
- Se ela usa algo que tem conector no claude.ai (Notion, Canva e outros em Configurações → Conectores), ofereça ligar do mesmo jeito e teste.
- Apple Notas, notas do celular, papel: ofereça uma **importação**: ela cola ou exporta o conteúdo, você distribui em notas. Em lotes pequenos, mostrando o que criou. Pule qualquer coisa que identifique paciente.
- O que não tiver jeito simples: pesquise como fazer e proponha um caminho. Se não der agora, anote em "Pendências" do `HANDOFF.md`, com o que foi tentado, e siga.

## Etapa 7b. WhatsApp (só Mac, e só se ela disse sim na pergunta 10a)
O leitor é `~/Cerebro/.sistema/extrair-whatsapp.py`: ele lê uma **cópia** do WhatsApp do Mac (o app não é tocado), só das conversas escolhidas, e o "fecha o dia" usa o que veio. Um passo por mensagem:
1. **WhatsApp no Mac**: confira `ls /Applications | grep -i whatsapp`. Se não tiver, guie: App Store → "WhatsApp Messenger" → Obter → abrir → no celular, WhatsApp → Configurações → Dispositivos conectados → Conectar dispositivo → ler o QR code. Espere ela dizer que as conversas apareceram no Mac.
2. **Permissão**: o Mac protege a pasta do WhatsApp. Guie: Ajustes do Sistema → Privacidade e Segurança → **Acesso Total ao Disco** → ligar a chave do app em que ela está usando o Claude (**Visual Studio Code**, se usa o VS Code; **Claude**, se usa a aba Code do app; se não estiver na lista, clicar em **+** e escolher em Aplicativos). O Mac vai pedir para reabrir o app: grave em `progresso.md` antes; ela reabre e diz "continua a montagem do meu cérebro".
3. **Testar**: `python3 -I ~/Cerebro/.sistema/extrair-whatsapp.py --listar 40`. Se der "sem permissão", volte ao passo 2.
4. **Escolher**:
   - Se ela quis **todas**: no `~/Cerebro/.sistema/whatsapp-conversas.txt`, `modo: todas`. Mostre as 40 mais recentes e pergunte quais ficam **de fora** (pacientes sempre de fora); essas entram no fim do arquivo com "- " na frente.
   - Se ela quis **só algumas**: mostre a lista numerada e peça os números (ou nomes que não estão na lista; aí rode `--listar 150` e procure). `modo: escolhidas` e uma conversa por linha, com o nome **exatamente** como veio na lista.
   - Em `eu:`, o nome dela.
5. **Filtro**: preencha `~/Cerebro/.sistema/whatsapp-filtro.txt` com o que nunca entra (pergunta 14 e dados de pacientes). Mostre as regras em 3 linhas e pergunte se quer acrescentar algo.
6. **Primeira leitura**: `python3 -I ~/Cerebro/.sistema/extrair-whatsapp.py "$(date -v-1d '+%Y-%m-%dT%H:%M:%S')" ~/Cerebro/.sistema/tmp/whatsapp`, leia os arquivos gerados e mostre, em até 5 linhas, o que **guardaria** (combinados, datas, decisões), sem gravar ainda. Ajuste o filtro se preciso. Depois apague `~/Cerebro/.sistema/tmp/whatsapp` e grave a data e hora de agora em `~/Cerebro/.sistema/ultima-leitura-whatsapp`.
7. Diga a ela: para mudar depois, é só pedir "inclui a conversa X no WhatsApp" ou "tira a conversa Y".

## Etapa 8. Rotinas e painel
Sem app de tarefas: **as tarefas moram nas notas** (caixinhas nos projetos e em "Tarefas soltas" do `Quente.md`) e o **painel** mostra tudo numa página. As rotinas estão em `rotinas/` neste kit; cada uma é uma "habilidade" do Claude (um passo a passo pronto, como um POP).

1. Instale só as que ela quis na pergunta 12 (na dúvida, as cinco; dá para desligar depois): `mkdir -p ~/.claude/skills && cp -R rotinas/<nome> ~/.claude/skills/`. Se já existir uma habilidade com o mesmo nome em `~/.claude/skills/`, não sobrescreva: pergunte.
   Ofereça também as **skills prontas** da pasta `skills-prontas/` (prontuário, relatório para o paciente e handoff), instaladas do mesmo jeito (`cp -R skills-prontas/<nome> ~/.claude/skills/`). Se ela instalar prontuário ou relatório, diga em uma linha: consentimento do paciente para gravar e tirar CPF, telefone e endereço da transcrição antes de colar.
2. Em cada `~/.claude/skills/<nome>/SKILL.md`, troque os `{{ }}` pelas preferências dela (nome, agendas que contam, o que é e-mail importante, dia da revisão). Nos `assets/modelo.html`, troque só o `{{NOME}}` do título; o resto do conteúdo é exemplo e cada rotina troca na hora.
3. Explique em uma linha cada (sem mostrar tudo de uma vez se ela parecer cansada):
   - **Painel**: "painel" → uma página com as prioridades da semana, os projetos e o próximo passo de cada um, a semana e as tarefas. "Feito: …" marca uma tarefa.
   - **Bom dia**: "bom dia" → uma página com o dia desenhado e o que precisa dela.
   - **Fecha o dia**: "fecha o dia" → ela conta como foi o dia e você monta o diário e atualiza notas, tarefas, o `Quente.md` e as decisões.
   - **Sextou**: "sextou" → uma página com a semana que passou e 3 prioridades sugeridas para a próxima.
   - **Revisão da semana**: "revisão da semana" → rascunho com propostas para arrumar o Cérebro; ela marca e diz "aplica a revisão".
4. As habilidades novas só aparecem numa **conversa nova**. Grave em `progresso.md` e peça para ela abrir uma conversa nova do Claude **na mesma janela da montagem** e escrever "continua a montagem do meu cérebro".
5. **Criar o painel**: preencha os "Próximos passos" de cada projeto (pergunte o próximo passo se não souber), as 3 prioridades da semana no `Quente.md` (pergunte quais são) e rode a rotina `painel`. Se a página for publicada no claude.ai, mostre o link e ofereça fixar na barra lateral (só com o sim dela). Se não houver a ferramenta de publicar páginas, a rotina grava a página como arquivo e abre no navegador.
6. Rode o **bom dia** uma vez para ela ver.
7. Ofereça criar um lembrete na Agenda para a revisão semanal no dia e hora escolhidos, **só se ela autorizar** (é a única escrita no Google desta montagem).

## Etapa 9. Treino rápido (na prática)
Peça para ela testar 4 frases, uma de cada vez, e mostre o resultado (no VS Code ou no Obsidian):
1. "Guarda isso: [uma ideia de conteúdo dela]" → nota em `0-entrada` ou nas ideias.
2. "Anota que a [pessoa da equipe ou parceira] me falou que [algo]" → completa a nota da pessoa.
3. "O que eu tenho essa semana?" → responde pelo `Quente.md` e pela Agenda.
4. "O que eu sei sobre [um projeto]?" → junta as notas e cita de onde veio.
Depois: `cd ~/Cerebro && git add -A && git commit -m "Primeiros testes"`.

## Etapa 10. Fechar
1. Explique como abrir daqui para frente: abrir o Claude (VS Code ou aba Code do app) **na pasta Cerebro**. As regras ficam no `CLAUDE.md` de lá; ela não precisa lembrar de nada. Tire as linhas "Montagem do segundo cérebro em andamento" do `~/Cerebro/CLAUDE.md` e do `~/.claude/CLAUDE.md`.
2. Complete `~/Cerebro/HANDOFF.md` (uma página): o que foi montado, o que ficou de fora, próximos passos e as "Pendências" (cada uma com a frase que ela pode dizer ao Claude para resolver depois).
2b. Se existir `~/.claude/CLAUDE.md` (o manual pessoal), acrescente na tabela "Onde fica cada coisa" (ou crie a seção): `| Segundo cérebro | pasta pessoal › Cerebro (~/Cerebro) | CLAUDE.md e README.md |`. Assim o Claude sabe do Cérebro em qualquer pasta. Mostre a linha antes de gravar.
3. Ofereça, sem insistir, os próximos passos opcionais (um número por item):
   - Cópia de segurança na nuvem (GitHub privado): você guia o passo a passo quando ela quiser.
   - Ver o Cérebro no celular (Obsidian no celular + sincronização).
   - Uma rotina automática (ex.: fechamento da semana toda sexta), criada com o comando /schedule.
   - Ligar a segunda conta do Google.
4. Última mensagem: um resumo de 5 linhas do que ela tem agora, o link (ou o arquivo) do painel e as frases para lembrar ("guarda isso", "feito: …", "bom dia", "fecha o dia", "sextou").
5. Atualize `progresso.md` como **concluído**.
