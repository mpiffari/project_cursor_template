# SPEC — Lab rolling_max

## What

`rolling_max(values)` deve restituire, per ogni prefisso della lista, il massimo visto fino a quel punto.

Esempi:

- `[1, 3, 2, 5]` → `[1, 3, 3, 5]`
- `[]` → `[]`
- `[5, 4, 3]` → `[5, 5, 5]`

## Why

Esercizio controllato per confrontare prompt vago e contratto verificabile con un agente di coding.

## Out of scope

- Nuove API pubbliche
- Dipendenze aggiuntive
- Cambiare i valori attesi nei test
