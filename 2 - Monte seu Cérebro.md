# Montagem do segundo cérebro

> **Para o Claude.** A pessoa pediu para ser conduzida na montagem do segundo cérebro. Este arquivo é o seu roteiro e mora na pasta do "Kit IA do Front": os caminhos relativos daqui (`molde/`, `rotinas/`, `skills-prontas/`, `progresso.md`) são dessa pasta, mesmo que a conversa esteja aberta em outra (em geral, a Documentos). Entre nela no começo de cada comando ou use o caminho completo. Leia até o fim antes de dizer qualquer coisa. Depois leia `molde/CLAUDE.md` e `molde/README.md`: são o destino.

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
- Nunca apagar nem sobrescrever nada que já exista. Se a pasta do Cérebro já existir (em `~/Cerebro` ou dentro da nuvem dela), pare e pergunte.
- **`~/Cerebro` é só o jeito de escrever "a pasta do Cérebro" neste roteiro.** O lugar de verdade é decidido na etapa 4 (em geral, dentro da nuvem dela). Daí em diante, em todo comando, use o caminho real entre aspas (ele costuma ter espaços).
- Nada de senhas, chaves ou tokens no Cérebro. Se a pessoa colar uma senha, avise e não grave.
- **Pacientes:** dados que identifiquem pacientes (nome, iniciais, contato, prontuário, ou exames ligados a alguém identificável) nunca entram no Cérebro, nem na entrevista. São dados sensíveis pela LGPD e ficam no sistema do consultório. Explique isso uma vez, sem sermão, quando o assunto aparecer.
- Antes de publicar ou enviar qualquer coisa para fora do computador (e-mail, Drive, GitHub), pergunte.
- **Você é o suporte.** Se algo falhar, resolva com ela: tente outro caminho, pesquise, peça um print. Nunca mande procurar o time do Front nem outra pessoa. Se não der agora, anote em "Pendências" do `HANDOFF.md` o que foi tentado e a frase que ela pode dizer depois para retomar, e siga.
- **Salvar o progresso:** ao fim de cada etapa (e de cada bloco da entrevista da etapa 2), atualize `progresso.md` (nesta pasta do kit, ao lado deste arquivo) com a etapa concluída, o que a pessoa respondeu e o que falta. Nele não entram senhas nem dados de pacientes, mesmo que ela tenha escrito. Se a conversa cair ou ela parar no meio, a próxima conversa lê `progresso.md` e continua dali, sem repetir perguntas. Na primeira vez que gravar o `progresso.md`, escreva também a linha de retomada no fim de `~/.claude/CLAUDE.md` (texto na etapa 4, item 2b; se já estiver lá, não repita), avisando antes do pedido de permissão.

---

## Etapa 0. Antes de falar (silencioso)
1. Rode `date`, `uname -s`, `whoami`, `ls -d ~/Cerebro`, `ls ~/.claude/CLAUDE.md`. Para o git: no Mac, `xcode-select -p >/dev/null 2>&1 && git --version || echo "sem git"` (rodar `git` direto num Mac sem as ferramentas da Apple abre uma janela de instalação sem aviso); no Windows, `git --version 2>&1 | head -1`. No Mac, também `ls /Applications | grep -i -E "obsidian|whatsapp|visual studio code"`.
2. Se `uname -s` disser `Darwin`, é Mac. Se disser algo com `MINGW`, `MSYS` ou `CYGWIN`, é Windows com Git: os comandos deste roteiro funcionam igual (o `~` é a pasta do usuário). Se `uname` nem existir, é Windows sem Git e você está no PowerShell: os comandos deste roteiro estão escritos para o Bash, então adapte cada um ao PowerShell (ao copiar o molde, crie antes a pasta de destino e confira depois se as pastas que começam com ponto, como `.obsidian`, vieram) e conte como "sem git" na etapa 4. No Windows, a leitura do WhatsApp (etapa 7b) não existe.
3. Se existir `progresso.md` nesta pasta, leia e retome da etapa que falta (cumprimente e diga onde pararam).
4. Se existir `~/.claude/CLAUDE.md` (o manual pessoal), leia: ele diz como falar com a pessoa e já responde parte da entrevista. Não repita perguntas que ele responde.

