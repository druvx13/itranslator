# Itranslator Online — ITRANS ⇄ Devanagari (static re-implementation)

**Source:** https://www.oah.in/Sanskrit/Itranslt.html (Omkarananda Ashram Himalayas)
**Archived / reverse-engineered:** 2026-12-02

## Run it

Open **`index.html`** in any modern browser — that is the whole installation.
It is a single, fully self-contained static file (345 KB): no server, no build
step, no network access. Works from `file://`, from GitHub Pages, or from any
static host.

## What it is

A reverse-engineering of the original *Itranslator* Windows software
(Itranslator 99 / Itranslator 2003) as a plain HTML + CSS + JavaScript web app:

- **ITRANS 5.30 → Devanagari (Unicode)**, rendered with the original
  **Sanskrit 2003** font (embedded as base64 woff2 so output matches the
  original program, offline).
- **ITRANS 5.30 → Roman transliteration** and **→ IAST** with diacritics
  (PaITur font embedded).
- The original program's behaviours: `kSa`/`ksha` क्ष, `GY`/`j~n` ज्ञ, `SRI` श्री,
  `AUM`/`OM` ॐ, vocalic `RRi`/`RRI`/`LLi`/`LLI`, avagraha `.a`, `M`/`H`,
  nukta consonants, `{}` ligature blocking, `##…##` English toggles,
  `#sanskrit` language markers, danda `|`/`||`, Devanagari digits, Vedic
  accents, live conversion, file open/save, HTML export, built-in reference
  tables.

Verified conversions: `raama` → राम, `saMskRRita` → संस्कृत, `vidyA` → विद्या,
`kSa` → क्ष्, `GYaana` → ज्ञान, `SRI` → श्री.

## Repo layout

| Path | Contents |
| --- | --- |
| `index.html` | The app — the single self-contained file |
| `dump/` | Everything else that was downloaded from oah.in (archive) |

### What lives in `dump/`

| Path | Contents |
| --- | --- |
| `dump/Itranslt.html` | Main Itranslator page of oah.in |
| `dump/itranslator99.htm`, `dump/itranslator2003.htm` | Version download pages |
| `dump/i99beta.htm`, `dump/i2003beta.htm` | Beta version pages |
| `dump/files/` | All original programs: `Itranslator99.exe`, `Itranslator2003.exe`, `Itranslator98.exe`, beta builds, plus all 15 font/utility zips |
| `dump/extracted/` | Contents extracted from the installers — `Sanskrit2003.ttf`, `Sanskrit99.ttf`, DLLs, CHM help files |
| `dump/help2003/` | Complete Itranslator 2003 help documentation (29 HTML pages + images) |
| `dump/help99/` | Itranslator 99 help pages |
| `dump/img/`, `dump/images/` | All site graphics (screenshots, logos, keyboard charts) |
| `dump/fonts/` | Fonts as installable TTF + web-ready woff2 (Sanskrit2003, PaITur family) |
| `dump/itrans-data/` | Canonical ITRANS mapping tables (TSV) + reference JS engine from the ITRANS author |
| `dump/itrans-spec/` | ITRANS 5.3x specification pages and encoding-table images from aczoom.com |
| `dump/sayings.js`, `dump/Vidya_Prabodhini/…` | Supporting site assets referenced by the pages |
| `dump/README.md` | Original archive notes |

## Reverse-engineering notes

The conversion engine was rebuilt from the ITRANS author's published
table-driven algorithm (longest-match tokenization; consonant-context state
machine that injects virama/end-word-vowel; vowel→matra substitution;
`{}` = virama+ZWNJ; `##` toggles) and verified against the original help
documentation shipped in `dump/`. Alternate Itranslator codes (`kSa`, `ksha`)
were added to the vocabulary.

## Credits & licenses

- ITRANS 5.30 encoding © 1991–2001 Avinash Chopde (aczoom.com/itrans) —
  mapping tables and reference engine, MIT license.
- Itranslator software & Sanskrit 2003 / Sanskrit 99 / PaITur fonts ©
  Omkarananda Ashram Himalayas — free software, redistributed here as
  downloaded from their site.
- This re-implementation is offered for preservation and interoperability of
  the original tool.
