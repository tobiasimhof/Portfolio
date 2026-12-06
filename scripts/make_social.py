#!/usr/bin/env python3
"""Bereitet die Canva-Exporte der Social-Media-Seite fuer das Web auf.

Die Grafiken kommen als PNG aus Canva, teils in 2304 x 2880, teils in
1080 x 1350. Daraus entstehen WebP-Dateien in zwei Groessen:
  NAME.webp    grosse Fassung fuer die Lightbox (laengste Kante siehe GROSS)
  NAME-t.webp  kleine Fassung fuer die Seite (laengste Kante siehe KLEIN)

Breite Grafiken (Infoscreen, Intranet-Kopfbild) fuellen die Satzbreite und
bekommen nur die grosse Fassung, wie die breiten Fotos in make_photos.py.

Text in Grafiken vertraegt weniger Kompression als ein Foto: Bei Qualitaet 82
franst die Schrift an den Kanten nicht aus, darunter sieht man es an den
duennen Linien der Uhrzeiten und Preise.

Aufruf:  python3 scripts/make_social.py QUELLORDNER
"""
import sys, os
from PIL import Image

# Quelldatei (Canva-Export)  ->  (Zielname ohne Endung, breit?)
GRAFIKEN = {
    '008926e4-image.png': ('erste-schicht-01', False),  # Deine erste Schicht
    '21899258-image.png': ('erste-schicht-02', False),  # So laeuft dein erster Tag
    'fa1fcdbe-image.png': ('erste-schicht-03', False),  # Das sind deine Leute
    'bca2244a-image.png': ('erste-schicht-04', False),  # Das liegt fuer dich bereit
    '08a4a205-image.png': ('erste-schicht-05', False),  # Deine Schichten
    'da9d6a77-image.png': ('erste-schicht-06', False),  # Das verdienst du
    '88fd5269-image.png': ('erste-schicht-07', False),  # Was fast alle fragen
    '33c28619-image.png': ('erste-schicht-08', False),  # Bis Montag
    'df7a041b-image.png': ('erste-schicht-infoscreen', True),
    'b0c5a187-image.png': ('erste-schicht-intranet', True),
    '1dad8537-image.png': ('erste-schicht-fokus-post', False),
    '3efd96d6-image.png': ('erste-schicht-fokus-story', False),
}

GROSS = 1600   # laengste Kante der Lightbox-Fassung
KLEIN = 900    # laengste Kante der Fassung auf der Seite (Folien sind dort hoechstens 340 px breit)
QUALITAET = 82

ZIEL = os.path.join(os.path.dirname(__file__), '..', 'assets', 'img')


def auf_kante(im, kante):
    w, h = im.size
    f = kante / max(w, h)
    if f >= 1:
        return im.copy()
    return im.resize((round(w * f), round(h * f)), Image.LANCZOS)


def main():
    quelle = sys.argv[1] if len(sys.argv) > 1 else '.'
    os.makedirs(ZIEL, exist_ok=True)
    for datei, (name, breit) in GRAFIKEN.items():
        pfad = os.path.join(quelle, datei)
        if not os.path.exists(pfad):
            print('fehlt: %s' % pfad)
            continue
        im = Image.open(pfad).convert('RGB')
        groessen = [(GROSS, '.webp')]
        if not breit:
            groessen.append((KLEIN, '-t.webp'))
        for kante, endung in groessen:
            out = os.path.join(ZIEL, name + endung)
            klein = auf_kante(im, kante)
            klein.save(out, 'WEBP', quality=QUALITAET, method=6)
            print('%-34s %4d x %4d %4d KB' % (name + endung, klein.width, klein.height,
                                              os.path.getsize(out) // 1024))


if __name__ == '__main__':
    main()
