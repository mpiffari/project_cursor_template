# Layer MySQL opzionale per i run di rolling_max

Aggiungere MySQL 8 in Docker e un layer Python opzionale che apre la connessione e salva/ricarica i run di rolling_max, senza toccare i check attuali né aggiungere dipendenze al percorso principale.

## Da fare

- [ ] Aggiungere docker-compose.yml, SW/sql/init.sql e .env.example
- [ ] Implementare SW/src/db/connection.py e runs.py (save_run / load_run) più requirements-db.txt
- [ ] Aggiungere db_smoke.py, DOC/DB.md, riga in AGENTS.md e nota in SW/SW_NOTES/db
- [ ] Eseguire run_checks.py (output completo) e, se Docker c'è, lo smoke MySQL

Il lab resta com’è: [`python3 SW/scripts/run_checks.py`](SW/scripts/run_checks.py) non importa nulla del database e non richiede Docker. MySQL è un secondo percorso, avviato a mano.

`rolling_max` in [`SW/src/rolling.py`](SW/src/rolling.py) non viene modificato. Il salvataggio registra l’input e qualunque lista la funzione restituisce oggi (bug incluso).

## Scelte

- **Docker**: servizio `mysql:8.4` in [`docker-compose.yml`](docker-compose.yml) alla root, database `rolling_lab`, utente `lab` / password `lab`, porta `3306`, healthcheck. Lo schema è montato in `docker-entrypoint-initdb.d` (vale solo al primo volume vuoto).
- **Schema** in [`SW/sql/init.sql`](SW/sql/init.sql):
  - `runs` (`id`, `created_at`)
  - `run_points` (`run_id`, `idx`, `input_value`, `rolling_max`, PK composta, FK su `runs`). Valori interi, come i casi del lab. Una lista vuota è un run senza punti.
- **Driver**: Python non ha un client MySQL in stdlib. Dipendenza **solo opzionale** [`SW/requirements-db.txt`](SW/requirements-db.txt) con `PyMySQL`. I moduli DB non sono importati da `run_checks.py`. Nessun edit sotto [`SW/tests/`](SW/tests/).
- **Config**: variabili `MYSQL_HOST`, `MYSQL_PORT`, `MYSQL_USER`, `MYSQL_PASSWORD`, `MYSQL_DATABASE`, default allineati al compose. File [`.env.example`](.env.example) con quegli stessi valori di lab; nessun segreto reale.

## Codice

```mermaid
flowchart LR
  script[db_smoke.py] --> runs[db/runs.py]
  runs --> rolling[rolling_max]
  runs --> conn[db/connection.py]
  conn --> mysql[(MySQL in Docker)]
```

- [`SW/src/db/connection.py`](SW/src/db/connection.py): `get_connection()` legge le env e restituisce una connessione PyMySQL.
- [`SW/src/db/runs.py`](SW/src/db/runs.py):
  - `save_run(values, conn=None) -> int` calcola `rolling_max(values)`, inserisce il run e i punti, fa commit, restituisce l’id.
  - `load_run(run_id, conn=None) -> dict` con chiavi `values` e `rolling_max`, ordinate per `idx`.
- [`SW/scripts/db_smoke.py`](SW/scripts/db_smoke.py): salva `[1, 3, 2, 5]`, rilegge lo stesso id e stampa input e risultato. Fallisce se la connessione non c’è o se il round-trip non coincide con ciò che `rolling_max` ha calcolato. Non verifica la correttezza matematica del massimo (quella resta nei check esistenti).

## Documentazione minima del lab

- [`DOC/DB.md`](DOC/DB.md): come avviare il compose, installare `PyMySQL`, lanciare lo smoke.
- Riga in [`AGENTS.md`](AGENTS.md): il DB è opzionale e fuori dal comando-done.
- Nota breve in [`SW/SW_NOTES/db/NOTES.md`](SW/SW_NOTES/db/NOTES.md) (comandi, default, vincolo “init SQL solo a volume vuoto”).

## Verifica

1. `python3 SW/scripts/run_checks.py` e incollare stdout/stderr completi. Esito atteso: ancora fallimento sul bug deliberato di `rolling_max`, con gli stessi tre casi.
2. Se Docker è disponibile: `docker compose up -d`, attendere l’healthy, `pip install -r SW/requirements-db.txt`, `python3 SW/scripts/db_smoke.py`, e mostrare l’output. Se Docker non è disponibile, dirlo esplicitamente e non dichiarare lo smoke come passato.