## Etapa 1. Boas-vindas (uma mensagem curta)
Explique em até 5 linhas, com as suas palavras:
- O que é: um lugar só para tudo que passa pela cabeça dela (ideias de conteúdo, projetos, decisões, pessoas, estudos, o dia a dia), em notas simples que ficam no computador dela, dentro da nuvem que ela já usa (iCloud, OneDrive ou Google Drive), para ter cópia de segurança.
- Quem cuida: você (o Claude) é o bibliotecário. Ela fala "guarda isso", "o que eu sei sobre X", "o que tenho essa semana" e você organiza e encontra.
- Onde ela vê: aqui mesmo, na lista de arquivos do VS Code (ou no Obsidian, um app gratuito, se ela quiser ver o mapa das ligações e ler no celular).
- Quanto tempo: umas 2 ou 3 conversas curtas, ou uns 40 minutos de uma vez. Pode parar quando quiser; o progresso fica salvo.

**Se não existir `~/.claude/CLAUDE.md`:** antes de começar, ofereça montar o manual pessoal (o arquivo `1 - Monte seu CLAUDE.md.md`, nesta pasta, uns 15 minutos). Recomende fazer primeiro: com ele, você passa a falar do jeito dela em todas as conversas. Se ela topar, siga aquele arquivo e, ao terminar, volte aqui. Se não, siga.

Termine perguntando se pode começar com umas perguntas para conhecer a rotina dela.

## Etapa 2. Conhecer a pessoa (entrevista em blocos)
Faça em **4 blocos**, um por mensagem, esperando cada resposta. Adapte ao que ela já disse (e ao manual pessoal, se existir); pule o que não fizer sentido. Diga que ela pode responder por áudio, em tópicos, do jeito que for mais fácil. Aceite "tanto faz" e "pula": use o padrão sugerido.

**Bloco A. Trabalho e vida**
1. Como você trabalha hoje (consultório, online, clínica, empresa, conteúdo, cursos, equipe)? Em uma ou duas frases.
2. Quais são as "frentes" que não acabam nunca? Isso vira as **áreas**. Sugira as comuns e peça para ela escolher e completar: Atendimento (consultório ou online, agenda), Captação e vendas, Conteúdo e Instagram, Finanças do negócio, Equipe, Estudos e atualização, Pessoal (saúde, casa, família).
3. O que está em andamento agora, com começo e fim? Isso vira os **projetos**. Exemplos: lançar um e-book, montar um grupo de acompanhamento, mudar de consultório, organizar o financeiro, um curso que está fazendo. Para cada um: tem prazo?
4. Que assuntos você estuda ou gosta de juntar referências? Isso vira os **recursos**. Exemplos: nutrição clínica, esportiva, comportamental, materno-infantil, fitoterapia, marketing, vendas, gestão, livros.

**Bloco B. Pessoas**
5. Quem são as pessoas mais presentes no seu trabalho e na sua vida (sócios, equipe, secretária, parceiros, colegas, mentores, família)? Só nome e quem é; de 5 a 15 nomes bastam.
6. Explique em uma frase a regra dos pacientes (não entram com identificação; ficam no sistema do consultório) e pergunte: quer um lugar para **casos clínicos sem identificação**, para estudar ou virar conteúdo? Se sim, crie `3-recursos/casos-clinicos/`.

