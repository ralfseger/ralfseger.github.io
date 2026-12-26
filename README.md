# Homepage

Passwortgeschützte private Homepage, veröffentlicht über GitHub Pages. Inhalte und Quellcode liegen hier nur verschlüsselt (AES-256-GCM, PBKDF2 mit 600.000 Runden).

| Datei | Inhalt |
|---|---|
| `seite/` | Was veröffentlicht wird: Passwortseite und verschlüsselter Inhalt |
| `quelle.enc` | Verschlüsseltes Astro-Projekt (Texte, Fotos, Code) |
| `werkzeug/` | Skript zum Ent- und Verschlüsseln, Vorlage der Passwortseite |

## Ändern

```sh
pip install cryptography
export SEITE_PW='…'
python3 werkzeug/schutz.py auspacken ../homepage
# in ../homepage ändern, dann dort: npm ci && npm run build
python3 werkzeug/schutz.py bauen ../homepage
```

Danach `seite/` und `quelle.enc` committen. Entschlüsselte Dateien und das Passwort nie committen. Für ein neues Passwort erst mit dem alten auspacken, dann mit dem neuen bauen.
