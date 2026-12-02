#!/usr/bin/env python3
"""Build ../index.html from the src/ parts.

Modes:
  (default)      self-contained single file (fonts + engine + app inlined)
                - requires src/fonts.css (see --make-fonts)
  --linked      index.html that references src/fonts.css + src/*.js
                (works without an embedding step; used before the CI build
                lands, and for development)
  --make-fonts  generate src/fonts.css first, from src/fonts-raw/*.ttf
                (needs: pip install fonttools brotli), then build the
                self-contained file

The default-mode reassembly is byte-exact: rebuilding over an existing
index.html changes nothing.
"""
import base64
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, os.pardir))

LINK_FONTS = '<link rel="stylesheet" href="fonts.css">'
LINK_JS = ('<script src="itrans-engine.js"></script>\n'
           '<script src="app.js"></script>')


def read(name):
    return open(os.path.join(HERE, name), encoding='utf-8').read()


def make_fonts():
    """Convert the TTFs in src/fonts-raw/ into a base64 @font-face css."""
    raw = os.path.join(HERE, 'fonts-raw')
    fonts = [('Sanskrit2003.ttf', 'Sanskrit 2003'), ('paitur.ttf', 'PaITur')]
    rules = []
    for fname, family in fonts:
        ttf = os.path.join(raw, fname)
        if not os.path.exists(ttf):
            sys.exit('missing %s — put it in src/fonts-raw/ first' % ttf)
        woff2 = ttf[:-4] + '.woff2'
        os.system('fonttools ttLib.woff2 compress -o "%s" "%s"' % (woff2, ttf))
        if not os.path.exists(woff2):
            sys.exit('woff2 conversion failed for %s (is fonttools installed?)' % ttf)
        b64 = base64.b64encode(open(woff2, 'rb').read()).decode()
        rules.append(
            "@font-face{font-family:'%s';src:url(data:font/woff2;base64,%s) "
            "format('woff2');font-weight:normal;font-style:normal;"
            "font-display:swap;}" % (family, b64))
    css = '\n' + rules[0] + '\n' + rules[1] + '\n'
    open(os.path.join(HERE, 'fonts.css'), 'w', encoding='utf-8').write(css)
    print('wrote src/fonts.css (%d bytes)' % len(css))


def build(mode):
    shell = read('shell.html')
    if mode == 'linked':
        html = (shell.replace(LINK_FONTS,
                              '<link rel="stylesheet" href="src/fonts.css">', 1)
                    .replace(LINK_JS,
                             '<script src="src/itrans-engine.js"></script>\n'
                             '<script src="src/app.js"></script>', 1))
    else:
        fonts = read('fonts.css')
        engine = read('itrans-engine.js')
        app = read('app.js')
        html = (shell.replace(LINK_FONTS, '<style>' + fonts + '</style>', 1)
                    .replace(LINK_JS,
                             '<script>' + engine + '</script>\n'
                             '<script>' + app + '</script>', 1))

    target = os.path.join(ROOT, 'index.html')
    open(target, 'w', encoding='utf-8').write(html)
    print('written %s (%d bytes)' % (target, len(html)))


if __name__ == '__main__':
    mode = 'default'
    if '--linked' in sys.argv:
        mode = 'linked'
    if '--make-fonts' in sys.argv:
        make_fonts()
    if mode == 'default' and not os.path.exists(os.path.join(HERE, 'fonts.css')):
        if os.path.isdir(os.path.join(HERE, 'fonts-raw')):
            print('no src/fonts.css — generating from fonts-raw/ …')
            make_fonts()
        else:
            sys.exit('src/fonts.css not found.\n'
                     'Run with --make-fonts after placing Sanskrit2003.ttf and '
                     'paitur.ttf in src/fonts-raw/,\nor use --linked for the '
                     'external-file version.')
    build(mode)
