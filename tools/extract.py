"""Unpack disks A, B, C to work/ and list every Japanese string in work/strings.tsv (file, place, columns, text)."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import game, n88disk, nbas, pc98text as T
JP = re.compile(r'[^\x00-\x7f]')
rows = []
for d in 'ABC':
    disk = n88disk.from_zip(game.zip_path(), d); out = os.path.join(game.WORK, d); os.makedirs(out, exist_ok=True)
    for name, e in disk.files().items():
        data = disk.read(name)
        open(os.path.join(out, re.sub(r'[^A-Za-z0-9._-]', '_', name)), 'wb').write(data)
        if e[9] & 0xa0 == 0xa0:
            for no, body in nbas.load(data):
                for k, (a, b) in enumerate(nbas.strings(body)):
                    s = T.decode(body[a:b])
                    if JP.search(s): rows.append((d, name, f'{no}#{k}', T.columns(s), s))
                if body.lstrip(b'\x01')[:1] == b'\x91':          # DATA: word lists without quotes
                    s = T.decode(body.lstrip(b'\x01')[1:-1]).replace('<01>', '')
                    for k, w in enumerate(s.split(',')):
                        if JP.search(w): rows.append((d, name, f'{no}#D{k}', T.columns(w), w))
        elif not e[9] & 1:
            for i, l in enumerate(data.split(b'\x1a')[0].split(b'\r\n')):
                s = T.decode(l)
                if JP.search(s): rows.append((d, name, i + 1, T.columns(s), s))
open(os.path.join(game.WORK, 'strings.tsv'), 'w', encoding='utf-8').write('\n'.join('\t'.join(map(str, r)) for r in rows))
print(len(rows), 'Japanese strings ->', os.path.join('work', 'strings.tsv'))
