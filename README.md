# ralfseger.github.io

Private Homepage von Ralf Seger – gebaut mit [Astro](https://astro.build) und [Tailwind CSS](https://tailwindcss.com), veröffentlicht über GitHub Pages.

## Aufbau

| Ordner | Inhalt |
|---|---|
| `src/pages/` | Seiten (`index.astro` = Startseite) |
| `src/components/` | Bausteine: Header, Hero, Über mich, Reisen, Momente, Footer |
| `src/content/reisen/` | Eine Markdown-Datei pro Reise – erscheint automatisch unter „Reisen“ |
| `src/assets/fotos/` | Originalfotos; Astro erzeugt daraus AVIF/WebP in mehreren Größen (ohne Metadaten) |
| `src/styles/global.css` | Farben, Schriften, Grundstile |
| `public/fonts/` | Selbst gehostete Schriften (keine Google-Fonts-Verbindung) |

## Veröffentlichen

Jeder Push auf `main` startet den Workflow `.github/workflows/deploy.yml`, der die Seite baut und veröffentlicht.

Lokal: `npm install`, dann `npm run dev` (Vorschau) oder `npm run build`.
