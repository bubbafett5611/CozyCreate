"""Tiny FTB Quests (1.20.1, 2001.x) SNBT generator with registry validation.

Chapters are Python modules that build a Chapter via the helpers here.
IDs: explicit where preserving old quests, else derived from sha1 of a stable key.
"""
import hashlib, json, os, re

# ---------- SNBT typed values ----------
class L(int):  # long
    pass
class D(float):  # double
    pass
class B(int):  # byte
    pass

def _q(s):
    # FTB Quests treats & as a format code; a literal & (before whitespace/end) must be written \&
    s = re.sub(r'(?<!\\)&(?=\s|$)', lambda m: '\\&', s)
    return '"' + s.replace('\\', '\\\\').replace('"', '\\"') + '"'

_BARE = re.compile(r'^[A-Za-z0-9_.+-]+$')

def _key(k):
    return k if _BARE.match(k) else _q(k)

def snbt(v, ind=0):
    t = '\t'
    if isinstance(v, bool):
        return 'true' if v else 'false'
    if isinstance(v, L):
        return f'{int(v)}L'
    if isinstance(v, B):
        return f'{int(v)}b'
    if isinstance(v, D):
        return f'{float(v)}d'
    if isinstance(v, int):
        return str(v)
    if isinstance(v, float):
        return f'{v}d'
    if isinstance(v, str):
        return _q(v)
    if isinstance(v, list):
        if not v:
            return '[ ]'
        inner = '\n'.join(t * (ind + 1) + snbt(x, ind + 1) for x in v)
        return '[\n' + inner + '\n' + t * ind + ']'
    if isinstance(v, dict):
        if not v:
            return '{ }'
        inner = '\n'.join(t * (ind + 1) + _key(k) + ': ' + snbt(v[k], ind + 1) for k in sorted(v))
        return '{\n' + inner + '\n' + t * ind + '}'
    raise TypeError(type(v))

def hid(*parts):
    h = hashlib.sha1('|'.join(parts).encode()).hexdigest()[:16].upper()
    if h[0] in '89ABCDEF':  # keep positive like most FTB ids; cosmetic
        h = '%X' % (int(h[0], 16) - 8) + h[1:]
    return h

def signed_long(hexid):
    v = int(hexid, 16)
    return v - (1 << 64) if v >= (1 << 63) else v

# ---------- registry validation ----------
_DUMP = None
EXTRA_DIMS = {'minecraft:overworld', 'minecraft:the_nether', 'minecraft:the_end', 'aether:the_aether',
              'jamd:mining', 'jamd:nether', 'jamd:end', 'javd:void', 'irons_spellbooks:pocket_dimension'}
ERRORS = []

def dump():
    global _DUMP
    if _DUMP is None:
        p = os.environ.get('QDUMP') or os.path.join(os.path.dirname(__file__), 'qdump.json')
        d = json.load(open(p, encoding='utf-8'))
        _DUMP = {k: set(v) for k, v in d.items() if isinstance(v, list)}
    return _DUMP

def need(kind, val, where):
    if kind == 'dimensions':
        ok = val in EXTRA_DIMS
    else:
        ok = val in dump().get(kind, set())
    if not ok:
        ERRORS.append(f'{where}: unknown {kind[:-1]} {val}')
    return val

# ---------- tasks ----------
def item(i, n=1, title=None, consume=False, nbt=None):
    return {'_t': 'item', 'item': i, 'n': n, 'title': title, 'consume': consume, 'nbt': nbt}
def tag(t, n=1, title=None, icon=None):
    return {'_t': 'tag', 'tagname': t, 'n': n, 'title': title, 'icon': icon}
def check(title, icon=None):
    return {'_t': 'checkmark', 'title': title, 'icon': icon}
def dim(d, title=None, icon=None):
    return {'_t': 'dimension', 'dim': d, 'title': title, 'icon': icon}
def kill(e, n=1, title=None, icon=None):
    return {'_t': 'kill', 'entity': e, 'n': n, 'title': title, 'icon': icon}
def struct(s, title=None, icon=None):
    return {'_t': 'structure', 'structure': s, 'title': title, 'icon': icon}
def biome(b, title=None, icon=None):
    return {'_t': 'biome', 'biome': b, 'title': title, 'icon': icon}
def adv(a, title=None, icon=None):
    return {'_t': 'advancement', 'adv': a, 'title': title, 'icon': icon}
def observe(block, title=None, icon=None):
    return {'_t': 'observation', 'block': block, 'title': title, 'icon': icon}

# ---------- rewards ----------
def r_item(i, n=1, bonus=0, nbt=None):
    return {'_r': 'item', 'item': i, 'n': n, 'bonus': bonus, 'nbt': nbt}