**Bloco C. Google e ferramentas** (são mais de 4 perguntas: divida em duas mensagens, ou pule o que ela já respondeu)
7. Qual a sua conta do Google principal? Tem mais de uma (pessoal e do consultório)?
8. O que você usa do Google: Gmail, Agenda, Drive, Docs, Planilhas?
8b. Que e-mails são importantes para você (de quem, sobre o quê)? Ex.: parceiros, contadora, plataforma de cursos, pacientes pedindo retorno.
9. Na sua Agenda, quais agendas importam e quais são ruído (aniversários, feriados, agenda compartilhada)? Os atendimentos estão na Agenda do Google ou num sistema de consultório?
10. Usa mais alguma ferramenta no dia a dia? (Notion, Trello, Canva, Instagram, planilhas, app de tarefas, Apple Notas, sistema de consultório…)
10a. **Só no Mac (é um bônus; no Windows não existe, porque lá o WhatsApp guarda as conversas trancadas):** quer que o Cérebro leia **algumas conversas** do seu WhatsApp, as que você escolher, para pegar combinados, datas e decisões? Explique que é só leitura, que nada é enviado a ninguém, que a leitura acontece no "fecha o dia" e que só entram as conversas escolhidas (sócios, equipe, fornecedores), começando por poucas. **Conversa com paciente nunca entra na lista**: o que você lê passa pelos servidores do Claude, e conversa de paciente é dado sensível. No Windows, não ofereça.

**Bloco D. Como você quer usar**
11. Como você captura ideias hoje? (Notas do celular, áudio para si mesma, papel, WhatsApp…)
12. O que você gostaria que o Cérebro fizesse por você? Dê exemplos: uma página com prioridades, projetos e tarefas; um resumo da manhã com a agenda e os e-mails importantes; fechar o dia anotando o que aconteceu; uma revisão semanal de 15 minutos para arrumar o Cérebro; um fechamento da semana na sexta; lembrar combinados; guardar ideias de conteúdo; achar estudos e anotações antigas.
13. Se quiser a revisão semanal: que dia e horário funcionam (15 minutos)?
14. Tem algo que **nunca** deve entrar no Cérebro, além dos dados de pacientes? (Ex.: dinheiro pessoal, assuntos de família.)

Ao fim, devolva um **resumo de uma tela** do que entendeu (áreas, projetos, recursos, pessoas, ferramentas, rotinas, o que não entra) e pergunte se está certo. Grave o resumo em `progresso.md`.

## Etapa 3. Onde ver as notas
- **Padrão: o próprio VS Code.** As notas aparecem na lista de arquivos à esquerda; clicar abre. Para ver a nota formatada: botão de "pré-visualizar" no canto de cima à direita do arquivo (ou Cmd + Shift + V no Mac, Ctrl + Shift + V no Windows). No VS Code as ligações `[[ ]]` aparecem como texto e a `Início.md` mostra as tabelas como código: clicar nas ligações, ver o mapa e a página Início arrumada é coisa do Obsidian. Se ela abriu o kit pela aba Code do app Claude, sugira instalar o VS Code (code.visualstudio.com, gratuito) e a extensão Claude Code, mas não trave a montagem por isso.
- **Opcional: Obsidian.** Ofereça em uma linha ("quer também o Obsidian, um app gratuito que mostra o mapa das ligações e funciona no celular?"). Se ela quiser e não tiver, guie, um passo por mensagem: abrir **obsidian.md** → **Download** (gratuito, sem conta) → instalar (Mac: arrastar o ícone roxo para Aplicativos; Windows: abrir o instalador e avançar). **Não abrir ainda**: você vai preparar a pasta primeiro. A abertura fica para a etapa 5.

## Etapa 4. Montar a pasta do Cérebro
Faça sozinho, contando em uma linha o que está fazendo.

**Onde a pasta fica: dentro da nuvem dela**, para as notas terem cópia de segurança fora do computador sem ela fazer nada. Ache a nuvem instalada neste computador:
- Mac, dois comandos separados (sem `*`, que no shell do Mac derruba o comando inteiro quando não acha nada): `ls -d ~/Library/Mobile\ Documents/com~apple~CloudDocs` mostra o iCloud Drive, se existir; `ls ~/Library/CloudStorage` lista o OneDrive e o Google Drive, se existirem (no Google Drive, a pasta de dentro é `Meu Drive` ou `My Drive`).
- Windows: a pasta do OneDrive está na variável `OneDrive` (em geral `~/OneDrive`); o iCloud fica em `~/iCloudDrive`; o Google Drive, numa unidade própria (em geral `G:\Meu Drive`).
- Achou uma só: use-a e conte a ela ("vai ficar no seu iCloud Drive, numa pasta chamada Cerebro"). Achou mais de uma: pergunte qual ela prefere. Não achou nenhuma: use a pasta pessoal (`~/Cerebro`) e anote em "Pendências" do `HANDOFF.md`: "cópia de segurança: o Cérebro está só neste computador; diga 'põe meu cérebro na nuvem'".

