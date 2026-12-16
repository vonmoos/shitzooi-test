# Shitzooi live klaslokaal (prototype)

De docent maakt een klas aan met een code, leerlingen doen mee op hun eigen apparaat en volgen de dia's live. Keuzefilms en de vragenlijst verschijnen vanzelf op ieders scherm; de docent ziet wie klaar is.

- `index.html`: de site, één bestand (afbeeldingen ingebakken). Geschikt voor GitHub Pages.
- `src/`: bronbestanden (`index.html`, `cover.jpg`, `logo.png`).
- `build.py`: maakt `index.html` uit `src/`:
  `python3 build.py src/index.html index.html <SUPABASE_URL> <SUPABASE_PUBLISHABLE_KEY>`

Live verbinding tussen apparaten loopt via Supabase Realtime (presence, kanaal `shitzooi-klas-<code>`). Er wordt niets in de database opgeslagen. Zonder Supabase-gegevens werkt de site alleen tussen tabbladen in één browser.

De films en de vragenlijst zijn tijdelijke voorbeelden.
