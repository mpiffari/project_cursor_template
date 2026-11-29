# Esercitazione agenti — progetto di esempio

Repo didattico per la lezione **Assistenti di coding — da vibe coding ad agenti ragionati** (30 dicembre).

Obiettivo: mostrare una **organizzazione chiara** di cartelle e file per lavorare con un coding agent (Cursor), non un monorepo di tutte le esercitazioni del corso.

## Struttura: DOC / IC / SW

| Cartella | Contenuto |
|----------|-----------|
| `DOC/` | Documentazione: what / why (`SPEC.md`) |
| `IC/` | Istruzioni di collaudo e artefatti prodotti dalle verifiche |
| `SW/` | Software: codice, test, script di verifica, note progressive |

In root restano solo i file che strumenti e agenti si aspettano lì: `README.md`, `AGENTS.md`, `LICENSE`, `.cursor/`, `.git`.

## Aprire correttamente in Cursor

1. **File → Open Folder** su questa cartella (la root che contiene `README.md` e `.git`).
2. Non aprire solo `SW/` o `SW/src/`.
3. Verificare Privacy Mode se il materiale lo richiede.
4. Primo messaggio Agent (sola lettura): spiegami il repo, entry point, come lanciare i check.

## Albero

```text
ai_project_template/                 <- Open Folder QUI
├── README.md                        <- come avviare umani
├── AGENTS.md                        <- mappa corta per qualsiasi agente
├── DOC/
│   └── SPEC.md                      <- what / why del lab
├── IC/
│   └── README.md                    <- istruzioni di collaudo + artefatti
├── SW/
│   ├── src/rolling.py               <- codice
│   ├── tests/test_rolling.py        <- prove (non indebolire)
│   ├── scripts/run_checks.py        <- comando-done senza dipendenze
│   └── SW_NOTES/                    <- conoscenza progressiva (per area)
│       ├── README.md
│       ├── rolling-max/NOTES.md
│       └── checks/NOTES.md
└── .cursor/                         <- contratto agentico (in git)
    ├── rules/lab-contract.mdc       <- Always / Ask / Never
    ├── rules/progressive-knowledge.mdc
    ├── skills/lab-verify/SKILL.md
    ├── agents/verifier.md
    ├── hooks.json
    └── hooks/ask-risky-shell.sh
```

## Comando-done

```bash
python3 SW/scripts/run_checks.py
# oppure, se disponibile:
(cd SW && python3 -m pytest -q)
```

All'inizio del lab il comando **deve fallire** (bug deliberato in `SW/src/rolling.py`).

## Sequenza lab (riassunto)

1. Leggere rule + skill (già presenti come esempi).
2. Baseline: lanciare i check.
3. Prompt debole vs prompt forte sullo stesso bug.
4. Opzionale: Plan Mode; subagent `verifier`.

## Repository vs Cursor Project

- Questo è un **repository/workspace** locale: basta Open Folder.
- Un **Cursor Project** (coordinator in cloud, collegato al repository GitHub) non serve agli studenti per questa esercitazione; il docente può mostrarlo come demo.
