"""Build Cozy Create quest book.  python -I build.py [out_quests_dir] [--check]

Default output: config/ftbquests/quests in this repo.

Writes chapters/*.snbt, reward_tables/*.snbt, chapter_groups.snbt into out dir.
data.snbt is left untouched. Aborts without writing if validation fails.
"""
import importlib.util, os, sys, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import qlib
from qlib import snbt, table, r_item, r_xp, w

GROUPS = [
    ('428A1E1F897E02E8', '{"text":"Getting Started","color":"#7FD36B"}'),
    ('5C1A3D2E9B7F4A10', '{"text":"Create","color":"#E0A84A"}'),
    ('1E6B9A0C4D2F7853', '{"text":"Magic","color":"#B07CE8"}'),
    ('2F7C0B1D5E3A8964', '{"text":"Cozy Life","color":"#F08FA0"}'),
    ('3B5C83FCB565F8F8', '{"text":"Adventure","color":"#5FB3E8"}'),
]
G = {'start': GROUPS[0][0], 'create': GROUPS[1][0], 'magic': GROUPS[2][0], 'cozy': GROUPS[3][0], 'adv': GROUPS[4][0]}
qlib.G = G

# ---- loot crates (modest) ----
table('common', 'Cozy Crate', [
    w(r_item('minecraft:iron_ingot', 8), 10), w(r_item('minecraft:copper_ingot', 16), 10),
    w(r_item('create:andesite_alloy', 16), 10), w(r_item('create:zinc_ingot', 8), 8),
    w(r_item('minecraft:coal', 16), 8), w(r_item('minecraft:gold_ingot', 4), 6),
    w(r_item('farmersdelight:rope', 16), 5), w(r_item('minecraft:bread', 8), 8),
    w(r_item('farmersdelight:rice', 8), 5), w(r_item('minecraft:experience_bottle', 4), 6),
    w(r_item('create:cogwheel', 8), 6), w(r_item('minecraft:string', 12), 5),
], crate={'string_id': 'cozy_common', 'color': 0xC8A26B})
table('rare', 'Sturdy Crate', [
    w(r_item('create:brass_ingot', 8), 10), w(r_item('minecraft:diamond', 2), 6),
    w(r_item('minecraft:gold_ingot', 12), 8), w(r_item('minecraft:ender_pearl', 4), 6),
    w(r_item('minecraft:experience_bottle', 12), 8), w(r_item('ars_nouveau:source_gem', 8), 6),
    w(r_item('botania:manasteel_ingot', 4), 5), w(r_item('minecraft:golden_carrot', 16), 8),
    w(r_item('create:electron_tube', 4), 6), w(r_item('minecraft:lapis_lazuli', 16), 6),
    w(r_item('create:sturdy_sheet', 4), 5),
], crate={'string_id': 'cozy_rare', 'color': 0x5FA8E8})
table('epic', 'Gilded Crate', [
    w(r_item('minecraft:diamond', 6), 10), w(r_item('minecraft:netherite_scrap', 2), 5),
    w(r_item('minecraft:enchanted_golden_apple', 1), 3), w(r_item('create:precision_mechanism', 4), 8),
    w(r_item('minecraft:emerald', 16), 8), w(r_item('minecraft:totem_of_undying', 1), 4),
    w(r_item('minecraft:experience_bottle', 32), 8), w(r_item('minecraft:name_tag', 3), 5),
    w(r_item('minecraft:ancient_debris', 2), 4),
], crate={'string_id': 'cozy_epic', 'color': 0xB07CE8})

CHAPTER_ORDER = [
    'welcome', 'quality_of_life',
    'create', 'create_brass', 'create_trains', 'create_power', 'create_deco',
    'ars_nouveau', 'irons_spells', 'botania', 'witchcraft',
    'kitchen', 'farm_fish', 'home', 'storage',
    'travel', 'gear',
]

def main():
    only_check = '--check' in sys.argv
    here = os.path.dirname(os.path.abspath(__file__))
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    out = args[0] if args else os.path.normpath(os.path.join(here, '..', '..', 'config', 'ftbquests', 'quests'))
    loaded = []
    for name in CHAPTER_ORDER:
        p = os.path.join(here, 'chapters', name + '.py')
        if not os.path.exists(p):
            continue
        spec = importlib.util.spec_from_file_location('ch_' + name, p)
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        loaded.append(name)
    chs = [qlib.Chapter.REG[n] for n in loaded]
    rendered = {c.filename: qlib.chapter_snbt(c) for c in chs}
    used_tables = set(qlib.TABLES)
    tables = {k: qlib.table_snbt(k, i) for i, k in enumerate(sorted(used_tables))}
    # global id uniqueness
    ids = {}
    def reg(i, where):
        if i in ids:
            qlib.ERRORS.append(f'duplicate id {i}: {where} vs {ids[i]}')
        ids[i] = where
    for c in chs:
        reg(c.id, 'chapter ' + c.filename)
        for q, qd in zip(c.quests, rendered[c.filename]['quests']):
            reg(q.id, f'{c.filename}:{q.key}')
            for t in qd['tasks']:
                reg(t['id'], f'{c.filename}:{q.key} task')
            for r in qd.get('rewards', []):
                reg(r['id'], f'{c.filename}:{q.key} reward')
    for k, t in tables.items():
        reg(t['id'], 'table ' + k)
    nq = sum(len(c.quests) for c in chs)
    print(f'chapters={len(chs)} quests={nq} tables={len(tables)}')
    for c in chs:
        print(f'  {c.filename}: {len(c.quests)}')
    if qlib.ERRORS:
        print('ERRORS:')
        for e in qlib.ERRORS:
            print('  ' + e)
        sys.exit(1)
    if only_check:
        return
    os.makedirs(os.path.join(out, 'chapters'), exist_ok=True)
    os.makedirs(os.path.join(out, 'reward_tables'), exist_ok=True)
    # remove chapter files we no longer generate (only within chapters/)
    keep = {f'{c.filename}.snbt' for c in chs}
    for f in glob.glob(os.path.join(out, 'chapters', '*.snbt')):
        if os.path.basename(f) not in keep and os.environ.get('QPRUNE') == '1':
            os.remove(f)
            print('removed', f)
    for f in glob.glob(os.path.join(out, 'reward_tables', '*.snbt')):
        os.remove(f)
    for c in chs:
        with open(os.path.join(out, 'chapters', c.filename + '.snbt'), 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(snbt(rendered[c.filename]) + '\n')
    for k, t in tables.items():
        with open(os.path.join(out, 'reward_tables', t['id'] + '.snbt'), 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(snbt(t) + '\n')
    groups = {'chapter_groups': [{'id': i, 'title': t} for i, t in GROUPS]}
    with open(os.path.join(out, 'chapter_groups.snbt'), 'w', encoding='utf-8', newline='\n') as fh:
        fh.write(snbt(groups) + '\n')
    print('written to', out)

if __name__ == '__main__':
    main()
