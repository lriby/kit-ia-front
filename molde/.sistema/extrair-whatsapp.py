#!/usr/bin/env python3
"""Tira do WhatsApp do Mac as mensagens novas das conversas escolhidas, para o "fecha o dia" ler.
O que entra é decidido em whatsapp-conversas.txt: "modo: todas" (todas as conversas, menos as linhas
que começam com "- ") ou "modo: escolhidas" (só as conversas listadas, uma por linha, com o nome exato).
Uso: extrair-whatsapp.py <desde ISO local, ex. 2026-11-01T23:00:00> <pasta de saída> [arquivo de conversas]
     extrair-whatsapp.py --buscar <parte do nome>   (mostra só as conversas com esse nome, para conferir a grafia)
     extrair-whatsapp.py --listar [quantas]   (mostra as conversas mais recentes; traz nomes de todo mundo, inclusive pacientes)
Grava partes de até 35 mil caracteres (whatsapp-01.txt, -02...). Imprime o total de mensagens.
Sai com 2 quando não consegue ler o WhatsApp: falta Acesso Total ao Disco para o app que chamou
(Ajustes do Sistema → Privacidade e Segurança → Acesso Total ao Disco).
O WhatsApp em si não é tocado: os arquivos são copiados para a pasta temporária do sistema antes da leitura (nunca para dentro do Cérebro, que pode estar na nuvem). Use como pasta de saída ~/.cerebro-whatsapp/tmp/whatsapp.
Áudios: transcritos aqui no Mac se houver whisper-cli + ffmpeg (opcional; modelo em ~/.cache/whisper). Sem eles, fica só "[áudio m:ss]".
Cada transcrição fica guardada em ~/.cerebro-whatsapp/cache/audios/ (fora do Cérebro e da nuvem) e não é refeita. Sem as ferramentas, fica só "[áudio m:ss]"."""
import shutil, sqlite3, subprocess, sys, tempfile, unicodedata
from datetime import datetime
from pathlib import Path

LISTAR = len(sys.argv) > 1 and sys.argv[1] in ("--listar", "--buscar")
BUSCA = ""
if LISTAR:
    if sys.argv[1] == "--buscar":
        BUSCA, QUANTAS = " ".join(sys.argv[2:]).strip(), 100000
        if not BUSCA:
            print("uso: --buscar <parte do nome da conversa>", file=sys.stderr)
            sys.exit(1)
    else:
        QUANTAS = int(sys.argv[2]) if len(sys.argv) > 2 else 40
    desde, saida = datetime.now(), Path(tempfile.gettempdir()) / "wa-listar"
    config = Path("/nao-existe")
else:
    desde = datetime.fromisoformat(sys.argv[1])
    saida = Path(sys.argv[2])
    config = Path(sys.argv[3]) if len(sys.argv) > 3 else Path(__file__).with_name("whatsapp-conversas.txt")
WHATSAPP = Path.home() / "Library/Group Containers/group.net.whatsapp.WhatsApp.shared"
CORE_DATA = 978307200            # segundos entre 1970 e 2001 (o WhatsApp conta a partir de 2001)
LIMITE_PARTE = 35000             # caracteres por arquivo de saída
LIMITE_CONVERSA = 25000          # caracteres por conversa (fica o mais recente)
PULAR = {6, 14, 15}              # evento de grupo, mensagem apagada, figurinha
MODELO_AUDIO = Path.home() / ".cache/whisper/ggml-large-v3-turbo.bin"
CACHE_AUDIO = Path.home() / ".cerebro-whatsapp" / "cache" / "audios"   # fora da pasta do Cérebro, que pode estar na nuvem
ROTULO = {1: "[foto]", 2: "[vídeo]", 3: "[áudio]", 4: "[contato]", 5: "[localização]", 8: "[documento]"}

def sem_acento(texto):
    """Minúsculas e sem acento, para a busca achar 'lucia' em 'Lúcia'."""
    return "".join(c for c in unicodedata.normalize("NFD", texto.lower()) if unicodedata.category(c) != "Mn")

def transcrever(caminho):
    """Texto do áudio (cache primeiro); vazio se não der para transcrever."""
    if not caminho:
        return ""
    origem = WHATSAPP / "Message" / caminho
    guardado = CACHE_AUDIO / (Path(caminho).stem + ".txt")
    if guardado.exists():
        return guardado.read_text(encoding="utf-8")
    if not origem.exists() or not MODELO_AUDIO.exists() or not shutil.which("whisper-cli") or not shutil.which("ffmpeg"):
        return ""
    wav = tmp / "audio.wav"
    try:
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(origem), "-ar", "16000", "-ac", "1", str(wav)],
                       check=True, timeout=120)
        r = subprocess.run(["whisper-cli", "-m", str(MODELO_AUDIO), "-l", "pt", "-nt", "-np", "-f", str(wav)],
                           capture_output=True, text=True, check=True, timeout=900)
    except (subprocess.SubprocessError, OSError):
        return ""
    texto = " ".join(l.strip() for l in r.stdout.splitlines() if l.strip() and l.strip() != "[BLANK_AUDIO]")
    CACHE_AUDIO.mkdir(parents=True, exist_ok=True)
    guardado.write_text(texto, encoding="utf-8")
    return texto

