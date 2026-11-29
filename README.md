# Esercitazione agenti — repository guida

Repo didattico per la lezione **Assistenti di coding — da vibe coding ad agenti ragionati** (30 dicembre).

Obiettivo: mostrare una **organizzazione chiara** di cartelle e file per lavorare con un coding agent (Cursor), non un monorepo di tutte le esercitazioni del corso.

## Aprire correttamente in Cursor

1. **File → Open Folder** su questa cartella (la root che contiene `README.md` e `.git`).
2. Non aprire solo `src/`.
3. Verificare Privacy Mode se il materiale lo richiede.
4. Primo messaggio Agent (sola lettura): spiegami il repo, entry point, come lanciare i check.

## Albero (cosa deve restare stampato)

```text
esercitazione-agenti-guida/          <- Open Folder QUI
├── README.md                        <- come avviare umani
├── AGENTS.md                        <- mappa corta per qualsiasi agente
├── docs/
│   └── SPEC.md                      <- what / why del lab
├── SW/
│   └── SW_NOTES/                    <- conoscenza progressiva (per area)
│       ├── README.md
│       ├── rolling-max/NOTES.md
│       └── checks/NOTES.md
├── src/                             <- codice
│   └── rolling.py
├── tests/                           <- prove (non indebolire)
│   └── test_rolling.py
├── scripts/
│   └── run_checks.py                <- comando-done senza dipendenze
└── .cursor/                         <- contratto agentico (in git)
    ├── rules/
    │   ├── lab-contract.mdc         <- Always / Ask / Never
    │   └── progressive-knowledge.mdc
    ├── skills/
    │   └── lab-verify/SKILL.md      <- cartella + SKILL.md
    ├── agents/
    │   └── verifier.md
    ├── hooks.json
    └── hooks/
        └── ask-risky-shell.sh
```

## Comando-done

```bash
python3 scripts/run_checks.py
# oppure, se disponibile:
python3 -m pytest -q
```

All'inizio del lab il comando **deve fallire** (bug deliberato in `src/rolling.py`).

## Sequenza lab (riassunto)

1. Creare/verificare rule + skill (gia presenti come esempi).
2. Baseline: lanciare i check.
3. Prompt debole vs prompt forte sullo stesso bug.
4. Opzionale: Plan Mode; subagent `verifier`.

## Repository vs Cursor Project

- Questo e un **repository/workspace** locale: basta Open Folder.
- Un **Cursor Project** (coordinator cloud) non serve per questa esercitazione.