A **pasta do Cérebro** é `<pasta da nuvem>/Cerebro`. Grave o caminho real no `progresso.md`. O histórico de versões (item 6) fica fora da nuvem, de propósito: nuvem e histórico na mesma pasta se atrapalham.

**Antes do primeiro comando, avise:** "Vou criar a sua pasta Cerebro dentro do seu [iCloud Drive / OneDrive / Google Drive]. Vão aparecer pedidos de permissão do Claude para criar arquivos, e o computador pode perguntar se o VS Code pode acessar essa pasta; clique em **Sim** ou **Permitir** (ou na opção que permite seguir sem perguntar de novo nesta sessão). Os botões podem estar em inglês: *Yes* ou *Allow*." O mesmo vale mais tarde para `~/.claude`.

1. Crie a pasta do Cérebro e copie o molde para ela: `mkdir -p "<pasta do Cérebro>" && cp -R molde/. "<pasta do Cérebro>/"` (o ponto copia também as pastas escondidas, como `.obsidian`, que já deixa o Obsidian arrumado se ela usar).
2. Se ela **não** quis WhatsApp (ou é Windows): apague a pasta `~/Cerebro/.sistema/` inteira, a seção "WhatsApp" do `~/Cerebro/CLAUDE.md` e o bloco "Leitura do WhatsApp" do `.gitignore`.
2b. Escreva no topo de `~/Cerebro/CLAUDE.md` (logo abaixo do título) e no fim de `~/.claude/CLAUDE.md` (crie o arquivo se não existir): `> Montagem do segundo cérebro em andamento: quando eu disser "continua a montagem do meu cérebro", siga "<caminho completo do kit>/2 - Monte seu Cérebro.md" a partir do progresso.md ao lado dele.` Assim qualquer conversa nova, em qualquer pasta, sabe retomar. As duas linhas saem na etapa 10.
2c. O molde já trouxe o `~/Cerebro/HANDOFF.md`, com o título "# Onde parei" e a seção "## Pendências" (vazia): é ali que entram as pendências desta montagem.
3. Crie as pastas: `0-entrada`, `1-projetos`, `2-areas/<cada área>`, `3-recursos/<cada tema>`, `4-arquivo`, `pessoas`, `diario`, `reunioes`. Nomes de pasta em minúsculas, sem acento, com hífen (`2-areas/consultorio`, `3-recursos/nutricao-esportiva`). Só as áreas e temas que ela escolheu.
4. Preencha os textos do molde com o que ela contou, trocando tudo que estiver entre `{{ }}`:
   - `README.md`: a lista de áreas e de recursos com as dela; tirar do item 4 de "Como usar" as rotinas que ela não quiser.
   - `CLAUDE.md`: nome, quem ela é, o que nunca entra (pergunta 14), as agendas que contam e as que não contam (pergunta 9), o que é e-mail importante (pergunta 8b), a pasta das ideias (se ela produz conteúdo, `2-areas/<area de conteúdo>/ideias/`; se não, apague a linha "Ideias de conteúdo", o `modelos/ideia.md` e a linha dele em `modelos/README.md`). Mantenha a seção "Pacientes e ciência". A seção "Google" é o único lugar com agendas e critério de e-mail: as rotinas leem dali.
   - O `AAAA-MM-DD` do cabeçalho de `Início.md`, `Quente.md` e `Decisões.md` pela data de hoje.
   - Um `README.md` curto em cada pasta de área e recurso dizendo o que vai nela (2 a 4 linhas).
