# immosearch
Stand: 2026-12-04, geprüft gegen Commit 88952f3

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
- **Dependencies:** `openimmo`, `openimmodb` (ab `prefetch_full()` mit `to_dom()`-Support
  für schnelle Listen; ältere Versionen funktionieren langsamer), `openimmolib`,
  `mdb`, `filedb`, `boolparse`
  (Suchausdrücke), `configlib`, `flask`, `wsgilib`, `peewee`, `peeweeplus`,
  `pyxb`.

### Bietet an
- **Such-API (WSGI)** mit Filter/Selector/Sort/Pager über OpenImmo-Daten.

## Deployment / Laufzeit
WSGI-Anwendung. Jede Route läuft in `peeweeplus.connected()` über die DBs
immosearch, mdb, openimmodb, filedb (`immosearch.orm.DATABASES`): eine Verbindung
pro DB und Request. ⚠️ ANNAHME: als Legacy-Endpoint noch aktiv, Ablösung durch
`immobrowse` im Gange.

## Ersetzbarkeit
Kopplungsgrad: **mittel**. Als Legacy explizit ersetzbar (Nachfolger vorhanden);
an `openimmodb`/`boolparse` gebunden.

## Weitere Doku
- `README.md` (Zweck: Legacy-Real-Estate-Search-API).
- Verwandt/Nachfolger: `immobrowse`; Basis: `openimmodb`, `boolparse`.
- ⚠️ ANNAHME: Zentrales Repo `homeinfo-architektur` (Ordner `komponenten/`) noch
  nicht geprüft.
