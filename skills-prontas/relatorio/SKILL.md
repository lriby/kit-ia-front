---
name: relatorio
description: Gera uma apresentação HTML para o paciente a partir de um prontuário nutricional. Acione este skill sempre que o usuário digitar /relatorio ou pedir para gerar um relatório, resumo ou apresentação para o paciente. O output é um arquivo HTML com visual limpo e profissional, mostrando apenas os pontos que o paciente precisa saber: situação atual, orientações principais, suplementação, pendências e próximos passos.
---

# Skill: Relatório para o Paciente

Quando acionado, gere um arquivo HTML completo para ser enviado ao paciente.

**Dados do paciente (LGPD):** use só o primeiro nome do paciente; nunca CPF, telefone, e-mail ou endereço. Salve o arquivo numa pasta do consultório, nunca dentro do segundo cérebro.

---

## Entrada esperada

O usuário vai fornecer um prontuário — gerado pelo skill de prontuário ou escrito manualmente. Leia o prontuário e extraia apenas as informações relevantes para o paciente.

---

## O que incluir no relatório

Selecione apenas o que o paciente precisa saber. Não inclua anotações clínicas internas, raciocínio do nutricionista ou informações técnicas que não sejam acionáveis.

**Seções obrigatórias (se houver informação):**
- Cabeçalho com o primeiro nome do paciente e a data
- Situação atual — onde o paciente está hoje (peso, composição corporal, contexto geral), em linguagem acessível e positiva
- Orientações — o que fazer no dia a dia (alimentação, refeições, composição de prato)
- Suplementação — o que tomar, dose e horário
- Pendências — o que o paciente precisa providenciar ou enviar
- Próximos passos — metas e data do próximo contato ou retorno

**O que não incluir:**
- Percentuais de gordura ou dados técnicos sem contexto
- Comparações negativas ou linguagem que pode gerar ansiedade
- Jargões clínicos sem explicação
- Informações do prontuário que são anotações internas do nutricionista

---

## Tom de comunicação

- Direto, acolhedor e motivador
- Fala com o paciente como parceiro no processo, não como receptor de ordens
- Evita termos que podem soar como julgamento (ex: "excesso de gordura", "dieta ruim")
- Usa linguagem simples, sem termos técnicos desnecessários
- Reconhece o que o paciente já faz bem antes de apresentar mudanças

---

## Identidade visual

Estilo iOS/Notion: limpo, neutro, espaçado, tipografia clara.

**Paleta:**
- Fundo: #F7F7F5 (off-white quente)
- Cards: #FFFFFF com border-radius 16px e sombra suave (box-shadow: 0 1px 3px rgba(0,0,0,0.06), 0 4px 16px rgba(0,0,0,0.04))
- Texto principal: #1A1A1A
- Texto secundário: #6B6B6B
- Linha de separação: #EBEBEB
- Accent verde: #3D8B6F (para ícones e destaques positivos)
- Accent âmbar: #C97B2A (para pendências)
- Accent azul-acinzentado: #4A6FA5 (para próximos passos)

**Tipografia:**
- Fonte: system-ui, -apple-system, 'Segoe UI', sans-serif
- Título principal: 22px, weight 600
- Título de seção: 13px, weight 600, uppercase, letter-spacing 0.06em, cor #6B6B6B
- Corpo: 15px, line-height 1.6
- Peso leve para informações secundárias

**Layout:**
- Largura máxima: 600px, centralizado
- Padding interno dos cards: 20px 24px
- Gap entre cards: 12px
- Ícones: emoji simples (✅ ⚠️ 📅 💊 📋) ou SVG inline minimalista

**Sem animação e sem script:**
- O paciente costuma abrir o arquivo pela pré-visualização do WhatsApp ou do celular, que não roda script nem animação. Tudo tem de aparecer pronto, sem depender deles: nada de cards começando invisíveis (opacity 0) para aparecer depois.

---

## Estrutura do HTML

Gere um arquivo HTML completo, autocontido, sem dependências externas e sem `<script>`.

```
<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Relatório — [Primeiro nome]</title>
  <style>
    /* Reset, variáveis, layout, cards, tipografia */
  </style>
</head>
<body>
  <!-- Cabeçalho com nome e data -->
  <!-- Cards por seção: Situação Atual, Orientações, Suplementação, Pendências, Próximos Passos -->
  <!-- Rodapé discreto com nome do nutricionista se disponível -->
</body>
</html>
```

---

## Output

Nome do arquivo: `relatorio_[primeiro_nome].html`.

- **No Claude Code (VS Code ou aba Code do app):** na primeira vez, pergunte em que pasta do consultório ela guarda os materiais dos pacientes (ex.: Documentos › Consultório › Relatórios) e salve lá, nunca dentro do segundo cérebro (`~/Cerebro`). Com o sim dela, anote essa pasta no manual pessoal (`~/.claude/CLAUDE.md`, na tabela "Onde fica cada coisa" ou numa linha "Relatórios de pacientes: <pasta>"), para não perguntar de novo; nas próximas vezes, use a pasta anotada. Diga onde salvou, em linguagem simples, e ofereça abrir no navegador para ela conferir antes de enviar.
- **No chat (claude.ai):** gere o arquivo para download.
