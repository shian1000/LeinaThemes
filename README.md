# Leina Themes

Downloadable themes for Leina Player (Ustawienia > Wygląd > Pobierz motyw).

- `index.json` lists the themes the app's browser shows.
- `themes/<id>/theme.json` is a theme; fonts and their licence sit next to it.

A theme is only data: colours (`#RRGGBB` or `#AARRGGBB`), a few look switches (`rounded`,
`chamfered`, `panelHeaders`, `uppercaseTitles`, `bevel`, `gripHeaders`, `grooveSlider`, `ledToggles`,
`panelFirst`, `playlistRows`, `thinMiniPlayer`, `windowTitleBar`), the app's icons (`iconStyle`: `filled` — Material Icons —, or the Material Symbols `outlined`, `rounded`, `sharp`, with `iconWeight` 100–700 and `iconFill`), the full player's digital display (`lcdBackground`, `lcdForeground`, and its own
font in `lcdFont`), the spectrum analyser's bars (`spectrumBars`: one colour or a bottom-to-top gradient,
`spectrumPeak`) and a font. Apps older than a switch just ignore it. Raise `version` in both files on
every change, so phones offer the update.

A theme may also propose appearance settings it looks best with (`suggestedSettings`):
`playerBackground` (`cover` / `solid`), `coverFilter` (`none` / `lain` / `monochrome`) with
`coverFilterStrength` (0–1) and `monochromeColor`, `coverPanel` (true / false), `coverPanelParts`
(`lcd`, `spectrum`, `equalizer`) and `coverPanelStart` (`theme` / `last` / `cover` / `panel`). The
app lists the ones that differ when the theme is picked and changes only those the user keeps
ticked; values it doesn't know are skipped. `format` is the file format; an app that does not know
it leaves the theme out.

The Rajdhani and Share Tech Mono (the display's digits) fonts in `themes/Cyberpunk/` are under the SIL Open
Font License 1.1 (`OFL.txt` there).

The Pixelify Sans and DSEG7 Classic fonts in `themes/Linamp/` are under the SIL Open Font License
1.1 (`OFL.txt` there), and so is Linamp Pixel, the theme's font: Pixelify Sans with square-cornered
digits and letters, built from `PixelifySans.ttf` by `tools/build_linamp_pixel.py` (needs
`fonttools`) — edit the glyphs there and rerun it rather than the TTF. Linamp Digits, the
display's time, is drawn by `tools/build_linamp_digits.py` (OFL 1.1 too). `playlistCurrent` /
`playlistSelected` colour Kolejka's song playing and ticked rows when `playlistRows` is on.