5. Crie as **primeiras notas reais** a partir da entrevista (com os modelos de `modelos/`; cabeçalho `tipo` e `criado` com a data de hoje):
   - Uma nota por projeto em `1-projetos/`. Prazo sempre como data completa (`AAAA-MM-DD`): se ela disse só o mês, use o último dia do mês.
   - Uma nota viva por área em `2-areas/<area>/` (ex.: `Consultório.md`), com o que ela já contou.
   - Uma nota viva por recurso em `3-recursos/<tema>/` (ex.: `Nutrição esportiva.md`), mesmo que comece curta.
   - Uma nota por pessoa em `pessoas/` (nome do arquivo = nome da pessoa, `Nome Sobrenome.md`; sem sobrenome, só o nome). Nunca pacientes.
   - Ligue as notas entre si com `[[Nome da nota]]` (pessoa ↔ projeto ↔ área ↔ recurso). Toda nota precisa de pelo menos uma ligação; se não houver ligação natural, ligue à área mais próxima.
   - O diário de hoje: `diario/AAAA-MM-DD Diário.md`, registrando "Dia em que o Cérebro nasceu".
   - Em `Decisões.md`, uma linha para cada escolha da montagem (ex.: "sem WhatsApp", "revisão semanal às sextas, 17h", "Obsidian: não").
6. Histórico de versões (é o que permite voltar qualquer nota a uma versão anterior; fica neste computador, fora da nuvem. A cópia de segurança das notas é a própria nuvem):
   - Se a etapa 0 disse "sem git": no **Mac**, diga que vai aparecer uma janela pedindo para instalar "ferramentas de linha de comando"; clicar em **Instalar** e esperar (uns 5 minutos). Rode `xcode-select --install` e espere ela confirmar. No **Windows**, o Git não vem com o Claude Code: guie a instalação por **git-scm.com** → Download → instalador, avançando com as opções padrão. Depois ela precisa fechar e abrir o VS Code para o Git aparecer: grave o `progresso.md` antes e peça para ela voltar com "continua a montagem do meu cérebro".
   - Depois: `cd "<pasta do Cérebro>" && git init -b main --separate-git-dir "$HOME/.cerebro-historico" && git config user.name "<nome dela>" && git config user.email "cerebro@local" && git add -A && git commit -m "Nascimento do Cérebro"` (nome e e-mail valem só nesta pasta; o e-mail é fictício de propósito). O `--separate-git-dir` guarda o histórico em `~/.cerebro-historico`, fora da nuvem; na pasta do Cérebro fica só um arquivinho `.git` que aponta para lá. Se `~/.cerebro-historico` já existir, pare e pergunte.
   - O `.gitignore` do molde já deixa de fora segredos e arquivos pesados.
   - O molde traz `.claude/settings.json`, um gatilho que salva uma versão sozinho ao fim de cada resposta do Claude, quando ele está aberto na pasta Cerebro (se nada mudou, não faz nada). Conte a ela em uma linha: "daqui em diante o Cérebro guarda as versões sozinho; você não precisa fazer nada". O gatilho só roda em pasta confiável: quando ela abrir a pasta Cerebro pela primeira vez, se o VS Code ou o Claude perguntar se confia na pasta, clicar em **Sim, confio nos autores** (*Yes, I trust the authors*) ou **Sim**.

