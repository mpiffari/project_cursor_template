# IC — Istruzioni di collaudo

Qui vivono le istruzioni per collaudare il software e gli artefatti prodotti
dalle verifiche (output dei check, report, evidenze).

## Collaudo `rolling_max`

1. Dalla root del repository: `python3 SW/scripts/run_checks.py`
2. Esito atteso dopo la correzione: tutti i check OK (exit code 0).
3. Prima della correzione il comando esce con codice 1 (bug deliberato).
4. Casi attesi: vedi `DOC/SPEC.md`.

## Artefatti

Salva qui le evidenze prodotte durante il lavoro (per esempio l'output completo
del check). All'inizio del lab non ci sono artefatti.