# Configuração: modo (todas | escolhidas), quem é "eu", conversas escolhidas e conversas fora
modo, eu, grupos, excluidos = "escolhidas", "Eu", [], set()
if config.exists():
    for linha in config.read_text(encoding="utf-8").splitlines():
        linha = linha.strip()
        if not linha or linha.startswith("#"):
            continue
        if linha.startswith("- "):
            excluidos.add(linha[2:].strip())
            continue
        chave, sep, valor = linha.partition(":")
        if sep and chave.strip().lower() == "modo":
            modo = valor.strip().lower()
        elif sep and chave.strip().lower() == "eu":
            eu = valor.strip()
        else:
            grupos.append(linha)

# Copia os arquivos do WhatsApp (o app pode estar aberto; nunca se lê o original)
tmp = Path(tempfile.mkdtemp(prefix="wa-"))
try:
    try:
        for nome in ("ChatStorage.sqlite", "ContactsV2.sqlite"):
            for sufixo in ("", "-wal", "-shm"):
                origem = WHATSAPP / (nome + sufixo)
                if origem.exists():
                    shutil.copy2(origem, tmp / (nome + sufixo))
    except PermissionError as e:
        print(f"sem permissão para ler o WhatsApp (dê Acesso Total ao Disco ao app que chamou): {e}", file=sys.stderr)
        sys.exit(2)
    if not (tmp / "ChatStorage.sqlite").exists():
        print("WhatsApp não encontrado neste Mac", file=sys.stderr)
        sys.exit(2)

    db = sqlite3.connect(f"file:{tmp / 'ChatStorage.sqlite'}?mode=ro", uri=True)
    if (tmp / "ContactsV2.sqlite").exists():
        db.execute(f"attach database 'file:{tmp / 'ContactsV2.sqlite'}?mode=ro' as c")
        tem_contatos = True
    else:
        tem_contatos = False

    # Nomes: agenda do telefone primeiro, depois o nome da conversa individual
    nomes = {}
    if tem_contatos:
        for lid, jid, nome in db.execute("select ZLID, ZWHATSAPPID, ZFULLNAME from c.ZWAADDRESSBOOKCONTACT"):
            for chave in (lid, jid):
                if chave and nome and chave not in nomes:
                    nomes[chave] = nome
    for jid, nome in db.execute("select ZCONTACTJID, ZPARTNERNAME from ZWACHATSESSION where ZSESSIONTYPE=0"):
        if jid and nome and jid not in nomes:
            nomes[jid] = nome

    if LISTAR:
        sql = """select s.ZPARTNERNAME, s.ZSESSIONTYPE, s.ZLASTMESSAGEDATE from ZWACHATSESSION s
                 where s.ZSESSIONTYPE in (0,1) and s.ZPARTNERNAME is not null and s.ZLASTMESSAGEDATE is not null
                 order by s.ZLASTMESSAGEDATE desc limit ?"""
        achadas = 0
        for nome, tipo, data in db.execute(sql, (QUANTAS,)):
            if BUSCA and sem_acento(BUSCA) not in sem_acento(nome):
                continue
            achadas += 1
            print(f"{achadas:>3}. {nome.strip()}  ({'grupo' if tipo else 'contato'}, última mensagem {datetime.fromtimestamp(data + CORE_DATA):%d/%m})")
        if BUSCA and not achadas:
            print(f"nenhuma conversa com \"{BUSCA}\" no nome")
        sys.exit(0)

    # Conversas que entram
    conversas, achados = {}, set()
    for pk, tipo, nome in db.execute("select Z_PK, ZSESSIONTYPE, ZPARTNERNAME from ZWACHATSESSION where ZSESSIONTYPE in (0,1)"):
        nome = (nome or "").strip()
        entra = bool(nome) and (modo == "todas" or nome in grupos)
        if entra and nome not in excluidos:
            conversas[pk] = (nome, tipo)
            if nome in grupos:
                achados.add(nome)
    for g in grupos:
        if g not in achados:
            print(f"conversa não encontrada no WhatsApp: {g}", file=sys.stderr)
    if not conversas:
        print(0)
        sys.exit(0)

    # Mensagens do período
    desde_cd = desde.timestamp() - CORE_DATA
    ids = ",".join(str(pk) for pk in conversas)
    linhas = db.execute(f"""
        select m.ZCHATSESSION, m.ZMESSAGEDATE, m.ZISFROMME, m.ZMESSAGETYPE, m.ZTEXT, m.ZPUSHNAME,
               g.ZMEMBERJID, md.ZTITLE, md.ZMOVIEDURATION, md.ZVCARDNAME, md.ZMEDIALOCALPATH
        from ZWAMESSAGE m
        left join ZWAGROUPMEMBER g on g.Z_PK = m.ZGROUPMEMBER
        left join ZWAMEDIAITEM md on md.ZMESSAGE = m.Z_PK
        where m.ZCHATSESSION in ({ids}) and m.ZMESSAGEDATE >= ?
        order by m.ZCHATSESSION, m.ZMESSAGEDATE""", (desde_cd,)).fetchall()

    por_conversa, total = {}, 0
    for chat, data, de_mim, tipo, texto, push, membro, titulo, duracao, vcard, arquivo in linhas:
        if tipo in PULAR:
            continue
        texto = (texto or "").strip()
        if not texto and tipo not in ROTULO:
            continue
        nome_chat, tipo_chat = conversas[chat]
        if de_mim:
            quem = eu
        elif tipo_chat == 0:
            quem = nome_chat
        else:
            quem = nomes.get(membro or "") or (f"~{push.strip()}" if push else "alguém")
        partes = []
        if tipo in ROTULO:
            rotulo = ROTULO[tipo]
            if tipo == 3 and duracao:
                rotulo = f"[áudio {int(duracao // 60)}:{int(duracao % 60):02d}]"
            elif tipo == 4 and vcard:
                rotulo = f"[contato: {vcard}]"
            elif tipo == 8 and titulo:
                rotulo = f"[documento: {titulo}]"
            partes.append(rotulo)
        if texto:
            partes.append(texto.replace("\n", " / "))
        elif titulo and tipo in (1, 2):
            partes.append(titulo.replace("\n", " / "))
        if tipo == 3:
            fala = transcrever(arquivo)
            if fala:
                partes.append(f"(transcrito) {fala}")
        quando = datetime.fromtimestamp(data + CORE_DATA)
        por_conversa.setdefault(chat, []).append((quando, f"{quando:%H:%M} {quem}: {' '.join(partes)}"))
        total += 1

    # Monta os blocos, um por conversa (contatos antes dos grupos, em ordem de nome)
    blocos = []
    ordem = sorted(por_conversa, key=lambda pk: (conversas[pk][1], conversas[pk][0].lower()))
    for pk in ordem:
        nome, tipo = conversas[pk]
        msgs = por_conversa[pk]
        cabecalho = f"## {nome} ({'grupo' if tipo else 'contato'}, {len(msgs)} mensagens)"
        corpo, dia = [], None
        for quando, linha in msgs:
            if quando.date() != dia:
                dia = quando.date()
                corpo.append(f"— {dia:%d/%m} —")
            corpo.append(linha)
        texto = "\n".join(corpo)
        if len(texto) > LIMITE_CONVERSA:
            omitidas = 0
            while len(texto) > LIMITE_CONVERSA and corpo:
                corpo.pop(0)
                omitidas += 1
                texto = "\n".join(corpo)
            texto = f"(… {omitidas} linhas anteriores omitidas)\n" + texto
        blocos.append(f"{cabecalho}\n{texto}\n")

    if saida.exists():
        # Só apaga a pasta de saída se ela for mesmo uma leitura antiga (só arquivos whatsapp-NN.txt)
        estranhos = [f.name for f in saida.iterdir() if not (f.is_file() and f.name.startswith("whatsapp-") and f.suffix == ".txt")]
        if estranhos:
            print(f"a pasta de saída {saida} tem outros arquivos ({', '.join(estranhos[:3])}); nada foi apagado. Use uma pasta só para isso, como .sistema/tmp/whatsapp", file=sys.stderr)
            sys.exit(2)
        shutil.rmtree(saida)
    if blocos:
        saida.mkdir(parents=True)
        n_contatos = sum(1 for pk in por_conversa if conversas[pk][1] == 0)
        n_grupos = len(por_conversa) - n_contatos
        abertura = (f"Mensagens do WhatsApp de {desde:%d/%m %H:%M} até {datetime.now():%d/%m %H:%M}, "
                    f"só das conversas escolhidas: {n_contatos} contatos e {n_grupos} grupos com mensagens novas.\n\n")
        partes, atual = [], abertura
        for bloco in blocos:
            if len(atual) + len(bloco) > LIMITE_PARTE and atual != abertura:
                partes.append(atual)
                atual = ""
            atual += bloco + "\n"
        partes.append(atual)
        for i, parte in enumerate(partes, 1):
            (saida / f"whatsapp-{i:02d}.txt").write_text(parte, encoding="utf-8")
    print(total)
finally:
    shutil.rmtree(tmp, ignore_errors=True)