def r_xp(levels):
    return {'_r': 'xp_levels', 'n': levels}
def r_crate(tier):  # 'common' | 'rare' | 'epic'
    return {'_r': 'loot', 'table': tier}
def r_choice(table_key):
    return {'_r': 'choice', 'table': table_key}
def r_cmd(cmd):
    return {'_r': 'command', 'cmd': cmd}

# ---------- reward tables ----------
TABLES = {}   # key -> dict(id, title, entries, crate=None, order)

def table(key, title, entries, crate=None, loot_size=1, tid=None):
    TABLES[key] = {'id': tid or hid('table', key), 'title': title, 'entries': entries,
                   'crate': crate, 'loot_size': loot_size}

def _item_nbt(i, n, nbt):
    if nbt is None:
        return i
    return {'Count': B(n if n < 128 else 1), 'id': i, 'tag': nbt}

def table_snbt(key, order):
    t = TABLES[key]
    rews = []
    for e in t['entries']:
        if e['_r'] == 'item':
            need('items', e['item'], f'table {key}')
            d = {'item': _item_nbt(e['item'], e['n'], e.get('nbt'))}
            if e['n'] != 1:
                d['count'] = e['n']
            if e.get('w', 1) != 1:
                d['weight'] = D(e['w'])
            rews.append(d)
        elif e['_r'] == 'xp_levels':
            rews.append({'type': 'xp_levels', 'xp_levels': e['n']})
    out = {'id': t['id'], 'loot_size': t['loot_size'], 'order_index': order, 'rewards': rews, 'title': t['title']}
    if t['crate']:
        c = t['crate']
        out['loot_crate'] = {'color': c['color'], 'drops': {'boss': 0, 'monster': 0, 'passive': 0},
                             'string_id': c['string_id']}
    return out

def w(entry, weight):
    entry['w'] = weight
    return entry

# ---------- quests / chapters ----------
class Quest:
    def __init__(self, ch, key, x, y, title=None, sub=None, desc=None, tasks=(), rewards=(), deps=(),
                 icon=None, shape=None, size=None, optional=False, qid=None, tids=None, rids=None,
                 min_deps=None, hide_until_deps=False):
        self.ch, self.key, self.x, self.y = ch, key, x, y
        self.title, self.sub, self.desc = title, sub, desc
        self.tasks, self.rewards, self.deps = list(tasks), list(rewards), list(deps)
        self.icon, self.shape, self.size, self.optional = icon, shape, size, optional
        self.id = qid or hid(ch.filename, key)
        self.tids, self.rids = tids or {}, rids or {}
        self.min_deps, self.hide_until_deps = min_deps, hide_until_deps

class Chapter:
    REG = {}  # filename -> Chapter

    def __init__(self, filename, title, group, order, icon, cid=None, subtitle=None, default_shape=''):
        self.filename, self.title, self.group, self.order = filename, title, group, order
        self.icon, self.subtitle, self.default_shape = icon, subtitle, default_shape
        self.id = cid or hid('chapter', filename)
        self.quests = []
        self.links = []
        self.autofocus = None
        Chapter.REG[filename] = self

    def q(self, key, x, y, **kw):
        qq = Quest(self, key, x, y, **kw)
        if any(o.key == key for o in self.quests):
            ERRORS.append(f'{self.filename}: duplicate quest key {key}')
        self.quests.append(qq)
        return qq

    def link(self, target, x, y):  # target "chapter:key"
        self.links.append((target, x, y))

def resolve(ref, ch):
    if ':' in ref:
        cf, k = ref.split(':', 1)
    else:
        cf, k = ch.filename, ref
    c = Chapter.REG.get(cf)
    if not c:
        ERRORS.append(f'{ch.filename}: dep to unknown chapter {cf}')
        return '0000000000000000'
    for q in c.quests:
        if q.key == k:
            return q.id
    ERRORS.append(f'{ch.filename}: dep to unknown quest {ref}')
    return '0000000000000000'

def _icon(i, where):
    if i is None:
        return None
    need('items', i, where)
    return i

