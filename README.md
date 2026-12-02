# Itranslator Online — ITRANS ⇄ Devanagari

A fully **static, server-free** re-implementation of the *Itranslator* Sanskrit
transliteration software published by Omkarananda Ashram Himalayas
(https://www.oah.in/Sanskrit/Itranslt.html), reverse-engineered into a plain
**HTML + CSS + JavaScript** web app.

The original shipped as Windows executables (Itranslator 99 / Itranslator 2003).
This project reproduces its conversion behaviour in the browser: no server, no
build step, no network access — clone (or download) and open.

## Run it

Open **`index.html`** in any modern browser. That is the whole installation.

`index.html` is a single self-contained file (engine, UI code and both fonts
embedded), generated from the `src/` files. If it is not present yet (fresh
clone before CI ran) or you changed the sources, rebuild it:

```sh
pip install fonttools brotli
mkdir -p src/fonts-raw
# fetch the two original fonts (Sanskrit 2003 + PaITur) — see credits below
cd src && python3 build.py --make-fonts
```

For development, `src/shell.html` + `src/fonts.css` + the JS files can be
opened/edited directly; `python3 src/build.py --linked` writes a root
`index.html` that references those separate files.

## Features

- **ITRANS 5.30 → Devanagari (Unicode)**, rendered with the original
  **Sanskrit 2003** font (embedded as a base64 `@font-face`, works offline).
- **ITRANS 5.30 → IAST** (Roman with diacritics, e.g. `raama` → `rāma`) and
  **→ plain Roman**, using the embedded **PaITur** font.
- The original program's exact behaviours:
  - alternate codes `kSa` / `ksha` → क्ष, `GY` / `j~n` → ज्ञ, `SRI` → श्री, `AUM` / `OM` → ॐ
  - vocalic vowels `RRi / RRI / LLi / LLI`, avagraha `.a` → ऽ
  - `M` anusvāra / `H` visarga, nukta consonants (`q`, `G`, etc.)
  - `{}` blocks ligature formation (virama + ZWNJ)
  - `##English text##` toggles ITRANS off/on; `#sanskrit` language markers
  - danda `|` / double danda `||`, Devanagari digits, Vedic accents
- Live conversion as you type, reference tables built in, file open/save
  (File Reader / download), HTML export of the output.
- Responsive single-column layout, works from `file://` with no network.

## Layout

```
index.html              the app — one self-contained file (generated; fonts + code embedded)
src/shell.html          HTML + CSS shell, links fonts.css, engine, app.js
src/fonts.css           @font-face rules with base64 woff2 data URIs (generated)
src/itrans-engine.js    ITRANS 5.30 → Unicode converter (table-driven)
src/app.js              UI logic: live conversion, reference tables, file I/O, export
src/build.py            builder: --make-fonts / --linked / default (inlined single file)
src/engine-test.js      Node smoke tests:  node src/engine-test.js
.github/workflows/build.yml   CI: fetches fonts, tests engine, builds, commits index.html
```

The build CI fetches the two fonts from byte-identical public mirrors
(md5-verified), embeds them, and commits `index.html` + `src/fonts.css` —
so the repo always carries the runnable single-file app.

## Reverse-engineering notes

The conversion engine is rebuilt from the ITRANS author's published
table-driven algorithm (longest-match tokenization; consonant-context state
machine that injects virama / end-word vowels; vowel → matra substitution;
`{}` = virama + ZWNJ; `##` toggles). Itranslator-specific alternate codes
(`kSa`, `ksha`, …) were added on top. Verified conversions:

| ITRANS | Devanagari | IAST |
| --- | --- | --- |
| `raama` | राम | rāma |
| `saMskRRita` | संस्कृत | saṃskṛta |
| `vidyA` | विद्या | vidyā |
| `kSa` | क्ष् | — |
| `GYaana` | ज्ञान | jñāna |
| `SRI` | श्री | śrī |
| `AUM` | ॐ | — |

## Credits & licenses

- **ITRANS 5.30 encoding, mapping tables and reference engine** —
  © 1991–2001 Avinash Chopde, MIT license
  (https://aczoom.com/itrans, https://github.com/avinash311/itrans).
  `src/itrans-engine.js` is an adaptation of that table-driven algorithm.
- **Itranslator 99 / Itranslator 2003 software, the Sanskrit 2003 and PaITur
  fonts** — © Omkarananda Ashram Himalayas, free software, redistributed as
  downloaded from their site (embedded in `src/fonts.css`; the CI fetches them
  from byte-identical mirrors: `sanskrit-lexicon/avlinks`,
  `asianlegacylibrary/asianlegacylibrary-wp`).
- This re-implementation is offered for preservation and interoperability of
  the original tool.
