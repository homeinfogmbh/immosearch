# Changelog

- 2026-12-04 — Tobias Erlacher: Debug-Modus aus: unerwartete Fehler liefern nur noch `Internal server error.` (500) statt des Tracebacks; Traceback landet im uwsgi-Log
- 2026-12-04 — Tobias Erlacher: Sortierung nach `openimmo_obid`, `objektnr_intern`, `objektnr_extern`, `baujahr` lieferte 500 (Tupel-Einträge in `sort.OPTIONS` wurden aufgerufen); jetzt einfache Getter
- 2026-12-04 — Tobias Erlacher: `/customer/<cid>` serialisiert jede Immobilie nur noch einmal direkt ins Antwortdokument (vorher Prüf-`toxml()` pro Immobilie + komplettes `toxml()` der Antwort); bei fehlerhaften Immobilien unverändert der alte Weg
- 2026-12-04 — Tobias Erlacher: alle Routen in `peeweeplus.connected()` (eine DB-Verbindung pro Request statt pro Query); `/customer/<cid>` lädt die Immobilien gebündelt über `Immobilie.prefetch_full()` (Fallback ohne), Anhänge/Titelbild aus den vorgeladenen Daten; `filedb` als Dependency
- 2026-07-29 — Tobias Erlacher: CHANGELOG eingeführt (Claude-Onboarding)
