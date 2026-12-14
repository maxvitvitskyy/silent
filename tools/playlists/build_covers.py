# Витягує вшиті в mp3 обкладинки з SILENT_PLAYLISTS/READY у tools/playlists/covers/
# і прив'язує їх до треків за тим самим ключем, що й сторінка: normKey(виконавець)|normKey(назва).
import csv, hashlib, json, os, re, subprocess, sys, unicodedata
from pathlib import Path

SRC = Path('/Users/maxvitvitskyy/SILENT_PLAYLISTS')
READY = SRC / 'READY'
HERE = Path(__file__).resolve().parent
OUT = HERE / 'covers'
SIZE = 240

def norm(s):
    s = unicodedata.normalize('NFC', s)
    return re.sub(r'\s+', ' ', s.lower()).strip()

def key(a, t):
    return norm(a) + '|' + norm(t)

def loose(a, t):
    # назви з «/» і «?» у файлах (які не можна в імені файлу) збігаються за буквами й цифрами
    return re.sub(r'[\W_]+', '', norm(a) + norm(t))

# Рядки таблиці (та сама структура, що читає сторінка)
rows = []
with open(SRC / 'tracks.csv', encoding='utf-8-sig', newline='') as f:
    for r in csv.DictReader(f):
        a, t = (r.get('Виконавець') or '').strip(), (r.get('Назва') or '').strip()
        if a and t:
            rows.append((a, t))

# Ключі, що їх сторінка бере з таблиці (з дублями #n, як у buildTracks)
seen, ids = {}, {}
for a, t in rows:
    k = key(a, t)
    if k in seen:
        seen[k] += 1
        k2 = k + '#' + str(seen[k])
    else:
        seen[k] = 1
        k2 = k
    ids.setdefault(k2, (a, t))

# Файли READY: «Виконавець - Назва.mp3»
files = sorted(p for p in READY.iterdir() if p.suffix.lower() == '.mp3')
by_name = {}
for p in files:
    stem = p.stem
    if ' - ' not in stem:
        continue
    a, t = stem.split(' - ', 1)
    by_name.setdefault(key(a, t), []).append(p)
by_loose = {}
for p in files:
    stem = p.stem
    if ' - ' in stem:
        a, t = stem.split(' - ', 1)
        by_loose.setdefault(loose(a, t), []).append(p)

OUT.mkdir(exist_ok=True)
# ручні обкладинки для треків без файлу в READY (iTunes, перевірені за виконавцем); мапа: ключ -> шлях до jpg
EXTRA = SRC / 'COVERS_EXTRA' / 'cover_extra.json'
extra_map = json.loads(EXTRA.read_text(encoding='utf-8')) if EXTRA.exists() else {}
mapping, missing, nocover = {}, [], []
for tid, (a, t) in ids.items():
    cands = by_name.get(key(a, t)) or by_loose.get(loose(a, t))
    if not cands:
        missing.append(tid)
        continue
    src = cands[0]
    fn = hashlib.sha1(tid.encode('utf-8')).hexdigest()[:12] + '.jpg'
    dst = OUT / fn
    cmd = ['ffmpeg', '-v', 'error', '-y', '-i', str(src), '-map', '0:v:0', '-frames:v', '1',
           '-vf', f'crop=min(iw\\,ih):min(iw\\,ih),scale={SIZE}:{SIZE}', '-q:v', '4', str(dst)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0 or not dst.exists() or dst.stat().st_size == 0:
        nocover.append(tid)
        continue
    mapping[tid] = 'covers/' + fn

for k, src_path in extra_map.items():
    if k in mapping or k not in {key(a, t) for a, t in ids.values()}:
        continue
    # ручні обкладинки бувають 1000×1000 (iTunes): зменшуємо до SIZE, як і вшиті.
    # Суфікс -s у назві: колишні повнорозмірні файли мали ім'я без нього, а заміна файлу під тим самим
    # іменем до відвідувача не доїде (довгий кеш GitHub Pages), тож новий розмір = нове ім'я.
    fn = hashlib.sha1(k.encode('utf-8')).hexdigest()[:12] + '-s.jpg'
    dst = OUT / fn
    r = subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(SRC / src_path), '-frames:v', '1',
                        '-vf', f'crop=min(iw\\,ih):min(iw\\,ih),scale={SIZE}:{SIZE}', '-q:v', '4', str(dst)],
                       capture_output=True, text=True)
    if r.returncode != 0 or not dst.exists() or dst.stat().st_size == 0:
        dst.write_bytes((SRC / src_path).read_bytes())
    mapping[k] = 'covers/' + fn
# файли, на які мапа більше не посилається, переносимо в архів (не видаляємо)
used = {v.split('/', 1)[1] for v in mapping.values()}
arch = SRC / '_processing' / 'covers_unused'
for f in OUT.glob('*.jpg'):
    if f.name not in used:
        arch.mkdir(parents=True, exist_ok=True)
        f.replace(arch / f.name)
        print('у архів:', f.name)
(HERE / 'covers' / 'map.json').write_text(json.dumps(mapping, ensure_ascii=False, indent=1), encoding='utf-8')
print('рядків з ключем:', len(ids))
print('з обкладинкою:', len(mapping))
print('без файлу в READY:', len(missing))
for m in missing: print('  -', m)
print('без обкладинки:', len(nocover))
for m in nocover: print('  -', m)
print('файлів у READY без рядка:', len(files) - sum(1 for k in by_name if k in ids))

# Вписуємо мапу в сторінку між маркерами
html = (HERE / 'index.html').read_text(encoding='utf-8')
block = '/*COVERS:START*/const COVER_FILES=' + json.dumps(mapping, ensure_ascii=False) + ';/*COVERS:END*/'
new, n = re.subn(r'/\*COVERS:START\*/.*?/\*COVERS:END\*/', lambda _: block, html, flags=re.S)
assert n == 1, 'маркери COVERS не знайдено'
(HERE / 'index.html').write_text(new, encoding='utf-8')
print('мапу вписано в index.html')
