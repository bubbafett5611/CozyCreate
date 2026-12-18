"""python -I qlang.py <jar-name-substring> [key-regex] : print tooltip/summary lines from a mod jar's en_us lang.

Looks in the folder(s) in QUEST_JARS (separated by ; on Windows), else in any CurseForge "Cozy Create - *" instance."""
import json, re, sys, zipfile, os, glob
sys.stdout.reconfigure(encoding="utf-8")
JARS = (os.environ['QUEST_JARS'].split(os.pathsep) if os.environ.get('QUEST_JARS') else
        sorted(glob.glob(os.path.expanduser('~/curseforge/minecraft/Instances/Cozy Create - */mods'))))
pat = sys.argv[1].lower()
kre = re.compile(sys.argv[2] if len(sys.argv) > 2 else r'tooltip|summary|desc|ponder.*text|guide')
jar = None
for d in JARS:
    for f in sorted(glob.glob(os.path.join(d, '*.jar'))):
        if pat in os.path.basename(f).lower():
            jar = f; break
    if jar: break
if not jar:
    sys.exit(f'no jar matching {pat!r} in: {JARS}')
z = zipfile.ZipFile(jar)
for n in z.namelist():
    if n.endswith('lang/en_us.json'):
        try:
            data = json.loads(z.read(n).decode('utf-8', 'replace'))
        except Exception as e:
            print('bad json', n, e); continue
        for k, v in data.items():
            if kre.search(k):
                print(f'{k} = {v}'[:300])
