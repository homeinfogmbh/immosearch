# immosearch
Stand: 2026-07-29, geprüft gegen Commit 45becd1

## Zweck
Ältere („legacy") Immobilien-Such-API. Bietet Filterung, Sortierung und Paging
über Immobiliendaten (OpenImmo) für die Anzeige/Suche. Wird durch `immobrowse`
abgelöst.

## Stack & Einstiegspunkte
Python 3, Flask/`wsgilib`, Peewee via `peeweeplus`, XML via `pyxb`, Filter-
Ausdrücke via `boolparse`. Package `immosearch`. Module: `filter.py`,
`selector.py`, `sort.py`, `pager.py`, `lib.py`, `orm.py`, `wsgi.py`, `errors.py`.

## Schnittstellen
### Konsumiert
- **Dependencies:** `openimmo`, `openimmodb`, `openimmolib`, `mdb`, `boolparse`
  (Suchausdrücke), `configlib`, `flask`, `wsgilib`, `peewee`, `peeweeplus`,
  `pyxb`.

### Bietet an
- **Such-API (WSGI)** mit Filter/Selector/Sort/Pager über OpenImmo-Daten.

## Deployment / Laufzeit
WSGI-Anwendung. ⚠️ ANNAHME: als Legacy-Endpoint noch aktiv, Ablösung durch
`immobrowse` im Gange.

## Ersetzbarkeit
Kopplungsgrad: **mittel**. Als Legacy explizit ersetzbar (Nachfolger vorhanden);
an `openimmodb`/`boolparse` gebunden.

## Weitere Doku
- `README.md` (Zweck: Legacy-Real-Estate-Search-API).
- Verwandt/Nachfolger: `immobrowse`; Basis: `openimmodb`, `boolparse`.
- ⚠️ ANNAHME: Zentrales Repo `homeinfo-architektur` (Ordner `komponenten/`) noch
  nicht geprüft.
