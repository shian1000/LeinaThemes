# Leina Themes

Downloadable themes for Leina Player (Ustawienia > Wygląd > Pobierz motyw).

- `index.json` lists the themes the app's browser shows.
- `themes/<id>/theme.json` is a theme; fonts and their licence sit next to it.

A theme is only data: colours (`#RRGGBB` or `#AARRGGBB`), a few look switches (`rounded`,
`chamfered`, `panelHeaders`, `uppercaseTitles`, `bevel`, `gripHeaders`, `grooveSlider`, `ledToggles`,
`panelFirst`, `playlistRows`, `thinMiniPlayer`), the full player's digital display (`lcdBackground`, `lcdForeground`, and its own
font in `lcdFont`), the spectrum analyser's bars (`spectrumBars`: one colour or a bottom-to-top gradient,
`spectrumPeak`) and a font. Apps older than a switch just ignore it. Raise `version` in both files on
every change, so phones offer the update. `format` is the file format; an app that does not know
it leaves the theme out.

The Rajdhani font in `themes/Cyberpunk/` is under the SIL Open Font License 1.1 (`OFL.txt` there).

The Pixelify Sans and DSEG7 Classic fonts in `themes/Linamp/` are under the SIL Open Font License
1.1 (`OFL.txt` there).