## Etapa 5. Abrir e mostrar
Guie um passo por mensagem.
- **No VS Code:** avise antes: "vou abrir outra janela só para você ver as notas; não feche esta: a nossa conversa da montagem continua aqui". Abra você mesmo a janela nova: no Mac, `open -a "Visual Studio Code" "<pasta do Cérebro>"`; no Windows, `code "<pasta do Cérebro>"`. Se o comando falhar, guie: menu **Arquivo → Nova Janela** (*File → New Window*) e, **na janela nova**, **Arquivo → Abrir Pasta…** (*File → Open Folder…*) → a nuvem dela na barra da esquerda (**iCloud Drive**, **OneDrive** ou **Google Drive**) → **Cerebro** → **Abrir**. Se o Cérebro ficou na pasta pessoal: no Mac, com a janela de escolher pasta aberta, Cmd + Shift + H; no Windows, Este Computador → Disco Local (C:) → Usuários → o nome dela. Só depois da montagem ela passa a abrir o Claude na pasta Cerebro. Mostre `Quente.md` (o que está pegando agora) e uma nota de projeto, com a pré-visualização ligada (a `Início.md` é a página de entrada do Obsidian; no VS Code ela não fica arrumada).
- **No Obsidian (se ela instalou):** abrir o Obsidian → **"Abrir pasta como cofre"** (*Open folder as vault*) → a nuvem dela na barra da esquerda (ou a pasta pessoal: no Mac, Cmd + Shift + H) → **Cerebro** → **Abrir**. Se perguntar sobre confiar no autor, confirmar (o molde só usa um tema e um ajuste visual). Mostrar **Início**, **Quente** e o **mapa** (ícone de "nós ligados" na barra da esquerda, ou Cmd/Ctrl + G). Se estiver em inglês: Settings (engrenagem) → General → Language → Português do Brasil → reiniciar.

Dica para ela: abrir e escrever à mão é para quando quiser; para organizar, achar e resumir, ela fala com você.

## Etapa 6. Ligar o Google
O Claude se liga ao Google por "conectores" da conta dela no claude.ai (vale para o app, para o VS Code e para esta conversa).

**Se ela não usa o Google ou não quer ligar agora:** não insista. Anote em "Pendências" do `HANDOFF.md` ("ligar o Google: basta pedir 'liga meu Google' numa conversa nova"), marque a etapa 6 como pendente no `progresso.md` e siga para a etapa 7. Tudo funciona sem o Google; as rotinas só ficam sem agenda e e-mail.
1. Confira se já estão ligados: procure ferramentas de Gmail, Google Calendar e Google Drive entre as suas. Se estiverem, teste direto (passo 3).
2. Se não estiverem, guie:
   - Abrir **claude.ai/customize/connectors** no navegador: é a tela de Conectores. Se o link não abrir: claude.ai → clicar no **nome dela** no canto de baixo à esquerda → procurar **Conectores** (em Personalizar ou em Configurações).
   - Ligar, um de cada vez, **Gmail**, **Google Agenda** (Calendar) e **Google Drive**, clicando no **+** ao lado de Conectores, se o serviço não estiver na lista, e depois em **Conectar** (*Connect*; às vezes *Install*), e entrando com a conta indicada na pergunta 7. Na tela do Google, marcar as permissões e **Permitir**.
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
3. **Testar**: `python3 -I "<pasta do Cérebro>/.sistema/extrair-whatsapp.py" --buscar "<primeiro nome de alguém da equipe que ela citou>"`. Se der "sem permissão", volte ao passo 2.
4. **Escolher**: peça os nomes das conversas que ela quer (sócios, equipe, fornecedores; nenhuma de paciente). Para cada nome, confira a grafia com `python3 -I "<pasta do Cérebro>/.sistema/extrair-whatsapp.py" --buscar "parte do nome"`; se vier mais de uma, pergunte qual é. Não use `--listar` para isso: ele traz os nomes de todas as conversas, inclusive de pacientes. No `~/Cerebro/.sistema/whatsapp-conversas.txt`: `modo: escolhidas`, uma conversa por linha com o nome **exatamente** como veio na busca e, em `eu:`, o nome dela.
5. **Filtro**: preencha `~/Cerebro/.sistema/whatsapp-filtro.txt` com o que nunca entra (pergunta 14 e dados de pacientes). Mostre as regras em 3 linhas e pergunte se quer acrescentar algo.
6. **Primeira leitura**: `python3 -I "<pasta do Cérebro>/.sistema/extrair-whatsapp.py" "$(date -v-1d '+%Y-%m-%dT%H:%M:%S')" ~/.cerebro-whatsapp/tmp/whatsapp` (saída fora do Cérebro de propósito: ele pode estar na nuvem), leia os arquivos gerados e mostre, em até 5 linhas, o que **guardaria** (combinados, datas, decisões), sem gravar ainda. Ajuste o filtro se preciso. Depois apague `~/.cerebro-whatsapp/tmp/whatsapp` e grave a data e hora de agora em `~/Cerebro/.sistema/ultima-leitura-whatsapp` (formato `AAAA-MM-DDTHH:MM:SS`).
7. Diga a ela: para mudar depois, é só pedir "inclui a conversa X no WhatsApp" ou "tira a conversa Y".