def task_snbt(t, qid, idx, where, tids):
    tid = tids.get(idx) or hid(qid, 'task', str(idx))
    k = t['_t']
    d = {'id': tid}
    if t.get('title'):
        d['title'] = t['title']
    if t.get('icon'):
        d['icon'] = _icon(t['icon'], where)
    if k == 'item':
        need('items', t['item'], where)
        d['type'] = 'item'
        d['item'] = _item_nbt(t['item'], 1, t['nbt'])
        if t['n'] != 1:
            d['count'] = L(t['n'])
        if t['consume']:
            d['consume_items'] = True
    elif k == 'tag':
        need('item_tags', t['tagname'], where)
        d['type'] = 'item'
        d['item'] = {'Count': B(1), 'id': 'itemfilters:tag', 'tag': {'value': t['tagname']}}
        if t['n'] != 1:
            d['count'] = L(t['n'])
    elif k == 'checkmark':
        d['type'] = 'checkmark'
    elif k == 'dimension':
        d['type'] = 'dimension'
        d['dimension'] = need('dimensions', t['dim'], where)
    elif k == 'kill':
        d['type'] = 'kill'
        d['entity'] = need('entities', t['entity'], where)
        d['value'] = L(t['n'])
    elif k == 'structure':
        d['type'] = 'structure'
        s = t['structure']
        if s.startswith('#'):
            d['structure'] = s  # structure tag; not validated
        else:
            d['structure'] = need('structures', s, where)
    elif k == 'biome':
        d['type'] = 'biome'
        b = t['biome']
        d['biome'] = b if b.startswith('#') else need('biomes', b, where)
    elif k == 'advancement':
        d['type'] = 'advancement'
        d['advancement'] = need('advancements', t['adv'], where)
        d['criterion'] = ''
    elif k == 'observation':
        need('items', t['block'], where)
        d['type'] = 'observation'
        d['observe_type'] = 0
        d['timer'] = L(0)
        d['to_observe'] = t['block']
    return d

def reward_snbt(r, qid, idx, where, rids):
    rid = rids.get(idx) or hid(qid, 'reward', str(idx))
    k = r['_r']
    d = {'id': rid}
    if k == 'item':
        need('items', r['item'], where)
        d['type'] = 'item'
        d['item'] = _item_nbt(r['item'], 1, r['nbt'])
        if r['n'] != 1:
            d['count'] = r['n']
        if r['bonus']:
            d['random_bonus'] = r['bonus']
    elif k == 'xp_levels':
        d['type'] = 'xp_levels'
        d['xp_levels'] = r['n']
    elif k in ('loot', 'choice'):
        t = TABLES.get(r['table'])
        if not t:
            ERRORS.append(f'{where}: unknown table {r["table"]}')
            return d
        d['type'] = k
        d['table_id'] = L(signed_long(t['id']))
        d['exclude_from_claim_all'] = True
    elif k == 'command':
        d['type'] = 'command'
        d['command'] = r['cmd']
        d['elevate_perms'] = True
        d['silent'] = True
    return d

def quest_snbt(q):
    where = f'{q.ch.filename}:{q.key}'
    d = {'id': q.id, 'x': D(q.x), 'y': D(q.y)}
    if q.title: d['title'] = q.title
    if q.sub: d['subtitle'] = q.sub
    if q.desc:
        d['description'] = q.desc if isinstance(q.desc, list) else [q.desc]
    if q.icon: d['icon'] = _icon(q.icon, where)
    if q.shape: d['shape'] = q.shape
    if q.size: d['size'] = D(q.size)
    if q.optional: d['optional'] = True
    if q.deps: d['dependencies'] = [resolve(x, q.ch) for x in q.deps]
    if q.min_deps: d['min_required_dependencies'] = q.min_deps
    if q.hide_until_deps: d['hide_until_deps_visible'] = True
    if not q.tasks:
        ERRORS.append(f'{where}: no tasks')
    d['tasks'] = [task_snbt(t, q.id, i, where, q.tids) for i, t in enumerate(q.tasks)]
    if q.rewards:
        d['rewards'] = [reward_snbt(r, q.id, i, where, q.rids) for i, r in enumerate(q.rewards)]
    return d

def chapter_snbt(c):
    out = {'default_hide_dependency_lines': False, 'default_quest_shape': c.default_shape,
           'filename': c.filename, 'group': c.group, 'id': c.id, 'order_index': c.order,
           'title': c.title, 'quests': [quest_snbt(q) for q in c.quests], 'quest_links': []}
    if c.icon: out['icon'] = _icon(c.icon, c.filename)
    if c.subtitle: out['subtitle'] = [c.subtitle]
    if c.autofocus: out['autofocus_id'] = resolve(c.autofocus, c)
    for i, (target, x, y) in enumerate(c.links):
        out['quest_links'].append({'id': hid(c.filename, 'link', target), 'linked_quest': resolve(target, c),
                                   'x': D(x), 'y': D(y)})
    # overlap check
    seen = {}
    for q in c.quests:
        p = (round(q.x * 2) / 2, round(q.y * 2) / 2)
        if p in seen:
            ERRORS.append(f'{c.filename}: {q.key} overlaps {seen[p]} at {p}')
        seen[p] = q.key
    return out
