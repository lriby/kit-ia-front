---
tipo: inicio
criado: AAAA-MM-DD
---

# Início

[[Quente]] · [[Decisões]] · [[README|Como o Cérebro funciona]]

![[Quente#Próximos 7 dias]]

## Para organizar
```base
filters:
  and:
    - file.inFolder("0-entrada")
    - file.basename != "README"
views:
  - type: table
    name: Entrada
    order:
      - file.name
      - file.mtime
    properties:
      file.mtime:
        displayName: Mexido em
    sort:
      - property: file.mtime
        direction: DESC
```

## Projetos e áreas
```base
filters:
  and:
    - or:
        - file.inFolder("1-projetos")
        - file.inFolder("2-areas")
    - file.basename != "README"
views:
  - type: table
    name: Projetos e áreas
    order:
      - file.name
      - file.folder
      - file.mtime
    properties:
      file.folder:
        displayName: Pasta
      file.mtime:
        displayName: Mexido em
    sort:
      - property: file.mtime
        direction: DESC
```

## Pessoas
```base
filters:
  and:
    - file.inFolder("pessoas")
    - file.basename != "README"
views:
  - type: table
    name: Pessoas
    order:
      - file.name
      - relacao
    properties:
      note.relacao:
        displayName: Relação
    sort:
      - property: file.name
        direction: ASC
```