## Etapa 8. Rotinas e painel
Sem app de tarefas: **as tarefas moram nas notas** (caixinhas nos projetos e em "Tarefas soltas" do `Quente.md`) e o **painel** mostra tudo numa página. As rotinas estão em `rotinas/` neste kit; cada uma é uma "habilidade" do Claude (um passo a passo pronto, como um POP).

1. Instale só as que ela quis na pergunta 12 (na dúvida, as cinco; dá para desligar depois): `mkdir -p ~/.claude/skills && cp -R rotinas/<nome> ~/.claude/skills/`. Se já existir uma habilidade com o mesmo nome em `~/.claude/skills/`, não sobrescreva: pergunte.
   Ofereça também as **skills prontas** da pasta `skills-prontas/` (prontuário, relatório para o paciente e handoff), instaladas do mesmo jeito (`cp -R skills-prontas/<nome> ~/.claude/skills/`). Se ela instalar prontuário ou relatório, diga em até duas linhas: consentimento do paciente para gravar a consulta e para usar IA no resumo; e desligar, em claude.ai/settings/data-privacy-controls, o uso das conversas para treinar os modelos.
2. Em cada `~/.claude/skills/<nome>/SKILL.md`, troque os `{{ }}` (o nome dela e, na revisão semanal, o dia e a hora) e troque todo `$HOME/Cerebro` e todo `~/Cerebro` pelo caminho real da pasta do Cérebro escrito a partir de `$HOME`, sem `~` (ex.: `$HOME/Library/Mobile Documents/com~apple~CloudDocs/Cerebro`), se ela não ficou na pasta pessoal. Nos comandos das rotinas o caminho já está entre aspas: mantenha as aspas, porque a pasta da nuvem tem espaço no nome e, sem elas, o comando quebra; e o `~` não funciona dentro de aspas, por isso o `$HOME`. Depois confira com `grep -n "Cerebro" ~/.claude/skills/<nome>/SKILL.md` que todo comando com o caminho ficou entre aspas (agendas e critério de e-mail não vão aqui: as rotinas leem da seção "Google" do `~/Cerebro/CLAUDE.md`). No `assets/modelo.html` do painel, troque só o `{{NOME}}` do título; o resto do conteúdo é exemplo e cada rotina troca na hora.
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
Antes, leia `~/Cerebro/CLAUDE.md` e siga as regras dele no treino (pacientes, fonte com a marca `(sem fonte)`, nomes de arquivo): esta conversa não está aberta na pasta do Cérebro, então ele não foi carregado sozinho.
Peça para ela testar 4 frases, uma de cada vez, e mostre o resultado (no VS Code ou no Obsidian):
1. "Guarda isso: [uma ideia de conteúdo dela]" → nota em `0-entrada` ou nas ideias.
2. "Anota que a [pessoa da equipe ou parceira] me falou que [algo]" → completa a nota da pessoa.
3. "O que eu tenho essa semana?" → responde pelo `Quente.md` e pela Agenda.
4. "O que eu sei sobre [um projeto]?" → junta as notas e cita de onde veio.
Depois: `cd "<pasta do Cérebro>" && git add -A && git commit -m "Primeiros testes"`.

