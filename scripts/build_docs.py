#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""由 analysis/corpus.json + raw/*.jsonl 生成 5 份 Word 学习文档。
所有频次数字均来自 analyze.py 的去重 URL 统计，正文只做人话组织，不做主观加权。"""
import json, os, re, glob, collections, datetime
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

ROOT = r'C:\Users\13831\Desktop\八股'
ANA, RAW, DOCS = os.path.join(ROOT, 'analysis'), os.path.join(ROOT, 'raw'), os.path.join(ROOT, 'docs')
os.makedirs(DOCS, exist_ok=True)
TODAY = '2026-10-14'
# 先复用 analyze.py 的同一套归一化函数并重跑统计，再读取 corpus.json（保证文档数字与 CSV 同源同批）
import runpy
_AZ = runpy.run_path(os.path.join(ROOT, 'scripts', 'analyze.py'))
canon_topic, norm_url, MODNAME_AZ = _AZ['canon_topic'], _AZ['norm_url'], _AZ['MODNAME']
B = json.load(open(os.path.join(ANA, 'corpus.json'), encoding='utf-8'))

# ---------------- 原始记录（供方向画像/独占分析用） ----------------
RECS, ENRICH = [], {}
for f in sorted(glob.glob(os.path.join(RAW, '*.jsonl'))):
    base = os.path.basename(f)[:-6]
    for line in open(f, encoding='utf-8'):
        if not line.strip():
            continue
        r = json.loads(line)
        r['_file'] = base
        r['_module'] = str(r.get('module', '')).upper()
        r['_topic'], _unused = canon_topic(r['_module'], r.get('topic', ''), r.get('topic_new', ''))
        r['_url'] = norm_url(r.get('url', ''))
        if base.startswith('ENRICH_'):
            # 答案深化层：按 (module, topic) 建索引，不参与频次统计
            k = (r['_module'], r['_topic'])
            prev = ENRICH.get(k)
            if prev is None or len(r.get('answer', '')) > len(prev.get('answer', '')):
                ENRICH[k] = r
            continue
        RECS.append(r)

TOPICIDX = {(t['module'], t['topic']): t for t in B['all_topics']}

# ---------------- Word 基础样式 ----------------
def new_doc():
    d = Document()
    s = d.sections[0]
    s.page_width, s.page_height = Cm(21.0), Cm(29.7)
    s.left_margin = s.right_margin = Cm(2.0)
    s.top_margin = s.bottom_margin = Cm(2.0)
    for name, size, bold in [('Normal', 10.5, False), ('Title', 20, True), ('Heading 1', 15, True),
                             ('Heading 2', 12.5, True), ('Heading 3', 11, True), ('Heading 4', 10.5, True)]:
        st = d.styles[name]
        st.font.name = '微软雅黑'
        st.font.size = Pt(size)
        st.font.bold = bold
        st.font.color.rgb = RGBColor(0x20, 0x20, 0x20)
        rpr = st.element.get_or_add_rPr()
        rf = rpr.find(qn('w:rFonts'))
        if rf is None:
            rf = OxmlElement('w:rFonts'); rpr.append(rf)
        for a in ('w:eastAsia', 'w:ascii', 'w:hAnsi'):
            rf.set(qn(a), '微软雅黑')
    d.styles['Normal'].paragraph_format.line_spacing = 1.25
    d.styles['Normal'].paragraph_format.space_after = Pt(2)
    add_footer(d)
    return d

def add_footer(d):
    p = d.sections[0].footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run()
    for instr in ('begin', 'PAGE', 'end'):
        el = OxmlElement('w:fldChar') if instr in ('begin', 'end') else OxmlElement('w:instrText')
        if instr in ('begin', 'end'):
            el.set(qn('w:fldCharType'), instr)
        else:
            el.set(qn('xml:space'), 'preserve'); el.text = ' PAGE '
        r._r.append(el)
    p.add_run('　·　八股频次比对学习文档　·　').font.size = Pt(8)

def flat(s):
    if s is None:
        return ''
    return re.sub(r'\s*\n\s*', '；', str(s)).strip('； ')

def H(d, txt, lvl=1):
    p = d.add_heading(txt, lvl)
    if lvl == 1:
        p.paragraph_format.page_break_before = True
    return p

def P(d, txt, size=10.5, bold=False, color=None, italic=False, indent=0, style=None):
    p = d.add_paragraph(style=style)
    if indent:
        p.paragraph_format.left_indent = Cm(indent)
    r = p.add_run(txt)
    r.font.size = Pt(size); r.bold = bold; r.italic = italic
    if color:
        r.font.color.rgb = RGBColor(*color)
    return p

def KV(d, label, txt, size=10.5, indent=0.3, color=None):
    p = d.add_paragraph(); p.paragraph_format.left_indent = Cm(indent)
    p.paragraph_format.space_after = Pt(1)
    r = p.add_run(label); r.bold = True; r.font.size = Pt(size)
    if color: r.font.color.rgb = RGBColor(*color)
    r2 = p.add_run(flat(txt)); r2.font.size = Pt(size)
    return p

def TBL(d, headers, rows, size=9, widths=None, align=None):
    t = d.add_table(rows=1, cols=len(headers))
    t.style = 'Table Grid'
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    trPr = t.rows[0]._tr.get_or_add_trPr()
    th = OxmlElement('w:tblHeader'); th.set(qn('w:val'), 'true'); trPr.append(th)
    for i, h in enumerate(headers):
        c = t.rows[0].cells[i]; c.text = ''
        r = c.paragraphs[0].add_run(str(h)); r.bold = True; r.font.size = Pt(size)
        shd = OxmlElement('w:shd'); shd.set(qn('w:fill'), 'DDEBF7'); c._tc.get_or_add_tcPr().append(shd)
    for row in rows:
        cells = t.add_row().cells
        for i, v in enumerate(row):
            cells[i].text = ''
            r = cells[i].paragraphs[0].add_run(flat(v))
            r.font.size = Pt(size)
            if align == 'c':
                cells[i].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
    if widths:
        for i, w in enumerate(widths):
            for row in t.rows:
                row.cells[i].width = Cm(w)
    return t

def shade(cell, hexcolor):
    shd = OxmlElement('w:shd'); shd.set(qn('w:fill'), hexcolor)
    cell._tc.get_or_add_tcPr().append(shd)

# ---------------- 通用数据口径 ----------------
def tier_of(t):
    m = min(t['dev_src'], t['algo_src'])
    if not (t['dev_src'] and t['algo_src']):
        return None
    if m >= 4 and t['total_src'] >= 8: return 'S'
    if m >= 2 and t['total_src'] >= 4: return 'A'
    return 'B'

def best_answers(t, n=2):
    ans = [a.strip() for a in t.get('answers', []) if a and len(a.strip()) >= 8]
    seen, out = set(), []
    for a in sorted(ans, key=lambda x: (len(x) + (25 if not x.startswith('补') else 0)), reverse=True):
        k = re.sub(r'\W', '', a)[:24]
        if k in seen: continue
        seen.add(k); out.append(a)
        if len(out) >= n: break
    return out

def variants(t, n=5):
    qs = []
    for q in t.get('q_variants', []):
        q = q.strip()
        if q and re.sub(r'\W', '', q)[:20] not in {re.sub(r'\W', '', x)[:20] for x in qs}:
            qs.append(q)
        if len(qs) >= n: break
    return qs

def ev_line(t):
    plats = [x for x in t['platforms'].split('|') if x]
    cos = [x for x in t['companies'].split('|') if x][:8]
    files = ','.join(t.get('files', [])[:4])
    s = '证据：平台 %s ｜ 文件 %s' % ('、'.join(plats[:6]) or '-', files)
    if cos: s += ' ｜ 公司 ' + '、'.join(cos)
    return s, [u for u in t.get('urls_sample', [])[:3]]

def tier_label(t):
    tr = tier_of(t)
    if tr: return tr + '级重合'
    if t['dev_src'] and not t['algo_src']: return '仅开发侧'
    if t['algo_src'] and not t['dev_src']: return '仅算法侧'
    return '单边'

def topic_block(d, i, t, show_ev=True):
    head = '□ %d. %s　[%s｜%d 个来源：开发 %d / 算法 %d｜%d 条记录｜来源自标高频 %d 次]' % (
        i, t['topic'], tier_label(t), t['total_src'], t['dev_src'], t['algo_src'], t['recs'], t['high'])
    p = d.add_paragraph(); p.paragraph_format.space_before = Pt(6); p.paragraph_format.space_after = Pt(1)
    r = p.add_run(head); r.bold = True; r.font.size = Pt(11)
    r.font.color.rgb = RGBColor(0x1F, 0x4E, 0x79)
    vs = variants(t)
    if vs:
        KV(d, '常见问法：', '；'.join(vs), size=10)
    e = ENRICH.get((t['module'], t['topic']))
    if e:
        KV(d, '★完整详解：', str(e.get('answer', ''))[:2600], size=10)
    for j, a in enumerate(best_answers(t, 1 if e else 2)):
        KV(d, '其他来源要点：' if e and j == 0 else ('答题要点：' if j == 0 else '要点补充：'), a[:1400], size=10)
    if e:
        KV(d, '详解出处：', '%s ｜ %s' % (str(e.get('source', ''))[:80], str(e.get('url', ''))[:110]),
           size=8.5, color=(0x0B, 0x5D, 0x2F))
    if t.get('why'):
        KV(d, '两岗同问原话：', str(t['why'][0])[:300], size=9, color=(0x7B, 0x3F, 0x00))
    if show_ev:
        meta, urls = ev_line(t)
        KV(d, '', meta, size=8.5, color=(0x59, 0x59, 0x59))
        for u in urls:
            P(d, u, size=8.5, indent=0.6, color=(0x1F, 0x4E, 0x79))

def overlap_sorted():
    ov = list(B['overlap_topics'])
    order = {'S': 0, 'A': 1, 'B': 2}
    ov.sort(key=lambda t: (order.get(tier_of(t), 3), -(min(t['dev_src'], t['algo_src'])), -t['total_src']))
    return ov

MOD_CN = {m: v['cn'] for m, v in B['by_module'].items()}
FILE_DIR = {
 'DEV_JAVA': 'Java 后端', 'DEV_CPP': 'C++ 后端 / 高性能', 'DEV_GO': 'Go 后端 / 云原生',
 'DEV_MIDDLEWARE': '中间件 / 分布式 / 基础架构', 'DEV_SERVER': '服务器开发 / 游戏服务器',
 'DEV_DRIVER': '驱动 / 内核 / 嵌入式', 'DEV_NOWCODER_2026': '2026 秋招跨方向真实面经',
 'DEV_GITHUB_REPOS': 'GitHub 开源题库共识',
 'ALGO_ML': '机器学习 / 数据挖掘 / 风控', 'ALGO_DL': '深度学习通用底座',
 'ALGO_RECSYS': '搜索 / 广告 / 推荐', 'ALGO_POSTTRAIN': '大模型后训练与预训练',
 'ALGO_LLM_POST': '大模型后训练与预训练(补采)', 'ALGO_INFRA_RAG': 'AI Infra / 推理部署 / RAG / Agent',
 'ALGO_LLM_INFRA': 'AI Infra 与 RAG(补采)', 'ALGO_CV_MM': 'CV / 多模态 / 语音 / 强化学习',
 'ALGO_EXPERIENCE_2026': '算法岗 2025-2026 真实面经', 'HANDCODE_MATH': '手撕代码 / 数学 / 智力题',
 'CHANNEL_SOCIAL': '知乎·小红书·脉脉·B站·英文社区', 'CHANNEL_XHS': '小红书（浏览器实读+镜像）',
 'CHANNEL_ZHIHU': '知乎（浏览器实读）'}

def file_topics(fl, key='recs', limit=None):
    """某采集文件内的考点排行（按该文件记录数 + 该考点全局来源数）"""
    cnt = collections.Counter()
    for r in RECS:
        if r['_file'] == fl:
            k = (str(r.get('module', '')).upper(), r.get('_topic') or '')
            if not k[1] or k[1] == '__NONE__':
                topic = (r.get('topic') or r.get('topic_new') or '').strip()
                k = (k[0], topic)
            cnt[k] += 1
    rows = []
    for (mod, topic), c in cnt.items():
        t = TOPICIDX.get((mod, topic))
        rows.append({'module': mod, 'topic': topic, 'recs_local': c,
                     'total_src': t['total_src'] if t else 0,
                     'dev_src': t['dev_src'] if t else 0,
                     'algo_src': t['algo_src'] if t else 0,
                     'high': t['high'] if t else 0, 'detail': t})
    rows.sort(key=lambda x: (-x['recs_local'], -x['total_src']))
    return rows[:limit] if limit else rows

# ================= DOC 1 重合必背 =================
def doc1():
    d = new_doc()
    d.add_heading('开发与算法都要会：八股重合高频清单（频次比对版）', 0)
    P(d, '双九计算机 · 岗位未定期的通用八股备考主文档', size=11, bold=True)
    P(d, '生成日期 %s ｜ 数据来源 %d 份采集文件、%d 条去重来源URL、%d 条记录、%d 个归一化考点' % (
        TODAY, len(B['generated_from']), B['n_urls'], B['n_records'], B['n_topics']), size=9.5, color=(0x59, 0x59, 0x59))
    ov = overlap_sorted()
    nS = sum(1 for t in ov if tier_of(t) == 'S'); nA = sum(1 for t in ov if tier_of(t) == 'A')
    nB = len(ov) - nS - nA

    H(d, '读前三分钟：这份清单怎么来的，怎么用它', 1)
    P(d, '一、它不是"我觉得重要"。把 %d 条记录按"考点—来源URL"建矩阵后，一个考点只要同时满足：在开发侧记录里出现过、在算法侧记录里出现过，就进入重合榜。全库共 %d 个考点满足，分三档：' % (B['n_records'], len(ov)), size=10.5)
    TBL(d, ['档位', '判据（全部为计数，不含主观权重）', '考点数', '建议用法'],
        [['S 级', '开发侧≥4个来源 且 算法侧≥4个来源 且 合计≥8个来源', nS, '第一批全部背熟，两岗通用，不会白背'],
         ['A 级', '开发侧≥2 且 算法侧≥2 且 合计≥4', nA, '第二批，按模块顺序吃透'],
         ['B 级', '两侧都出现过但来源较少（含同一面经同时问两岗）', nB, '面试前 2 周扫一遍要点即可'],
         ], size=9.5, widths=[1.6, 7.6, 1.4, 5.4])
    P(d, '二、口径：`来源` = 去重后的独立 URL（同一篇文章里出现 30 次也只算 1 个来源，防止单篇灌水）；`开发侧/算法侧` = 该条记录标注的岗位归属（track）；`被标注高频` = 来源自己写明"必考/高频/超高频/年年考"的次数。', size=9.5)
    P(d, '三、答题要点由采集代理按来源原文压缩，前面带"补:"的是来源只给题不给答案时补写的通用要点，务必自己再验证一遍。带"两岗同问原话"的条目是面经里同时出现两类岗位提问的直接证据。', size=9.5)
    P(d, '四、每个条目前面的 □ 用来打勾。S+A 级共 %d 题就是你现在不管将来选开发还是算法都不会浪费的准备量。' % (nS + nA), size=10.5, bold=True)

    H(d, '重合度全景：模块级渗透（先看这张表再决定投入）', 1)
    P(d, '下表统计"这个模块的所有考点分别被多少个开发侧来源、多少个算法侧来源提到"。两侧都高的模块=必须现在就开始背；只有一侧高的模块=等方向定了再攻。', size=10)
    rows = []
    for m, v in sorted(B['by_module'].items(), key=lambda x: -min(x[1]['dev_sources'], x[1]['algo_sources'])):
        rows.append([m, v['cn'], v['n_topics'], v['dev_sources'], v['algo_sources'],
                     min(v['dev_sources'], v['algo_sources']),
                     '两侧通用' if min(v['dev_sources'], v['algo_sources']) >= 15 else
                     ('开发侧为主' if v['dev_sources'] > v['algo_sources'] * 3 else
                      ('算法侧为主' if v['algo_sources'] > v['dev_sources'] * 3 else '部分重合'))])
    TBL(d, ['模块', '名称', '考点数', '开发侧来源', '算法侧来源', '较小值', '判定'], rows, size=8.5,
        widths=[2.0, 4.0, 1.3, 1.8, 1.8, 1.3, 2.2], align='c')

    MOD_ORDER = ['DSALGO', 'MATH', 'QUIZ', 'NET', 'OS', 'DB_MYSQL', 'DB_REDIS', 'LINUX', 'LANG_PY', 'LANG_CPP',
                 'LANG_JAVA', 'LANG_GO', 'DESIGN', 'DL', 'ML', 'NLP_LLM', 'AIENGINEER', 'PERF', 'POSTTRAIN',
                 'PRETRAIN', 'RECSYS', 'CV', 'RL', 'SPEECH', 'DIST', 'SCENE', 'MQ', 'BIGDATA', 'DB_OTHER', 'SEC',
                 'GAME_SERVER', 'DRIVER', 'HR', 'LANG_PY', 'OTHER']
    for lvl in ['S', 'A', 'B']:
        H(d, '%s 级重合考点（%s）' % (lvl, {'S': '铁打通用底座，第一批', 'A': '强重合，第二批', 'B': '两侧都问过，考前速览'}[lvl]), 1)
        sel = [t for t in ov if tier_of(t) == lvl]
        bym = collections.defaultdict(list)
        for t in sel: bym[t['module']].append(t)
        P(d, '本档共 %d 个考点，分布在 %d 个模块。' % (len(sel), len(bym)), size=10)
        for m in [x for x in MOD_ORDER if x in bym] + [x for x in sorted(bym) if x not in MOD_ORDER]:
            H(d, '%s ｜ %s（%d 题）' % (m, MOD_CN.get(m, m), len(bym[m])), 2)
            if lvl in ('S', 'A'):
                TBL(d, ['#', '考点', '总来源', '开发侧', '算法侧', '高频标注'],
                    [[i, t['topic'], t['total_src'], t['dev_src'], t['algo_src'], t['high']] for i, t in enumerate(bym[m], 1)],
                    size=9, widths=[0.9, 8.0, 1.9, 1.7, 1.7, 2.0], align='c')
            for i, t in enumerate(bym[m], 1):
                topic_block(d, i, t, show_ev=(lvl == 'S'))
    d.save(os.path.join(DOCS, '01_开发算法重合高频必背.docx'))
    return len(ov), nS, nA, nB

# ================= DOC 2/3 分方向整理 =================
def dir_doc(kind, fname, title, subtitle, files, note):
    d = new_doc()
    d.add_heading(title, 0)
    P(d, subtitle, size=11, bold=True)
    P(d, '生成日期 %s ｜ 记录来源文件：%s' % (TODAY, '、'.join(files)), size=9.5, color=(0x59, 0x59, 0x59))
    H(d, '说明', 1)
    for line in note:
        P(d, '· ' + line, size=10)
    tot = collections.Counter()
    for r in RECS:
        if r['_file'] in files: tot[r.get('_topic') or ''] += 1
    P(d, '本卷共覆盖 %d 条采集记录（%d 个不同考点），下面按方向逐卷整理：每个方向先给"该方向考点排行表"，再给带答案要点的精读条目，最后给"与另一岗位的重合部分"和"本方向独占部分"。' % (
        sum(tot.values()), len([k for k in tot if k])), size=10.5)
    for fl in files:
        rows = file_topics(fl, limit=200)
        if not rows: continue
        H(d, '%s ｜ %s' % (fl, FILE_DIR.get(fl, fl)), 1)
        P(d, '本方向采集 %d 条记录、%d 个考点。' % (sum(r['recs_local'] for r in rows), len(rows)), size=10)
        bym = collections.defaultdict(list)
        for r in rows: bym[r['module']].append(r)
        for m in sorted(bym, key=lambda x: -sum(r['recs_local'] for r in bym[x])):
            H(d, '%s %s（%d 个考点）' % (m, MOD_CN.get(m, ''), len(bym[m])), 2)
            TBL(d, ['#', '考点', '本方向出现记录数', '全局来源数', '开发侧来源', '算法侧来源', '档位'],
                [[i, r['topic'], r['recs_local'], r['total_src'], r['dev_src'], r['algo_src'],
                  (tier_of(r['detail']) + '级重合') if r['detail'] and tier_of(r['detail']) else ('仅开发' if r['dev_src'] else '仅算法' if r['algo_src'] else '-')]
                 for i, r in enumerate(bym[m][:30], 1)], size=8.8,
                widths=[0.8, 6.6, 2.2, 1.9, 1.9, 1.9, 2.0], align='c')
            for i, r in enumerate([x for x in bym[m][:12] if x['detail']], 1):
                topic_block(d, i, r['detail'], show_ev=False)
    d.save(os.path.join(DOCS, fname))
    return sum(tot.values())

# ================= DOC 4 方法与证据索引 =================
def doc4():
    d = new_doc()
    d.add_heading('频次比对方法、口径与证据索引（可复核）', 0)
    P(d, '这份文档是三份题库的"审计底稿"：任何人按这里的方法都能重跑出一样的数字。', size=11)
    H(d, '一、流程', 1)
    for i, s in enumerate([
        '19 个采集代理各自在指定平台/渠道检索并打开正文，把每道题拆成一条 JSONL 记录（题面、module、topic、岗位归属 track、子方向 sub、平台、来源URL、原文摘录、答案要点、高频标注）。',
        '统一分类表 raw/_taxonomy.md 固定 33 个模块与规范考点名；代理只能用枚举值，新考点走 topic_new。',
        'scripts/analyze.py：字段校验 → 归一化（题面/URL/module/topic 精确匹配 → 字符集签名匹配 → difflib 模糊匹配阈值 0.70）→ 按 (module, topic) 聚合 → 用去重 URL 计数分侧 → 产出 analysis/corpus.json、topics_all.csv、report.md。',
        'scripts/build_docs.py：把重合榜、方向榜、证据索引写成 Word。文档里每一个数字都能在 topics_all.csv 里查到同一行。'], 1):
        P(d, s, size=10, indent=0.2)
    H(d, '二、总体数字', 1)
    TBL(d, ['指标', '数值', '说明'],
        [['采集文件（jsonl）', len(B['generated_from']), '每个文件由一个代理独立产出'],
         ['记录总数', B['n_records'], '一条记录=一道题在一个来源里出现一次'],
         ['去重来源 URL', B['n_urls'], '聚合口径，所有频次都按这个计数'],
         ['归一化考点数', B['n_topics'], '(module, topic) 组合'],
         ['开发×算法重合考点数', B['overlap_count'], '两侧都有来源'],
         ['字段校验异常', B['n_errors'], '缺字段/坏 module/坏 track/坏 JSON'],
         ['覆盖平台数', len({p for r in RECS for p in str(r.get('platform', '')).split('|') if p}), '含知乎/小红书/脉脉/牛客/GitHub/掘金/CSDN/博客园/B站/力扣/英文站等'],
         ], size=9.5, widths=[4.2, 2.2, 9.0])
    H(d, '三、各采集文件质量与覆盖', 1)
    rows = []
    for k, v in B['per_file'].items():
        ps = sorted({str(r.get('platform', '')) for r in RECS if r['_file'] == k and r.get('platform')})
        us = len({r['_url'] for r in RECS if r['_file'] == k and r.get('_url')})
        tr = collections.Counter(r.get('track') for r in RECS if r['_file'] == k)
        rows.append([k, FILE_DIR.get(k, ''), v.get('records', 0), us, '%d/%d/%d' % (tr.get('dev', 0), tr.get('algo', 0), tr.get('both', 0)),
                     '、'.join(ps)[:60], v.get('missing', 0), v.get('bad_module', 0), v.get('bad_json', 0)])
    TBL(d, ['文件', '方向', '记录', '来源URL', 'dev/algo/both', '平台', '缺字段', '坏module', '坏JSON'], rows, size=8,
        widths=[2.6, 3.0, 1.1, 1.3, 1.9, 4.0, 1.0, 1.1, 0.9])
    H(d, '四、失败渠道汇总（未采到的部分，不粉饰）', 1)
    P(d, '以下是采集代理自报的抓不到/未采信的渠道。它们代表本语料的盲区：知乎专栏正文、小红书站内笔记、脉脉、一亩三分地、部分牛客前端渲染页。题面凡是未能核对原文的一律未入库。', size=10)
    seen = set()
    for f in sorted(glob.glob(os.path.join(RAW, '*.sources.md'))):
        base = os.path.basename(f)
        lines = []
        keep = False
        for ln in open(f, encoding='utf-8').read().splitlines():
            if re.search(r'(失败|未覆盖|未采信|受限|盲区)', ln) and ln.strip().startswith('#'):
                keep = True; continue
            if ln.strip().startswith('#') and keep:
                keep = False
            if keep and ln.strip():
                s = ln.strip()[:200]
                if s not in seen:
                    seen.add(s); lines.append(s)
        if not lines:
            for ln in open(f, encoding='utf-8').read().splitlines():
                if re.search(r'(403|登录墙|渲染|fetch|失败|反爬)', ln) and len(lines) < 8:
                    s = ln.strip().strip('-*| ')[:200]
                    if s and s not in seen: seen.add(s); lines.append(s)
        if lines:
            H(d, base, 2)
            for s in lines[:14]:
                P(d, '· ' + s, size=8.8, color=(0x60, 0x30, 0x00))
    H(d, '五、完整重合榜（426 项，按 min(开发侧,算法侧) 排序）', 1)
    P(d, '全部重合考点及计数的原始表。CSV 同步在 analysis/topics_all.csv。', size=10)
    rows = []
    for i, t in enumerate(overlap_sorted(), 1):
        rows.append([i, t['module'], t['topic'], t['total_src'], t['dev_src'], t['algo_src'], tier_of(t), t['recs'], t['high']])
    TBL(d, ['#', '模块', '考点', '总来源', '开发', '算法', '档', '记录', '高频标注'], rows, size=8,
        widths=[0.8, 1.8, 6.4, 1.5, 1.3, 1.3, 0.9, 1.3, 1.6], align='c')
    H(d, '六、来源 URL 索引（按平台分组，共 %d 条）' % B['n_urls'], 1)
    byp = collections.defaultdict(dict)
    for r in RECS:
        if r.get('_url'):
            orig = str(r.get('url', '')).strip()
            cur = byp[str(r.get('platform', '未标注'))].get(r['_url'], '')
            if orig and (not cur or (not cur.lower().startswith('http') and orig.lower().startswith('http'))):
                byp[str(r.get('platform', '未标注'))][r['_url']] = orig
            elif r['_url'] not in byp[str(r.get('platform', '未标注'))]:
                byp[str(r.get('platform', '未标注'))][r['_url']] = r['_url']
    for p in sorted(byp, key=lambda x: -len(byp[x])):
        H(d, '%s（%d 个来源）' % (p, len(byp[p])), 2)
        for u in sorted(byp[p].values())[:120]:
            P(d, u, size=8, indent=0.3, color=(0x40, 0x40, 0x40))
    H(d, '七、本轮补盲记录（浏览器实读 + 图片下载 + 答案深化）', 1)
    P(d, '口径变更：新增 ENRICH_DEV / ENRICH_ALGO 两个"答案深化"文件，它们只提供答案正文，不参与考点频次计数（否则会把整合答案误当成一次"来源出现"）。新增 NC_LIVE_DEV 计入频次，它是浏览器实读的 2026-10 真实面经。', size=10)
    TBL(d, ['渠道/站点', '上一轮状态', '本轮做法与结果'],
        [['牛客 discuss 前端渲染页', 'WebFetch 只拿到 JS 骨架或搜索摘要', '内置浏览器渲染后 take_snapshot 读全文；已实读《27届计算机后端/Agent秋招阶段性再总结》(2026-10-13，85KB 全文) 与《27双9智驾算法秋招中场小结》，拆出 NC_LIVE_DEV 14 条（含场景题九问模板、27届 Data Infra 具体挂点、转化率实况）'],
         ['牛客 discuss/925185107952939008 等 6 个 URL', '记为"正文未渲染"', '浏览器打开后页面显示"该内容仅作者可见"——判定为内容本身不可公开访问，不是渲染问题，已排除'],
         ['卡码笔记 /interview/java/', '目录侧边栏 JS 渲染', '浏览器打开目录页仍只有导航条目、无题面正文，需逐篇子页读取；本轮未完成，列为下一步'],
         ['小林coding MySQL/Redis/网络/系统 四篇', '部分超范围未收', 'WebFetch 逐页取回答案要点，已作为 ENRICH_DEV 中 NET/OS/DB_MYSQL/DB_REDIS 条目的详解出处'],
         ['知乎 站内搜索', '登录墙', '仍不可得（搜索页需登录）；专栏与问题正文可用浏览器读取，上一轮已收 160 条'],
         ['小红书 站内搜索/用户主页', '登录墙，仅 1 条', '带 xsec_token 的笔记详情页游客态可读；图片型考点清单：take_screenshot 在内置浏览器不可用（无可见视口），改用"从快照取 image url → curl 下载 → 识图"路径，已验证下载与识别链路可用'],
         ['wdndev docsify / 面试鸭 / km1994 仓库', 'SPA 空壳或纯 CSS', 'docsify 站点本身导航超时（30s 未返回），但改用 GitHub contents API 直接取仓库 markdown 成功：已实读 02 章 MoE 论文/经典工作/tokenize 分词等 96 个 md 文件的结构与正文，据此补出 MoE 与分词 2 条完整详解（出处为一对一真实文件）。面试鸭与 km1994 仍未取到逐题正文'],
         ['答案深化（"看到了但没看清"）', '每题只有 2 条压缩要点，多为代理补写', 'ENRICH_DEV 35 条 + ENRICH_ALGO 28 条完整详解（每题 300~900 字：原理链+关键数字+追问链+答法结构），已合并进 01 号文档并标 ★完整详解，同时生成 06 号速记卡'],
         ], size=8.6, widths=[3.2, 3.4, 10.0])
    P(d, '诚实说明：ENRICH 中标注"主控整合答案（要点为通用共识，建议二次核对）"的条目，是主控依据通用标准答案撰写、未逐字摘自某一页，只用于建立答题骨架，关键数字与实现细节请在面试前用权威页或官方文档再核一遍；标注具体站点名的条目才有一对一出处。', size=9, color=(0x7B, 0x3F, 0x00))
    d.save(os.path.join(DOCS, '04_频次比对方法与证据索引.docx'))

# ================= DOC 5 方向决策与学习计划 =================
def doc5():
    d = new_doc()
    d.add_heading('方向没定，怎么现在开始背：决策地图与 8 周计划', 0)
    P(d, '生成日期 %s ｜ 结论全部由 %d 条记录、%d 个来源的频次统计 + 渠道证据推出' % (TODAY, B['n_records'], B['n_urls']), size=9.5, color=(0x59, 0x59, 0x59))

    H(d, '一、最重要的一条结论：方向不定不影响你开始', 1)
    ov = overlap_sorted()
    nS = sum(1 for t in ov if tier_of(t) == 'S'); nA = sum(1 for t in ov if tier_of(t) == 'A')
    P(d, '重合榜共有 %d 个考点同时被开发侧与算法侧问到，其中 S 级 %d 个、A 级 %d 个。这 %d 题与"选哪个方向"无关，背了都算数。真正方向相关的部分（%d 个纯开发侧考点 + %d 个纯算法侧考点）留到方向确定后再攻。' % (
        len(ov), nS, nA, nS + nA,
        sum(1 for t in B['all_topics'] if t['dev_src'] and not t['algo_src']),
        sum(1 for t in B['all_topics'] if t['algo_src'] and not t['dev_src'])), size=10.5)

    H(d, '二、六个方向的"考点画像"（数据事实）', 1)
    P(d, '口径：独占考点=该方向的考点里，只有本岗位侧来源提到过的数量；重合考点=两侧都提到的数量。重合比例越高，说明该方向与另一条路越容易互转、通用准备越保值。', size=10)
    groups = {
        '开发·Java/Go/C++ 后端': ['DEV_JAVA', 'DEV_GO', 'DEV_CPP'],
        '开发·中间件/分布式': ['DEV_MIDDLEWARE'],
        '开发·服务器/游戏服务器': ['DEV_SERVER'],
        '开发·驱动/嵌入式': ['DEV_DRIVER'],
        '算法·机器学习/数据挖掘': ['ALGO_ML'],
        '算法·深度学习底座': ['ALGO_DL'],
        '算法·搜广推': ['ALGO_RECSYS'],
        '算法·大模型后训练/预训练': ['ALGO_POSTTRAIN', 'ALGO_LLM_POST'],
        '算法·AI Infra/推理部署/RAG-Agent': ['ALGO_INFRA_RAG', 'ALGO_LLM_INFRA'],
        '算法·CV/多模态/语音/RL': ['ALGO_CV_MM'],
    }
    rows = []
    for name, fls in groups.items():
        keys = collections.Counter()
        for r in RECS:
            if r['_file'] in fls:
                keys[(str(r.get('module', '')).upper(), r.get('_topic') or '')] += 1
        tot = len(keys); sh = ex = 0
        for (m, tp) in keys:
            t = TOPICIDX.get((m, tp))
            if t:
                if t['dev_src'] and t['algo_src']: sh += 1
                elif (t['dev_src'] and not t['algo_src']) or (t['algo_src'] and not t['dev_src']): ex += 1
            else: ex += 1
        mods = collections.Counter()
        for (m, tp), c in keys.items(): mods[m] += c
        rows.append([name, tot, sh, ex, '%.0f%%' % (100.0 * sh / tot if tot else 0),
                     '、'.join('%s' % m for m, _ in mods.most_common(5))])
    TBL(d, ['方向', '考点数', '与另一岗位重合', '本方向独占', '重合率', 'Top 模块'], rows, size=9,
        widths=[4.6, 1.5, 2.1, 1.9, 1.4, 4.6], align='c')

    H(d, '三、渠道里拿到的市场与门槛证据（只摘录，不加工）', 1)
    P(d, '以下条目来自 raw/CHANNEL_SOCIAL.sources.md 的"岗位决策证据"章节，逐条带原始 URL 与平台，均为原文摘录（含引号内的原话）。方向判断请用这些事实，而不是任何人的直觉。', size=10)
    p = os.path.join(RAW, 'CHANNEL_SOCIAL.sources.md')
    n_ev = 0
    if os.path.exists(p):
        txt = open(p, encoding='utf-8').read()
        body = txt.split('岗位决策证据', 1)[1] if '岗位决策证据' in txt else txt
        sub = ''
        rows = []
        for ln in body.splitlines():
            s = ln.strip()
            if s.startswith('#'):
                sub = re.sub(r'^#+\s*', '', s)
                sub = re.sub(r'^[0-9.、\s]+', '', sub)
                continue
            m = re.match(r'^(\d+)\.\s*(.*)$', s)
            if not m:
                continue
            rest = m.group(2)
            parts = [x.strip() for x in rest.split('|')]
            title = parts[0] if parts else rest[:60]
            quote = next((x for x in parts[1:] if len(x) > 20), '')
            url = next((x for x in parts if x.startswith('http') or '://' in x), '')
            plat = parts[-2] if len(parts) >= 3 else ''
            rows.append([sub, '%s. %s' % (m.group(1), title), quote.strip('"“”')[:600], plat, url[:120]])
            n_ev += 1
        if rows:
            TBL(d, ['维度', '结论摘要', '原文摘录', '平台', 'URL'], rows, size=8.2,
                widths=[2.2, 3.0, 6.0, 1.8, 3.0])
        else:
            P(d, '（未能解析出条目，请查看 raw/CHANNEL_SOCIAL.sources.md 原文）', size=10)
    else:
        P(d, '（未找到 CHANNEL_SOCIAL.sources.md）', size=10)
    P(d, '共摘录 %d 条渠道证据。' % n_ev, size=9.5, color=(0x59, 0x59, 0x59))

    H(d, '四、按频次给的决策建议', 1)
    P(d, '判据全部来自上面两张表：重合率、独占考点数、以及 S/A 级题量。', size=10)
    advice = [
        ('第一步（本周就做，不涉及方向选择）', '把 S 级考点全部打勾：手撕（DP/链表/二叉树/排序/TopK/滑动窗口/LRU）、计算机网络（TCP/HTTPS/epoll）、操作系统（进程线程虚拟内存死锁锁）、Redis（数据结构/穿透击穿雪崩/持久化/分布式锁）、MySQL（索引/MVCC/锁/日志）、ML/DL 通用（过拟合/AUC/BN vs LN/梯度消失/反向传播/优化器）、大模型底座（Transformer 自注意力/KV Cache/LoRA/RAG/Agent）。这部分在开发侧与算法侧来源数都 ≥4，是唯一"零风险投入"。'),
        ('第二步（并行试岗，而不是先想清楚）', '用 4 周做两个"最小可面试作品"：一个偏开发（带 Redis+MQ+限流的小型服务或中间件组件），一个偏算法（一次完整微调/一次复现+评测）。八股里 HR/项目类题目的重合度（dev 72 源 / algo 74 源）说明：面试官真正区分你的是项目证据，不是方向标签。'),
        ('中间件/基础架构（开发）', '考点几乎全落在 DIST(84 开发侧来源/9 算法侧)、MQ、SCENE、DB_REDIS、LANG_GO，独占比例高、与算法岗几乎不重合。适合喜欢"系统跑得稳"、愿意深挖存储与并发的同学；一旦定这里，算法侧的 RECSYS/POSTTRAIN 可以整块不背。'),
        ('服务器/游戏服务器（开发）', 'GAME_SERVER 59 个开发侧来源、4 个算法侧，几乎完全独占（帧同步/状态同步、AOI、寻路、ECS、Skynet）。同时它把 NET+OS+LANG_CPP 压到最深（epoll/LT-ET/内存池）。若你选它，重合层之外的重点是网络编程与 C++，而不是任何算法八股。'),
        ('驱动/嵌入式（开发）', 'DRIVER 模块：开发侧 23 个来源、算法侧仅 6 个。本方向重合的 39 个考点集中在 OS（进程线程/锁/内存）、C 语言关键字（volatile/static/对齐/位操作）、手撕链表与队列这类通用底座；而中断上下半部、设备树、DMA 一致性、RTOS 内核、U-Boot 启动流程等方向专属考点几乎 100% 独占（DEV_DRIVER 里 139/209 条为纯开发侧）。结论：这条路能带走的是通用底座，带不走的是它自己的那 30 个独占考点，适合已确定要进硬件/车企/原厂的同学。'),
        ('搜广推（算法）', 'RECSYS 9/64，几乎纯算法侧；但它对 DSALGO 手撕、SQL/Hive 大数据、Redis/Kafka/Flink 工程链的要求在统计里明确高于后训练方向（RECSYS 记录里 74 条 track=both）。想留"退可转开发"余地的话，搜广推是算法方向里最保值的一个。'),
        ('后训练/大模型算法（算法）', 'POSTTRAIN 7/67、PRETRAIN 2/28，开发侧几乎不问；门槛证据集中在算力与论文（见渠道证据）。若你手上没有卡、没有训练经历，这条路独占考点最多且最难自学验证，风险高于重合层的收益。'),
        ('AI Infra / 推理部署 / Agent 应用（第三选择）', '统计里 NLP_LLM(54/110)、AIENGINEER(64/58)、PERF(54/48) 三个模块两侧来源都高，是数据上"开发与算法重合增长最快"的地带；它同时吃到开发八股（Redis/K8s/网络/并发）与算法八股（Transformer/量化/vLLM/RAG），是方向未定期最抗后悔的落点。'),
        ('不要做的事', f'不要在方向未定期去刷完任何"独占模块"的整本八股：DIST（开发 84 源 / 算法 9 源）、MQ（48/9）、GAME_SERVER（59/4）、DRIVER（23/6）、POSTTRAIN（7/67）、PRETRAIN（2/28）、RECSYS（9/64）、CV（4/30）——这些模块在另一侧的来源占比都在 11% 以下，先刷完等于把筹码全押在一个还没确定的方向上。也不要用"想清楚了再开始"当借口，S+A 级 {nS + nA} 题就是给你现在就开工用的。'),
    ]
    for k, v in advice:
        H(d, k, 2)
        P(d, v, size=10)

    H(d, '五、8 周执行计划（按模块重合强度排的序）', 1)
    P(d, '每周投入按"3 小时/天 × 5 天"设计；每周目标题量取自本卷 S/A 级该模块的题数，全部可在 01 号文档里打勾。', size=10)
    plan = [
        ['1', '手撕（数组/双指针/滑动窗口/链表/二叉树）', 'DSALGO 前 25 题 S 级', '每天 3 题，写满一遍并能默写核心 5 行', 'DSALGO dev181/algo158 来源，全库第一'],
        ['2', 'DP + 排序 + TopK + 设计类手写', 'DSALGO 其余 S 级', 'LRU/LFU、线程安全队列、TopK 各写两版', '同上'],
        ['3', '计算机网络', 'NET 全部 S/A 级', 'TCP 三次握手/四次挥手/TIME_WAIT/拥塞/HTTPS/epoll 口述成段', 'NET dev73/algo26'],
        ['4', '操作系统', 'OS 全部 S/A 级', '进程线程协程/IPC/虚拟内存/死锁/锁与原子/中断', 'OS dev58/algo33'],
        ['5', 'MySQL + Redis', 'DB_MYSQL/DB_REDIS S/A 级', '索引/MVCC/锁/日志 + 穿透击穿雪崩/一致性/分布式锁/持久化', 'Redis dev74/algo21'],
        ['6', 'DL 底座 + ML 通用', 'DL/ML S/A 级', '反向传播手推、BN vs LN、梯度消失、优化器、过拟合、AUC 推导', 'DL dev49/algo95'],
        ['7', '大模型底座 + AI 工程新考点', 'NLP_LLM/AIENGINEER S/A 级', '自注意力/位置编码/KV Cache/LoRA/量化 + RAG/Agent/MCP/评测', 'AIENGINEER dev64/algo58'],
        ['8', '方向专攻 + 项目话术', '选定方向的独占模块 + HR 类', '把 2 个作品的"最难问题/量化收益/选型理由"写成 3 分钟稿', 'HR dev72/algo74'],
    ]
    TBL(d, ['周', '主题', '背什么（可勾选）', '验收标准', '数据依据'], plan, size=9, widths=[0.8, 3.4, 4.0, 4.2, 3.4])
    H(d, '六、三个方向的"止损线"', 1)
    for x in [
        '如果你在第 3~4 周发现自己做手撕比背八股快，且能独立讲清一个服务端项目：把后面 4 周换成开发独占模块（DIST/MQ/SCENE 或 NET/OS/LANG_CPP 深挖），放弃算法独占。',
        '如果你在第 6 周能推导反向传播、并且有可展示的模型实验记录：后 2 周改攻 RECSYS 或 POSTTRAIN 独占模块，选一个即可（两者在开发侧来源数分别只有 9 和 7，不重合）。',
        '如果你两条都一般但都上得了手：优先 AI Infra/RAG-Agent 落点（NLP_LLM/AIENGINEER/PERF 三个模块两侧来源都 ≥48），这是统计里唯一"两岗都能投、且新考点占比高"的岗位带。',
    ]:
        P(d, '· ' + x, size=10, indent=0.2)
    H(d, '七、社区渠道（知乎·小红书·脉脉·B站·牛客长文）上的方向观点（浏览器/正文实读，未加工）', 1)
    P(d, '这一节专门放"反方证据"和真实取舍叙述。注意其中有一条与前面的统计结论相冲：有算法岗上岸者表示计网/OS/数据库/设计模式"从来没被问过"——这说明重合层在算法岗的**考查比重**低于开发岗，但重合层本身仍是通用底座（频次表里这些模块在算法侧确实有来源）。比重差异请用下面原话判断，不要只听结论。', size=10)
    sel, seen = [], set()
    for r in RECS:
        if r['_file'] not in ('CHANNEL_ZHIHU', 'CHANNEL_XHS', 'CHANNEL_SOCIAL'):
            continue
        s = str(r.get('verbatim') or r.get('why_common') or '').strip()
        if len(s) < 40:
            continue
        k = re.sub(r'\W', '', s)[:36]
        if k in seen:
            continue
        keep = str(r.get('module', '')).upper() == 'HR' or bool(r.get('why_common')) or \
               any(w in s for w in ['从来没被问过', '八股', '算法岗', '开发岗', '选', '转', '门槛', '论文', '学历', 'infra', 'Infra'])
        if not keep:
            continue
        seen.add(k)
        sel.append((s, str(r.get('platform', '')), str(r.get('url', '')), str(r.get('sub', '')), str(r.get('q', ''))[:60]))
    for s, pf, u, sb, q in sel[:34]:
        p = d.add_paragraph(); p.paragraph_format.left_indent = Cm(0.2); p.paragraph_format.space_after = Pt(3)
        r1 = p.add_run('「' + s[:420] + '」'); r1.font.size = Pt(9.5)
        r2 = p.add_run('\n—— %s ｜ %s ｜ %s ｜ %s' % (pf or '-', sb or '-', q or '（岗位/方向观点）', u))
        r2.font.size = Pt(8); r2.font.color.rgb = RGBColor(0x59, 0x59, 0x59)
    P(d, '共摘录 %d 条社区原文观点（去重后）。' % len(sel[:34]), size=9, color=(0x59, 0x59, 0x59))
    H(d, '八、2026-10 最新面经里直接可用的三样东西（浏览器实读原文）', 1)
    for r in [x for x in RECS if x['_file'] == 'NC_LIVE_DEV' and x.get('_topic', '').startswith(('场景题九问模板', '秋招转化率实况', 'Data Infra 新栈追问'))]:
        H(d, str(r.get('q', ''))[:80], 2)
        P(d, flat(r.get('answer', ''))[:1800], size=10)
        P(d, '出处：%s ｜ %s ｜ %s' % (r.get('platform'), str(r.get('source', ''))[:60], r.get('url')), size=8.5, color=(0x59, 0x59, 0x59))
    P(d, '这三条分别对应：场景题的通用思考顺序（背下来，任何场景题都能套）、"要投多少才够"的现实预期、以及 27 届用人方在 Data/后端岗上真实追问的新栈。', size=10)
    d.save(os.path.join(DOCS, '05_方向决策地图与八股学习计划.docx'))

# ================= DOC 6 速记卡（冲刺用） =================
def skeleton_of(t, n=6, cap=230):
    e = ENRICH.get((t['module'], t['topic']))
    src = str(e.get('answer', '')) if e else (best_answers(t, 1)[0] if best_answers(t, 1) else '')
    parts = [p.strip() for p in re.split(r'[；;]', src) if len(p.strip()) >= 6]
    out, tot = [], 0
    for p in parts:
        p = re.sub(r'^补[:：]\s*', '', p)
        if len(p) > 46:
            p = p[:46] + '…'
        if tot + len(p) > cap:
            break
        out.append(p); tot += len(p)
        if len(out) >= n:
            break
    return ' → '.join(out) if out else t['topic']

def doc6():
    d = new_doc()
    d.add_heading('S 级考点速记卡（冲刺版：一题一行骨架）', 0)
    P(d, '用法：面试前 3 天用。每行只给"能不能开口说"的骨架，说不出细节就回到 01 号文档看完整详解。带 ★ 的行表示本卷已给完整详解。', size=10)
    ov = overlap_sorted()
    S = [t for t in ov if tier_of(t) == 'S']
    P(d, '共 %d 个 S 级重合考点，其中 %d 个已有完整详解。' % (len(S), sum(
        1 for t in S if (t['module'], t['topic']) in ENRICH)), size=10, bold=True)
    bym = collections.defaultdict(list)
    for t in S:
        bym[t['module']].append(t)
    MOD_ORDER = ['DSALGO', 'NET', 'OS', 'DB_MYSQL', 'DB_REDIS', 'MQ', 'DIST', 'LANG_JAVA', 'LANG_CPP', 'LANG_GO',
                 'LANG_PY', 'LINUX', 'DL', 'ML', 'MATH', 'NLP_LLM', 'POSTTRAIN', 'AIENGINEER', 'PERF', 'RECSYS',
                 'CV', 'SCENE', 'QUIZ', 'DESIGN', 'HR']
    for m in [x for x in MOD_ORDER if x in bym] + [x for x in sorted(bym) if x not in MOD_ORDER]:
        H(d, '%s ｜ %s（%d 题）' % (m, MOD_CN.get(m, m), len(bym[m])), 1)
        rows = []
        for i, t in enumerate(bym[m], 1):
            star = '★' if (t['module'], t['topic']) in ENRICH else ''
            rows.append([i, star + t['topic'], skeleton_of(t), '%d（开%d/算%d）' % (t['total_src'], t['dev_src'], t['algo_src'])])
        TBL(d, ['#', '考点', '开口骨架（按顺序说完即成一段答案）', '来源'], rows, size=8.6,
            widths=[0.7, 4.0, 10.0, 2.0])
    H(d, '手撕题清单（按出现频次，能默写才算过）', 1)
    ds = [t for t in S if t['module'] == 'DSALGO']
    ds += [t for t in ov if t['module'] == 'DSALGO' and tier_of(t) == 'A' and t not in ds]
    rows = [[i, t['topic'], '%d 源' % t['total_src'], skeleton_of(t, 3, 150)] for i, t in enumerate(ds, 1)]
    TBL(d, ['#', '题目', '频次', '一句话思路'], rows, size=8.6, widths=[0.7, 4.6, 1.4, 9.9])
    d.save(os.path.join(DOCS, '06_S级速记卡冲刺版.docx'))
    return len(S)

# ================= DOC 0 使用说明 =================
def doc0():
    d = new_doc()
    d.add_heading('八股学习文档包 · 使用说明', 0)
    P(d, '对象：双九计算机学生，岗位未定（开发：中间件/服务器/驱动 vs 算法：搜广推/后训练）。', size=11, bold=True)
    P(d, '本包由全网 %d 个独立来源、%d 条真实题目记录、%d 个归一化考点统计生成；所有频次为去重 URL 计数，可用 scripts/analyze.py 复现。生成日期 %s。' % (
        B['n_urls'], B['n_records'], B['n_topics'], TODAY), size=10)
    P(d, '渠道说明：牛客、CSDN、掘金、博客园、GitHub、面灵面经等聚合站、B站、力扣、公众号、InfoQ/阿里云社区，以及用浏览器真实打开的知乎（160 条）与小红书（140 条，站内需登录，经带 token 的笔记详情页与夸克镜像正文+博主公开题库取得）。知乎/小红书 WebFetch 全部 403 或登录墙，因此这两个渠道改用浏览器读取正文，失败与替代路径在 04 号文档"失败渠道"一节逐条列明。', size=9.5)
    H(d, '文档清单与建议阅读顺序', 1)
    TBL(d, ['文件', '是什么', '什么时候用'],
        [['01_开发算法重合高频必背.docx', '开发×算法重合考点 %d 个（S/A/B 三档），带常见问法、答题要点、来源证据' % len(B['overlap_topics']), '现在就开始，主文档，日常打勾'],
         ['02_开发岗八股全库分方向整理.docx', 'Java/C++/Go/中间件/服务器/驱动 各方向考点排行 + 精读条目', '方向偏开发时，或想比较开发内部方向'],
         ['03_算法岗八股全库分方向整理.docx', 'ML/DL/搜广推/后训练/AI Infra/CV多模态/手撕数学 各方向', '方向偏算法时，或想比较算法内部方向'],
         ['04_频次比对方法与证据索引.docx', '口径、各采集文件质量、失败渠道、426 项完整重合榜、来源URL索引、本轮补盲记录', '想验证结论、或想看某题出处时'],
         ['05_方向决策地图与八股学习计划.docx', '六方向考点画像、市场门槛证据、8 周计划、止损线', '读完 01 后立刻读，用来消除"没定方向不能开始"的卡点'],
         ['06_S级速记卡冲刺版.docx', 'S 级 %d 题一题一行"开口骨架"，带★表示正文已有完整详解' % (len([1 for x in B['overlap_topics'] if min(x['dev_src'], x['algo_src']) >= 4 and x['total_src'] >= 8])), '面试前 3 天冲刺、每天过一遍'],
         ], size=9.5, widths=[5.6, 6.6, 3.6])
    H(d, '使用规则', 1)
    for x in ['先 01 的 S 级，再 A 级；B 级留到面试前 2 周。每背完一题在 □ 上打勾。',
              '答题要点是"骨架"，不是逐字稿。面试里要能顺着要点展开 90 秒，所以每题请自己补一个你项目里的例子。',
              '带"补:"的要点是来源无答案时补写的，务必自己验证一遍（小林coding/JavaGuide/GitHub 仓库任一处可交叉核对）。',
              '同一考点在文档里只出现一次（按 (模块, 规范考点名) 去重），问法变体列在该条目下，便于适应不同面试官的问法。',
              '不要跳过 04 的失败渠道说明：知乎正文与小红书站内笔记没能完整抓取，这是本语料的盲区。']:
        P(d, '· ' + x, size=10)
    d.save(os.path.join(DOCS, '00_使用说明与文档清单.docx'))

if __name__ == '__main__':
    res1 = doc1(); print('DOC1 overlap/S/A/B =', res1)
    n2 = dir_doc('dev', '02_开发岗八股全库分方向整理.docx',
                 '开发岗八股全库（按方向整理）',
                 'Java 后端 · C++ 后端 · Go 后端 · 中间件与分布式 · 服务器与游戏服务器 · 驱动与嵌入式',
                 ['DEV_JAVA', 'DEV_CPP', 'DEV_GO', 'DEV_MIDDLEWARE', 'DEV_SERVER', 'DEV_DRIVER', 'DEV_NOWCODER_2026', 'DEV_GITHUB_REPOS', 'NC_LIVE_DEV'],
                 ['本卷按"方向→模块→考点"三级组织，每个考点后面的数字来自去重来源计数。',
                  '表格里"档位"列直接标出该考点是否与算法岗重合（S/A/B 级重合）或仅开发侧出现——这就是"哪些题不用因为怕转算法而背"的答案。',
                  'DEV_NOWCODER_2026 是 2026 秋招真实面经逐题拆解，DEV_GITHUB_REPOS 是开源题库共识（社区公认必背）。'])
    print('DOC2 records =', n2)
    n3 = dir_doc('algo', '03_算法岗八股全库分方向整理.docx',
                 '算法岗八股全库（按方向整理）',
                 '机器学习/数据挖掘 · 深度学习底座 · 搜广推 · 大模型后训练与预训练 · AI Infra/推理部署/RAG-Agent · CV/多模态/语音/RL · 手撕与数学',
                 ['ALGO_ML', 'ALGO_DL', 'ALGO_RECSYS', 'ALGO_POSTTRAIN', 'ALGO_LLM_POST', 'ALGO_INFRA_RAG', 'ALGO_LLM_INFRA', 'ALGO_CV_MM', 'ALGO_EXPERIENCE_2026', 'HANDCODE_MATH', 'CHANNEL_SOCIAL'],
                 ['"档位"列同样表示与开发岗的重合程度；标 S/A 级的题，即使你转去投开发岗也不算白背。',
                  'ALGO_EXPERIENCE_2026 与 CHANNEL_SOCIAL 提供 2025-2026 真实算法面经与社区渠道证据，用于判断"算法岗到底还问不问传统开发八股"。'])
    print('DOC3 records =', n3)
    doc4(); print('DOC4 done')
    doc5(); print('DOC5 done')
    print('DOC6 S级速记卡 =', doc6())
    doc0(); print('DOC0 done')
    for f in sorted(os.listdir(DOCS)):
        print(os.path.join(DOCS, f), os.path.getsize(os.path.join(DOCS, f)))
