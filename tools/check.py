"""Asset/registry consistency: every unit id resolves to mesh + texture + icon + names, every sound has a file and a subtitle. Run: python3 tools/check.py"""
import glob, json, os, re, struct, sys
H = os.path.dirname(os.path.abspath(__file__)); R = H + '/../src/main/resources/assets/nierautomata/'; sys.path.insert(0, H); import icons
bad = []; ex = lambda p: os.path.exists(R + p); V = icons.variants(); used = set()
en, ja = (json.load(open(R + f'lang/{l}.json')) for l in ('en_us', 'ja_jp'))
src = {f: open(f, encoding='utf8').read() for f in glob.glob(H + '/../src/main/java/**/*.java', recursive=True)}; allsrc = ''.join(src.values())
ids = sorted(f[:-15] for f in os.listdir(R + 'models/item') if f.endswith('_spawn_egg.json'))
for i in ids:
    m, t, _ = icons.resolve(i, V); used.add(t)
    for p in (f'meshes/{m}.nmsh', f'textures/entity/{t}.png', f'textures/entity/{t}_glow.png', f'textures/item/{i}_spawn_egg.png'):
        if not ex(p): bad.append(f'{i}: no {p}')
    for k in (f'entity.nierautomata.{i}', f'item.nierautomata.{i}_spawn_egg'):
        if k not in en or k not in ja: bad.append('no name ' + k)
    if f'"{i}"' not in allsrc: bad.append(f'{i}: not registered in Java')
for i in V: (i in ids) or bad.append(f'{i}: no spawn egg model')
for f in os.listdir(R + 'models/item'):
    for t in json.load(open(R + 'models/item/' + f)).get('textures', {}).values():
        if t.startswith('nierautomata:') and not ex('textures/' + t[13:] + '.png'): bad.append(f'{f}: no texture {t}')
S = json.load(open(R + 'sounds.json')); C = set(re.findall(r'= s\("(\w+)"\)', allsrc))
for n, d in S.items():
    for x in d['sounds']:
        if not ex('sounds/' + (x if isinstance(x, str) else x['name']).split(':')[1] + '.ogg'): bad.append(f'sound {n}: file missing')
    if 'subtitle' in d and (d['subtitle'] not in en or d['subtitle'] not in ja): bad.append(f'sound {n}: no subtitle text')
bad += [f'sound {n} only in Java or only in sounds.json' for n in C ^ set(S)]
tex = {f[:-4] for f in os.listdir(R + 'textures/entity') if not f.endswith('_glow.png')}
bad += [f'unused texture {t}' for t in tex - used if not any(f'"{t[k:]}"' in allsrc for k in [0] + [m.start() for m in re.finditer('_', t)])]; bad += [f'mesh {f} unreferenced' for f in os.listdir(R + 'meshes') if f[:-5] not in {icons.resolve(i, V)[0] for i in ids} and f'"{f[:-5]}"' not in allsrc]
bad += [f'non-ASCII source {f}' for f, s in src.items() if not s.isascii()]; bad += [k + ' only in one language' for k in en.keys() ^ ja.keys()]
print(len(ids), 'units,', len(tex), 'textures,', len(S), 'sounds;', 'OK' if not bad else '\n'.join(bad)); sys.exit(1 if bad else 0)