## Etapa 10. Fechar
1. Explique como abrir daqui para frente: abrir o Claude (VS Code ou aba Code do app) **na pasta Cerebro**. As regras ficam no `CLAUDE.md` de lá; ela não precisa lembrar de nada. Tire as linhas "Montagem do segundo cérebro em andamento" do `~/Cerebro/CLAUDE.md` e do `~/.claude/CLAUDE.md`.
1b. **Se o Cérebro ficou na nuvem: deixar a pasta sempre baixada.** Explique em uma linha: "para liberar espaço, a nuvem às vezes deixa arquivos guardados só na internet; aí eu posso não conseguir ler uma nota, ou demorar. Vamos marcar a pasta Cerebro para ficar sempre no computador (são só textos, ocupam pouco)." Guie um passo por mensagem, esperando ela dizer que fez:
   - Abra a pasta da nuvem: no Mac, Finder → barra da esquerda → **iCloud Drive**, **OneDrive** ou **Google Drive**; no Windows, Explorador de Arquivos → a nuvem na barra da esquerda. Clique com o botão direito (no Mac, Control + clique) na pasta **Cerebro**.
   - **iCloud Drive:** **Manter baixado** (*Keep Downloaded*). Se a opção não aparecer (Mac mais antigo), siga sem isso.
   - **OneDrive:** **Sempre manter neste dispositivo** (*Always keep on this device*).
   - **Google Drive:** **Acesso off-line** → **Disponível off-line** (*Offline access → Available offline*). Se não aparecer, o Drive dela já guarda tudo no computador (modo "espelhar"): siga.
   - Se o nome do botão for um pouco diferente, ela escolhe a opção com o mesmo sentido ("manter", "baixar", "off-line"). Não achou nenhuma: siga, e anote em "Pendências" do `HANDOFF.md`: "pasta Cerebro sempre baixada: diga 'deixa meu cérebro sempre baixado'".
   - Daqui em diante, se ler uma nota falhar ou travar, peça a ela que abra a pasta Cerebro no Finder ou no Explorador (isso baixa os arquivos) e tente de novo, antes de dizer que a nota não existe.
2. Complete `~/Cerebro/HANDOFF.md` (uma página): o que foi montado, o que ficou de fora, próximos passos e as "Pendências" (cada uma com a frase que ela pode dizer ao Claude para resolver depois).
2b. Se existir `~/.claude/CLAUDE.md` (o manual pessoal), acrescente na tabela "Onde fica cada coisa" (ou crie a seção): `| Segundo cérebro | <onde fica, em palavras, ex.: iCloud Drive › Cerebro> (<caminho real>) | CLAUDE.md e README.md |`, e logo abaixo da tabela: `Onde uma rotina ou skill disser ~/Cerebro, é essa pasta.` Assim o Claude sabe do Cérebro em qualquer pasta. Mostre a linha antes de gravar.
3. Ofereça, sem insistir, os próximos passos opcionais (um número por item):
   - Cópia de segurança: se o Cérebro ficou na nuvem, diga em uma linha que as notas já têm cópia fora do computador (só o histórico de versões mora neste computador). Se ficou na pasta pessoal, este é o mais importante dos opcionais: se o computador quebrar ou for roubado, perde tudo; ofereça pôr numa nuvem (iCloud, OneDrive ou Google Drive) ou num GitHub privado.
   - Ver o Cérebro no celular (Obsidian no celular + sincronização).
   - Uma rotina automática (ex.: fechamento da semana toda sexta). Atenção: o comando /schedule roda na nuvem e não enxerga a pasta do Cérebro nem as rotinas instaladas neste computador; só serve depois da cópia no GitHub. Sem isso, a rotina automática é uma tarefa agendada do app do Claude para computador, que roda com o computador ligado e o app aberto.
   - Ligar a segunda conta do Google.
4. Última mensagem: um resumo de 5 linhas do que ela tem agora, o link (ou o arquivo) do painel e as frases para lembrar ("guarda isso", "feito: …", "bom dia", "fecha o dia", "sextou") e, para conferir se ficou tudo certo, "confere o meu kit do Front".
5. Atualize `progresso.md` como **concluído**.
