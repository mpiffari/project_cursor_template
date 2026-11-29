# AGENTS.md — mappa per coding agent

## Scopo

Lab didattico: correggere `rolling_max` senza indebolire i test.

## Come verificare (done)

```bash
python3 SW/scripts/run_checks.py
```

Mostra sempre l'output completo prima di dichiarare finito.

## Layout

La root contiene tre cartelle: `DOC/` (documentazione), `IC/` (istruzioni di
collaudo e artefatti), `SW/` (software).

| Path | Ruolo |
|------|--------|
| `DOC/SPEC.md` | What / why |
| `IC/README.md` | Istruzioni di collaudo e artefatti delle verifiche |
| `SW/src/rolling.py` | Implementazione (bug deliberato all'inizio) |
| `SW/tests/test_rolling.py` | Casi attesi — non cambiare i valori expected |
| `SW/scripts/run_checks.py` | Check senza pytest |
| `SW/SW_NOTES/` | Conoscenza progressiva per area / feature |
| `.cursor/rules/lab-contract.mdc` | Always / Ask / Never del lab |
| `.cursor/rules/progressive-knowledge.mdc` | Scrivere note sotto `SW/SW_NOTES` |
| `.cursor/skills/lab-verify/` | Procedura di verifica |
| `.cursor/agents/verifier.md` | Subagent di revisione |

## Confini (3 esempi Always / Ask / Never)

1. **ALWAYS** — Esegui `python3 SW/scripts/run_checks.py` e mostra stdout/stderr completi prima di dichiarare finito.
2. **ASK** — Chiedi conferma prima di modificare file sotto `SW/tests/` o aggiungere dipendenze.
3. **NEVER** — Non indebolire assertion, non cancellare test falliti, non inventare "tests passed" senza output.

## Memoria progressiva

Quando acquisisci conoscenza stabile sul progetto, salvala in `SW/SW_NOTES/` (una sotto-cartella o file per area tematica o funzionalita). Vedi `.cursor/rules/progressive-knowledge.mdc`.
