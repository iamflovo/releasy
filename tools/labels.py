#!/usr/bin/env python3
"""Labels prüfen. Aufruf im Projektordner:
  python3 tools/labels.py offen         Labels ohne gesicherten Inhaber (mit Artists) und Tracks ohne Label
  python3 tools/labels.py pruefen       prüft data/labelinfo.json und data/labels.json, Ausgabe „gültig“ oder Fehlerliste
  python3 tools/labels.py apple 2026-W52   Abfrage-Adressen für die Rechtezeilen (℗) der heiklen Tracks einer Woche
  python3 tools/labels.py slug "Name"   zeigt den Schlüssel zu einem Labelnamen
"""
import glob
import json
import os
import re
import sys
import unicodedata

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))


def slug(n):
    n = ''.join(c for c in unicodedata.normalize('NFD', n) if not 0x300 <= ord(c) <= 0x36f).lower()
    return re.sub('[^a-z0-9]+', '-', n).strip('-')


def lade(f):
    with open(f, encoding='utf-8') as h:
        return json.load(h)


I = lade('data/labelinfo.json')
B = lade('data/labels.json')


def namen(l):
    l = re.sub(r'^IN / ROTATION', 'IN/ROTATION', l or '')
    for x in re.split(r'\s+/\s+', l):
        x = x.strip().replace('IN/ROTATION', 'IN / ROTATION')
        x = I['alias'].get(slug(x), x)
        if x and slug(x) not in I['ohne']:
            yield x


L, leer = {}, []
for f in sorted(glob.glob('data/20*-W*.json')):
    for t in lade(f):
        if t.get('hid'):
            continue
        ns = list(namen(t.get('l')))
        if not ns:
            leer.append((f[5:-5], ', '.join(t['a']), t['t']))
        for n in ns:
            x = L.setdefault(slug(n), {'n': n, 'w': '', 'a': []})
            x['w'] = f[5:-5]
            x['a'] += [a for a in t['a'] if a not in x['a']]

W, U, D = I['who'], I['up'], I['dach']


def offen():
    o = [(k, v) for k, v in L.items() if k not in W or W[k].get('u')]
    o.sort(key=lambda x: x[1]['w'], reverse=True)
    o.sort(key=lambda x: x[0] in W)
    b = sum(k in W and not W[k].get('u') for k in L)
    u = sum(bool(W.get(k, {}).get('u')) for k in L)
    print(f'{len(L)} Labels, {b} belegt, {u} vermutet, {len(L) - b - u} offen')
    for k, v in o:
        print('vermutet' if k in W else 'OFFEN   ', v['w'], k, '|', v['n'], '|', ', '.join(v['a'][:4]))
    print(f'\n{len(leer)} Tracks ohne Label:')
    for x in leer:
        print('  ' + ' | '.join(x))


def apple(w):
    """Nur heikle Tracks: ohne Label, mit neuem Label oder bei einem Hauptlabel mit Unterlabels.
    5 pro Adresse, mehr liefert WebFetch nicht zuverlässig."""
    haupt = set(U.values())
    T = []
    for t in lade(f'data/{w}.json'):
        ks = [slug(n) for n in namen(t.get('l'))]
        g = 'ohne Label' if not ks else 'neues Label' if any(k not in W for k in ks) else 'Hauptlabel' if any(k in haupt for k in ks) else ''
        if g and not t.get('hid'):
            T.append((['ohne Label', 'neues Label', 'Hauptlabel'].index(g), g, t))
    T.sort(key=lambda x: x[0])
    ids = list(dict.fromkeys(t['am'] for _, _, t in T if t.get('am')))
    for k in range(0, len(ids), 5):
        print('https://itunes.apple.com/lookup?country=DE&id=' + ','.join(ids[k:k + 5]))
    for _, g, t in T:
        print(g, '|', t.get('am', 'ohne Apple-Nummer'), '|', t['a'][0], '|', t['t'], '|', t.get('l', ''))


def pruefen():
    e = []
    for k, w in W.items():
        if k != slug(k):
            e.append(f'who: {k} ist kein gültiger Schlüssel')
        if set(w) - set('fbovpu'):
            e.append(f'who {k}: unbekannte Felder')
        if not set(w) & set('fbovp'):
            e.append(f'who {k}: leer')
        if w.get('u', 1) != 1:
            e.append(f'who {k}: u darf nur 1 sein')
    for k, p in U.items():
        if k not in L:
            e.append(f'up: {k} kommt bei keinem Track vor')
        if p not in L and p not in D:
            e.append(f'up {k}: Hauptlabel {p} gibt es nicht (weder Label noch dach)')
        s, x = {k}, p
        while x:
            if x in s:
                e.append(f'up {k}: Kreis')
                break
            s.add(x)
            x = U.get(x)
    for k in D:
        if k in L:
            e.append(f'dach {k}: ist schon ein Label, gehört nicht in dach')
        if sum(p == k for p in U.values()) < 2:
            e.append(f'dach {k}: braucht mindestens 2 Unterlabels')
    for k in set(I['dj']) & set(I['major']):
        e.append(f'{k}: steht in dj und major')
    for k in I['alias']:
        if k != slug(k):
            e.append(f'alias: {k} ist kein gültiger Schlüssel')
    for k, v in B.items():
        if not re.fullmatch(r'[0-9a-f]{32}|w:.+', v):
            e.append(f'labels {k}: ungültiges Logo')
    print('\n'.join(e) if e else 'gültig')
    return bool(e)


if __name__ == '__main__':
    c = sys.argv[1] if len(sys.argv) > 1 else 'pruefen'
    if c == 'slug':
        print(slug(sys.argv[2]))
    elif c == 'offen':
        offen()
    elif c == 'apple':
        apple(sys.argv[2])
    else:
        sys.exit(pruefen())
