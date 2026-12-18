"""python -I qfind.py <kind> <regex> [regex...]   kind: items|item_tags|entities|potions|structures|biomes|advancements|fluids"""
import json, re, sys, os
d = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'qdump.json'), encoding='utf-8'))
kind = sys.argv[1]
for pat in sys.argv[2:]:
    r = re.compile(pat)
    hits = sorted(x for x in d[kind] if r.search(x))
    print(f'## {pat} ({len(hits)})'); print('  ' + ' '.join(hits[:80]))
