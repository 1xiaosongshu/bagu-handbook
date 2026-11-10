#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""频次比对引擎：把 raw/*.jsonl 的采集记录归一化成"考点-来源"矩阵，
产出可机器复现的高频榜与开发/算法重合榜。所有数字来自 URL 去重计数，不来自任何主观判断。"""
import json, os, re, glob, csv, difflib, collections, hashlib

ROOT = r'C:\Users\13831\Desktop\八股'
RAW  = os.path.join(ROOT, 'raw')
ANA  = os.path.join(ROOT, 'analysis')
os.makedirs(ANA, exist_ok=True)

# ---------- 1. 解析 taxonomy，得到 module 枚举与规范 topic 词表 ----------
def parse_taxonomy():
    txt = open(os.path.join(RAW, '_taxonomy.md'), encoding='utf-8').read()
    topics, cur = collections.OrderedDict(), None
    for line in txt.splitlines():
        s = line.strip()
        m = re.match(r'^###\s+([A-Z][A-Z0-9_]*)\b', s)
        if m:
            cur = m.group(1); topics[cur] = []; continue
        if s.startswith('#'):
            continue
        if cur and s:
            for t in re.split(r'[,\n]', s):
                t = t.strip(' ·-')
                if t and len(t) < 40:
                    topics[cur].append(t)
    mods = {}
    for line in txt.splitlines():
        m = re.match(r'^-\s+([A-Z][A-Z0-9_]*)\s+(\S.*)$', line.strip())
        if m and m.group(1) not in mods:
            mods[m.group(1)] = m.group(2).strip()
    return topics, mods

TOPICS, MODNAME = parse_taxonomy()
MODULES = set(TOPICS) | set(MODNAME)
MOD_BY_CN = {}
for k, v in MODNAME.items():
    for part in re.split(r'[/()（）\s]+', v):
        if len(part) >= 2:
            MOD_BY_CN[part] = k

def clean_esc(s):
    return str(s).replace('\\u007b', '{').replace('\\u007d', '}').replace('\u007b', '{').replace('\u007d', '}')

def norm_text(s):
    s = clean_esc((s or '')).strip().lower()
    s = re.sub(r'[\s\u3000]+', '', s)
    s = re.sub(r'[_“”"\'’‘:：;；、,，.。·/\\|\-—+＋*＊?？!！<>《》\[\]（）\(\)]', '', s)
    return s

TAX_EXACT, TAX_SIG, TAX_ALL = {}, {}, []
for mod, lst in TOPICS.items():
    for t in lst:
        n = norm_text(t)
        TAX_EXACT.setdefault(n, (mod, t))
        SIG = ''.join(sorted(set(n)))
        TAX_SIG.setdefault(SIG, (mod, t))
        TAX_ALL.append(n)

def canon_topic(module, topic, topic_new):
    t = clean_esc((topic or '')).strip()
    if not t or t.upper() == 'OTHER':
        t = clean_esc((topic_new or '')).strip()
    if not t:
        return '__NONE__', 'no-topic'
    n = norm_text(t)
    hit = TAX_EXACT.get(n) or TAX_EXACT.get(n, None)
    if not hit:
        hit = TAX_SIG.get(''.join(sorted(set(n))))
    if not hit:
        cands = difflib.get_close_matches(n, TAX_ALL, n=3, cutoff=0.70)
        if cands:
            hit = TAX_EXACT.get(cands[0])
    if hit:
        return clean_esc(hit[1]), 'tax'
    return clean_esc(t), 'own'

# ---------- 2. URL 归一化 ----------
def norm_url(u):
    s = (u or '').strip().lower()
    if not s:
        return ''
    s = re.sub(r'^\s*(https?|ftp)://', '', s)
    s = re.sub(r'^www\.', '', s)
    s = s.replace('m.blog.csdn.net', 'blog.csdn.net').replace('m.nowcoder.com', 'nowcoder.com')
    s = s.replace('blog.nowcoder.net/n/', 'nowcoder.com/discuss/')
    s = s.replace('zhuanlan.zhihu.com', 'zhihu.com')
    s = s.split('?')[0].split('#')[0]
    s = re.sub(r'/+$', '', s)
    s = re.sub(r'\.html$', '', s)
    return s

# ---------- 3. 读取记录 ----------
# ENRICH_* 是"答案深化"层（权威题库/整合详解），只用于正文答案，不参与频次计数，避免污染"考点-来源"口径
ALL_FILES = sorted(glob.glob(os.path.join(RAW, '*.jsonl')))
FILES = [f for f in ALL_FILES if not os.path.basename(f).startswith('ENRICH_')]
ENRICH_FILES = [os.path.basename(f) for f in ALL_FILES if os.path.basename(f).startswith('ENRICH_')]
recs, errors, per_file = [], [], collections.OrderedDict()
REQ = ['q', 'module', 'topic', 'track', 'sub', 'platform', 'url', 'answer']
TRACKS = {'dev', 'algo', 'both'}
for f in FILES:
    base = os.path.basename(f)[:-6]
    st = collections.Counter()
    for i, line in enumerate(open(f, encoding='utf-8'), 1):
        if not line.strip():
            continue
        try:
            r = json.loads(line)
        except Exception as e:
            errors.append([base, i, 'json_parse', str(e)[:120]]); st['bad_json'] += 1; continue
        st['records'] += 1
        miss = [k for k in REQ if not str(r.get(k, '') or '').strip()]
        if miss:
            errors.append([base, i, 'missing:' + ','.join(miss), str(r.get('q', ''))[:60]]); st['missing'] += 1
        tr = str(r.get('track', '')).strip()
        if tr not in TRACKS:
            errors.append([base, i, 'bad_track:' + tr, str(r.get('q', ''))[:60]]); st['bad_track'] += 1
        mod = str(r.get('module', '')).strip().upper()
        if mod not in MODULES:
            mod2 = MOD_BY_CN.get(norm_text(str(r.get('module', ''))))
            if mod2:
                mod = mod2
            else:
                errors.append([base, i, 'bad_module:' + mod, str(r.get('q', ''))[:60]]); st['bad_module'] += 1
        r['_file'], r['_line'], r['_module'] = base, i, mod
        r['_topic'], r['_tmatch'] = canon_topic(mod, r.get('topic', ''), r.get('topic_new', ''))
        r['_url'] = norm_url(r.get('url', ''))
        r['_track'] = tr
        recs.append(r)
    per_file[base] = dict(st)

# ---------- 4. 考点聚合 ----------
def newkey():
    return {'urls': set(), 'urls_dev': set(), 'urls_algo': set(), 'urls_both': set(),
            'durls': {},
            'files': set(), 'files_dev': set(), 'files_algo': set(), 'recs': 0, 'high': 0, 'mid': 0,
            'qs': [], 'answers': [], 'subs': set(), 'cos': set(), 'plats': set(), 'dates': set(),
            'why': [], 'levels': set(), 'tmatch': collections.Counter()}

agg = collections.defaultdict(newkey)
for r in recs:
    k = (r['_module'], r['_topic'])
    if r['_topic'] == '__NONE__':
        continue
    a = agg[k]
    a['recs'] += 1; a['files'].add(r['_file']); a['tmatch'][r['_tmatch']] += 1
    u = r['_url']
    if u:
        a['urls'].add(u)
        orig = str(r.get('url', '')).strip()
        cur = a['durls'].get(u, '')
        if orig and (not cur or (not cur.lower().startswith('http') and orig.lower().startswith('http'))):
            a['durls'][u] = orig
        if r['_track'] == 'dev': a['urls_dev'].add(u)
        elif r['_track'] == 'algo': a['urls_algo'].add(u)
        elif r['_track'] == 'both': a['urls_both'].add(u)
    if r['_track'] == 'dev': a['files_dev'].add(r['_file'])
    if r['_track'] == 'algo': a['files_algo'].add(r['_file'])
    if r['_track'] in ('dev', 'both'): a.setdefault('dev_files', set()).add(r['_file'])
    fs = str(r.get('freq_signal', '')).strip()
    if fs == 'high': a['high'] += 1
    elif fs == 'mid': a['mid'] += 1
    q = str(r.get('q', '')).strip()
    if q and len(a['qs']) < 40 and q not in a['qs']: a['qs'].append(q)
    ans = str(r.get('answer', '')).strip()
    if ans and len(a['answers']) < 60: a['answers'].append(ans)
    a['subs'].add(str(r.get('sub', '')).strip())
    co = str(r.get('asker_company', '')).strip()
    if co: a['cos'].add(co)
    a['plats'].add(str(r.get('platform', '')).strip())
    if r.get('date'): a['dates'].add(str(r['date']))
    if r.get('why_common'): a['why'].append(str(r['why_common']))
    a['levels'].add(str(r.get('level', '')).strip())

rows = []
for (mod, topic), a in agg.items():
    n_dev = len(a['urls_dev'] | a['urls_both']); n_algo = len(a['urls_algo'] | a['urls_both'])
    total = len(a['urls']) or len(a['files'])
    independent = bool((a['urls_dev'] and a['urls_algo']) or a['urls_both'])
    both_labeled = bool(a['urls_both'] or (a['files_dev'] & a['files_algo']))
    rows.append({
        'module': mod, 'module_cn': MODNAME.get(mod, mod), 'topic': topic,
        'total_src': total, 'dev_src': n_dev, 'algo_src': n_algo,
        'src_dev_only': len(a['urls_dev']), 'src_algo_only': len(a['urls_algo']), 'src_both_label': len(a['urls_both']),
        'overlap_min': min(n_dev, n_algo), 'overlap_strong': int(independent and n_dev and n_algo),
        'both_track_evidence': int(both_labeled),
        'files': len(a['files']), 'recs': a['recs'], 'high': a['high'], 'mid': a['mid'],
        'platforms': '|'.join(sorted(x for x in a['plats'] if x)),
        'subs': '|'.join(sorted(x for x in a['subs'] if x))[:180],
        'companies': '|'.join(sorted(a['cos']))[:200],
        'tax_matched': a['tmatch'].get('tax', 0), 'own_name': a['tmatch'].get('own', 0),
        'why_n': len(a['why']),
    })
    agg[(mod, topic)]['_row'] = rows[-1]

rows.sort(key=lambda x: (-x['total_src'], -x['overlap_min'], -x['high'], x['module'], x['topic']))

# ---------- 5. 输出 ----------
with open(os.path.join(ANA, 'topics_all.csv'), 'w', newline='', encoding='utf-8-sig') as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)

overlap = [r for r in rows if r['dev_src'] and r['algo_src']]
overlap.sort(key=lambda x: (-(x['dev_src'] + x['algo_src']), -x['overlap_strong'], -x['total_src']))

def dump_topics(sel, limit=None):
    out = []
    for r in sel[:limit] if limit else sel:
        a = agg[(r['module'], r['topic'])]
        out.append({**r,
                    'q_variants': a['qs'][:12],
                    'answers': sorted(a['answers'], key=len, reverse=True)[:3],
                    'urls_sample': [a['durls'].get(x, x) for x in sorted(list(a['urls']))[:8]],
                    'files': sorted(a['files']), 'why': a['why'][:3]})
    return out

bundle = {
    'generated_from': [os.path.basename(f) for f in FILES],
    'enrich_files': ENRICH_FILES,
    'n_enrich': sum(1 for f in ALL_FILES if os.path.basename(f).startswith('ENRICH_')
                    for _ in open(f, encoding='utf-8')),
    'n_records': len(recs), 'n_errors': len(errors),
    'n_topics': len(rows), 'n_urls': len({r['_url'] for r in recs if r['_url']}),
    'overlap_topics': dump_topics(overlap),
    'overlap_count': len(overlap),
    'all_topics': dump_topics(rows),
    'dev_top': dump_topics(sorted(rows, key=lambda x: (-x['dev_src'], -x['total_src'])), 260),
    'algo_top': dump_topics(sorted(rows, key=lambda x: (-x['algo_src'], -x['total_src'])), 260),
    'by_module': {},
    'per_file': per_file,
    'errors_sample': errors[:120],
    'error_by_kind': dict(collections.Counter(e[2].split(':')[0] for e in errors)),
}
for mod in sorted({r['module'] for r in rows}):
    sub = [r for r in rows if r['module'] == mod]
    dsrc = set(); asrc = set()
    for r in sub:
        dsrc |= (agg[(mod, r['topic'])]['urls_dev'] | agg[(mod, r['topic'])]['urls_both'])
        asrc |= (agg[(mod, r['topic'])]['urls_algo'] | agg[(mod, r['topic'])]['urls_both'])
    bundle['by_module'][mod] = {'cn': MODNAME.get(mod, mod), 'n_topics': len(sub),
                                'dev_sources': len(dsrc), 'algo_sources': len(asrc),
                                'shared_sources': len(dsrc & asrc),
                                'recs': sum(r['recs'] for r in sub),
                                'top': dump_topics(sorted(sub, key=lambda x: (-x['total_src'],)), 40)}

with open(os.path.join(ANA, 'corpus.json'), 'w', encoding='utf-8') as fh:
    json.dump(bundle, fh, ensure_ascii=False, indent=1)

# 人读版比对报告
L = []
L.append('# 频次比对报告（机器生成，可复现）\n')
L.append(f'- 生成时间: {__import__("time").strftime("%Y-%m-%d %H:%M")}')
L.append(f'- 数据文件: {len(FILES)} 个 jsonl')
L.append(f'- 记录总数: {len(recs)}  去重后来源URL数: {bundle["n_urls"]}  归一化考点数: {len(rows)}  校验异常: {len(errors)}')
L.append(f'- 开发侧与算法侧**同时出现**的考点数: {len(overlap)}\n')
L.append('## 口径说明')
L.append('- `total_src` = 出现该考点的**去重来源URL数**（同一URL多题不重复计权）')
L.append('- `dev_src` / `algo_src` = 该考点在"开发侧记录(track=dev/both)" / "算法侧记录(track=algo/both)"里各覆盖多少去重来源')
L.append('- `overlap_strong=1` = 既有独立开发来源、又有独立算法来源（双证重合，不是主观判断）')
L.append('- 归一化方法：taxonomy 规范名精确匹配 → 字符集签名匹配 → difflib 模糊匹配(0.70)，未命中则保留代理自报名并计入 own_name 计数\n')
L.append('## 一、开发×算法 重合考点榜（按两侧来源合计排序）')
L.append('| # | module | 考点 | 总来源 | dev来源 | algo来源 | 双证 | 记录数 | 标高频次 | 涉及平台 |')
L.append('|---|---|---|---|---|---|---|---|---|---|')
for i, r in enumerate(overlap[:120], 1):
    L.append(f"| {i} | {r['module']} | {r['topic']} | {r['total_src']} | {r['dev_src']} | {r['algo_src']} | {'★' if r['overlap_strong'] else ''} | {r['recs']} | {r['high']} | {r['platforms'][:40]} |")
L.append('\n## 二、module 级别的重合度（该模块所有考点在两侧的渗透面）')
L.append('| module | 中文名 | 考点数 | 开发侧来源数 | 算法侧来源数 | 两侧共用来源数 | 记录数 |')
L.append('|---|---|---|---|---|---|---|')
for mod, v in sorted(bundle['by_module'].items(), key=lambda x: -x[1]['recs']):
    L.append(f"| {mod} | {v['cn']} | {v['n_topics']} | {v['dev_sources']} | {v['algo_sources']} | {v['shared_sources']} | {v['recs']} |")
L.append('\n## 三、开发岗最高频考点榜 top120')
for i, r in enumerate(sorted(rows, key=lambda x: (-x['dev_src'], -x['total_src']))[:120], 1):
    L.append(f"{i}. [{r['module']}] {r['topic']} — dev来源{r['dev_src']} 总来源{r['total_src']} 记录{r['recs']} 高频标注{r['high']}")
L.append('\n## 四、算法岗最高频考点榜 top120')
for i, r in enumerate(sorted(rows, key=lambda x: (-x['algo_src'], -x['total_src']))[:120], 1):
    L.append(f"{i}. [{r['module']}] {r['topic']} — algo来源{r['algo_src']} 总来源{r['total_src']} 记录{r['recs']} 高频标注{r['high']}")
L.append('\n## 五、各采集文件质量')
for base, st in per_file.items():
    L.append(f"- {base}: 记录{st.get('records',0)} 缺字段{st.get('missing',0)} 坏JSON{st.get('bad_json',0)} 坏module{st.get('bad_module',0)} 坏track{st.get('bad_track',0)}")
open(os.path.join(ANA, 'report.md'), 'w', encoding='utf-8').write('\n'.join(L))

print('FILES=%d RECORDS=%d URLS=%d TOPICS=%d OVERLAP=%d ERRORS=%d' % (
    len(FILES), len(recs), bundle['n_urls'], len(rows), len(overlap), len(errors)))
print('error kinds:', bundle['error_by_kind'])
print('overlap top20:')
for r in overlap[:20]:
    print('  %-11s %-22s dev=%-3d algo=%-3d total=%-3d strong=%d' % (
        r['module'], r['topic'], r['dev_src'], r['algo_src'], r['total_src'], r['overlap_strong']))
print('report ->', os.path.join(ANA, 'report.md'), 'corpus ->', os.path.join(ANA, 'corpus.json'))
