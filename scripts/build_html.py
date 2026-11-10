#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把 docs/*.docx（经 _tmp/docx_txt/*.md 抽取）重构成一份自包含的 HTML 背诵手册。

设计决策：
1. 本册只收「需要背诵 / 理解」的八股题；DSALGO 手撕代码模块、LeetCode / 手撕 / 手写类
   问法全部移出，刷题请另用刷题平台。
2. 同一考点按 (模块, 规范名) 去重，合并全部问法，取信息量最大的答题骨架。
3. 杂乱的原始问法清洗成可读问题；答题骨架拆成编号步骤，术语自动 code 化。
"""
import json, os, re, glob, collections, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TXT = os.path.join(ROOT, '_tmp', 'docx_txt')
OUT = os.path.join(ROOT, '八股背诵手册.html')

# ---------------------------------------------------------------- 基础常量
MODULE_GROUPS = [
    ('计算机基础 · 系统与存储', ['OS', 'NET', 'LINUX', 'DB_MYSQL', 'DB_REDIS', 'DB_OTHER',
                       'DIST', 'MQ', 'SCENE', 'SEC', 'BIGDATA', 'DESIGN']),
    ('语言与工程实践', ['LANG_JAVA', 'LANG_CPP', 'LANG_GO', 'LANG_PY', 'PERF',
                 'GAME_SERVER', 'DRIVER']),
    ('AI 与算法理论', ['ML', 'DL', 'NLP_LLM', 'AIENGINEER', 'POSTTRAIN', 'PRETRAIN',
                 'RECSYS', 'CV', 'RL', 'SPEECH', 'MATH']),
    ('项目与面试表现', ['HR', 'QUIZ']),
]
GROUP_OF = {c: g for g, codes in MODULE_GROUPS for c in codes}
# 卡片与侧栏里用的短名：原始模块名太长会挤坏排版
MODULE_SHORT = {
    'HR': '项目与 HR 面', 'AIENGINEER': 'AI 工程新考点', 'POSTTRAIN': '后训练 / RLHF',
    'PERF': '推理部署优化', 'MATH': '数学基础', 'ML': '机器学习', 'DL': '深度学习',
    'NLP_LLM': 'NLP 与大模型', 'DB_OTHER': '其他数据库', 'MQ': '消息队列',
    'BIGDATA': '大数据', 'DIST': '分布式理论', 'SCENE': '场景 / 高并发',
    'GAME_SERVER': '游戏服务器', 'DRIVER': '驱动 / 嵌入式', 'LINUX': 'Linux 实践',
    'QUIZ': '智力 / 开放题', 'RECSYS': '搜广推', 'DESIGN': '设计模式',
    'SPEECH': '语音 / 多模态', 'PRETRAIN': '预训练与数据',
}

# 明确要移出的非 DSALGO 手写题（DSALGO 整模块移出）
CODING_TITLE_DROP = {
    ('AIENGINEER', '手写最小ReAct Agent'),
    ('LANG_PY', '手写Promise与并发控制'),
    ('DESIGN', '手写单例线程安全'),
    ('DSALGO', '*'),
}
# 保留但改成更直白的问法（原题名容易让人以为又是一道刷题题）
TITLE_RENAME = {('HR', '手撕不会怎么办'): '面试写代码卡壳时怎么应对'}

# 问法里判定为「刷题/写代码」而丢弃的关键词
CODING_Q = re.compile(
    r'LeetCode|leetcode|力扣|\bLC\s*\d|No\.\s*\d|手撕|手写|手推|代码题|编程题|'
    r'刷题|OJ|ACM|笔试题|上机题|算法题：|实现一个|写一段|写出代码|'
    r'反转链表|无重复字符|两数之和|三数之和|接雨水|螺旋矩阵|爬楼梯|最长回文|'
    r'岛屿数量|全排列|课程表|合并区间|K个一组|第K个最大|旋转数组|编辑距离|'
    r'最长公共子序列|最大子数组|有序数组|LRU缓存|LRU Cache|快速排序|归并排序|'
    r'二叉树遍历|层序遍历|前序.*中序', re.I)

# 问法前缀噪声
Q_PREFIX = re.compile(r'^(?:手撕|手写|手推|代码题|算法题|笔试题|面试题|编程题|题目|'
                      r'问法|Q\d*|问题|考点)\s*[：:]\s*', re.I)
SCENE_PAREN = re.compile(r'[（(][^）)]{0,50}(?:一面|二面|三面|四面|面经|笔试|秋招|春招|'
                         r'校招|实习|校招|面|offer|腾讯|阿里|字节|美团|百度|京东|快手|'
                         r'华为|小红书|得物|滴滴|微软|Amazon|360)[^）)]{0,50}[）)]')

CIRCLED = '①②③④⑤⑥⑦⑧⑨⑩⑪⑫⑬⑭⑮⑯⑰⑱⑲⑳'


def clean_text(s):
    s = s or ''
    s = re.sub(r'^★?完整详解\s*[：:]\s*', '', s)
    s = re.sub(r'^(?:答题要点|要点补充|其他来源要点|开口骨架)\s*[：:]\s*', '', s)
    s = re.sub(r'(?:^|[；;。])\s*补\s*[:：]\s*', '', s)
    s = s.replace('　', ' ').strip()
    s = re.sub(r'\s{2,}', ' ', s)
    return s.strip('；; ')


def split_questions(raw):
    raw = clean_text(raw)
    raw = re.sub(r'^常见问法\s*[：:]\s*', '', raw)
    qs, scenes = [], []
    for part in re.split(r'[；;]\s*|\s*\|\s*', raw):
        q = part.strip(' ·\t')
        if len(q) < 4:
            continue
        # 括号里的面试场景作为标签，不混进问题正文
        def _scene(m):
            scenes.append(m.group(0).strip('（）()'))
            return ''
        q = SCENE_PAREN.sub(_scene, q)
        if CODING_Q.search(q):
            continue
        q = Q_PREFIX.sub('', q)
        q = re.sub(r'^\d+[\.、]\s*', '', q)
        q = re.sub(r'^[·•\-]\s*', '', q)
        q = q.strip(' ，,、；;。')
        if len(q) < 5 or len(q) > 95:
            continue
        # 面经清单式长串（罗列多个考点）不是问题
        if q.count('、') >= 3 and len(q) > 45:
            continue
        if not re.search(r'[？?。]$|是什么|为什么|怎么|如何|区别|原理|讲|说|哪些|'
                         r'作用|优缺点|流程|机制|对比|选型|设计|解决|优化|推导|'
                         r'含义|意义|场景|代价|关系|过程|步骤|是否|能否', q):
            q = q.rstrip('。') + '？'
        qs.append(q)
    # 去重
    seen, out = set(), []
    for q in qs:
        k = re.sub(r'[\s，,。？?！!（）()、：:；;]', '', q)
        if k in seen:
            continue
        seen.add(k)
        out.append(q)
    return out, scenes


def split_answer(raw):
    """把密集答案拆成可读的编号步骤。"""
    t = clean_text(raw)
    if not t:
        return []
    pieces = []
    if re.search(r'[' + CIRCLED + r']', t):
        first = re.split(r'[' + CIRCLED + r']', t)[0].strip(' ：:')
        if len(first) > 12:
            pieces.append(first)
        for m in re.finditer(r'([' + CIRCLED + r'])([^' + CIRCLED + r']*)', t):
            seg = m.group(2).strip(' ；;。 ')
            if seg:
                pieces.append(seg)
    else:
        # 答案原文用「。」分大点、「；」分小点；箭头通常是句内连接（Thought→Action→Observation），
        # 不能拿来切步骤。
        pieces = [p.strip(' ；;。 ') for p in re.split(r'[。；;]\s*', t)]
    # 合并过短碎片，切分过长段
    merged = []
    for p in pieces:
        p = p.strip(' ；;。 ')
        if not p:
            continue
        if merged and len(p) < 12:
            merged[-1] += '；' + p
        else:
            merged.append(p)
    result = []
    for p in merged:
        if len(p) > 190:
            sub = [x.strip() for x in re.split(r'[；;]', p) if x.strip()]
            buf = ''
            for x in sub:
                if len(buf) + len(x) > 170 and buf:
                    result.append(buf)
                    buf = x
                else:
                    buf = (buf + '；' + x).strip('；')
            if buf:
                result.append(buf)
        else:
            result.append(p)
    return [r for r in result if r][:14]


def parse_meta(meta):
    lv = '方向考点'
    m = re.match(r'(S级重合|A级重合|B级重合|仅开发侧|仅算法侧|仅开发|仅算法)', meta)
    if m:
        lv = {'S级重合': 'S', 'A级重合': 'A', 'B级重合': 'B',
              '仅开发侧': '开发专属', '仅开发': '开发专属',
              '仅算法侧': '算法专属', '仅算法': '算法专属'}[m.group(1)]
    src = int((re.search(r'(\d+)\s*个来源', meta) or [0, 0])[1])
    dev = int((re.search(r'开发\s*(\d+)', meta) or [0, 0])[1])
    algo = int((re.search(r'算法\s*(\d+)', meta) or [0, 0])[1])
    rec = int((re.search(r'(\d+)\s*条记录', meta) or [0, 0])[1])
    hot = int((re.search(r'高频\s*(\d+)', meta) or [0, 0])[1])
    return lv, src, dev, algo, rec, hot


LABELS = {
    '常见问法': 'questions', '★完整详解': 'answer', '答题要点': 'answer',
    '要点补充': 'extra', '其他来源要点': 'extra', '详解出处': 'prov',
    '两岗同问原话': 'quote', '证据': 'evidence', '出处': 'prov',
}

# ---------------------------------------------------------------- 解析
MODULE_NAMES = {}
DIRECTION_NAMES = {}
ITEMS = []

for path in sorted(glob.glob(os.path.join(TXT, '0[123]_*.md'))):
    fname = os.path.basename(path)
    doc = fname[:2]
    track = {'01': '通用核心', '02': '开发方向', '03': '算法方向'}[doc]
    direction = ''
    module = ''
    level_section = ''
    cur = None

    def flush():
        global cur
        if cur:
            ITEMS.append(cur)
        cur = None

    for raw in open(path, encoding='utf-8'):
        ln = raw.rstrip('\n')
        if ln.startswith('# '):
            h = ln[2:].strip()
            flush()
            m = re.match(r'^([A-Z_]+)\s*｜\s*(.+)$', h)
            if m:
                direction = m.group(1)
                DIRECTION_NAMES[direction] = m.group(2).strip()
            elif re.match(r'^[SAB]\s*级重合考点', h):
                level_section = h[0]
            else:
                level_section = ''
            continue
        if ln.startswith('## '):
            flush()
            h = ln[3:].strip()
            m = re.match(r'^([A-Z_]+)\s*(?:｜\s*)?(.+)$', h)
            if m:
                module = m.group(1)
                name = re.sub(r'（[^）]*）\s*$', '', m.group(2)).strip()
                MODULE_NAMES.setdefault(module, name)
            continue
        if ln.startswith(('<<TABLE>>', '<<ENDTABLE>>', '| ')):
            continue
        m = re.match(r'^□\s*\d+\.\s*(.+?)\s*　\[(.*?)\]\s*$', ln)
        if m:
            flush()
            title, meta = m.group(1).strip(), m.group(2)
            title = TITLE_RENAME.get((module, title), title)
            lv, src, dev, algo, rec, hot = parse_meta(meta)
            if doc == '01' and level_section:
                lv = level_section
            cur = dict(title=title, module=module, direction=direction, track=track,
                       level=lv, src=src, dev=dev, algo=algo, rec=rec, hot=hot,
                       questions=[], scenes=[], answer='', extra='', prov='',
                       quote='', evidence='', urls=[])
            continue
        if cur is None:
            continue
        if ln.startswith('http'):
            cur['urls'].append(ln.strip())
            continue
        m = re.match(r'^([^：:]{1,12})[：:]\s*(.*)$', ln)
        if m and m.group(1).strip() in LABELS:
            key = LABELS[m.group(1).strip()]
            val = m.group(2).strip()
            if key in ('answer', 'extra', 'prov', 'quote', 'evidence'):
                # 优先保留信息量更大的同类文本
                if len(val) > len(cur.get(key, '')):
                    cur[key] = val
            else:
                cur[key] = val
            continue
        if ln.strip() and cur:
            # 续行拼到上一个有内容的字段
            for k in ('evidence', 'extra', 'answer', 'quote'):
                if cur.get(k):
                    cur[k] += ' ' + ln.strip()
                    break
    flush()

print('解析条目:', len(ITEMS), '模块:', len(MODULE_NAMES), '方向:', len(DIRECTION_NAMES))

# ---------------------------------------------------------------- 过滤 / 去重
dropped_module = sum(1 for it in ITEMS if it['module'] == 'DSALGO')
KEPT = []
for it in ITEMS:
    if it['module'] == 'DSALGO':
        continue
    if (it['module'], it['title']) in CODING_TITLE_DROP:
        continue
    KEPT.append(it)

# 以 (module, title) 为单位合并
catalog = {}
for it in KEPT:
    key = (it['module'], it['title'])
    qs, scenes = split_questions(it['questions'])
    ans = split_answer(it['answer'])
    ext = split_answer(it['extra'])
    rec = catalog.get(key)
    if rec is None:
        rec = dict(
            id='', title=it['title'], module=it['module'], level=it['level'],
            src=it['src'], dev=it['dev'], algo=it['algo'], rec=it['rec'], hot=it['hot'],
            tracks=set(), directions=set(), questions=[], scenes=[],
            steps=[], extras=[], provenance='', quote='', evidence='', urls=[],
            answer_len=0,
        )
        catalog[key] = rec
    # 级别：S > A > B > 方向专属
    order = {'S': 0, 'A': 1, 'B': 2, '开发专属': 3, '算法专属': 3, '方向考点': 4}
    if order.get(it['level'], 9) < order.get(rec['level'], 9):
        rec['level'] = it['level']
    rec['src'] = max(rec['src'], it['src'])
    rec['dev'] = max(rec['dev'], it['dev'])
    rec['algo'] = max(rec['algo'], it['algo'])
    rec['hot'] = max(rec['hot'], it['hot'])
    rec['rec'] = max(rec['rec'], it['rec'])
    rec['tracks'].add(it['track'])
    if it['direction']:
        rec['directions'].add(it['direction'])
    for q in qs:
        if q not in rec['questions']:
            rec['questions'].append(q)
    for s in scenes:
        if s not in rec['scenes']:
            rec['scenes'].append(s)
    if sum(len(x) for x in ans) > rec['answer_len']:
        rec['steps'] = ans
        rec['answer_len'] = sum(len(x) for x in ans)
    for x in ext:
        if x not in rec['extras']:
            rec['extras'].append(x)
    if it['prov'] and not rec['provenance']:
        rec['provenance'] = clean_text(it['prov'])
    if it['quote'] and len(it['quote']) > len(rec['quote']):
        rec['quote'] = clean_text(it['quote'])
    if it['evidence'] and len(it['evidence']) > len(rec['evidence']):
        rec['evidence'] = clean_text(it['evidence'])
    for u in it['urls']:
        if u not in rec['urls']:
            rec['urls'].append(u)

TOPICS = []
for i, (key, r) in enumerate(sorted(catalog.items(), key=lambda kv: (kv[0][0], kv[0][1]))):
    if not r['questions']:
        r['questions'] = ['「%s」讲的是什么？原理、关键细节与常见追问分别在哪？' % r['title']]
    r['id'] = 'q%04d' % i
    r['moduleName'] = MODULE_SHORT.get(r['module'], MODULE_NAMES.get(r['module'], r['module']))
    r['group'] = GROUP_OF.get(r['module'], '其他')
    r['tracks'] = sorted(r['tracks'])
    r['directions'] = sorted(r['directions'])
    r['directionNames'] = [DIRECTION_NAMES.get(d, d) for d in r['directions']]
    for k in ('steps', 'extras', 'questions', 'scenes', 'urls', 'tracks', 'directions', 'directionNames'):
        if k in ('steps', 'extras', 'questions', 'scenes', 'urls'):
            r[k] = r[k][:8] if k == 'urls' else r[k]
    r.pop('answer_len', None)
    TOPICS.append(r)

LEVEL_COUNT = collections.Counter(t['level'] for t in TOPICS)
MODULE_COUNT = collections.Counter(t['module'] for t in TOPICS)
print('去重后考点:', len(TOPICS), '| 级别:', dict(LEVEL_COUNT))
print('移出的手撕代码条目:', dropped_module)
print('有答案骨架的考点:', sum(1 for t in TOPICS if t['steps']))
print('问法总数:', sum(len(t['questions']) for t in TOPICS))

# ---------------------------------------------------------------- 附加内容
PLAN = [
    ('第 1 周', '计算机网络 + 操作系统',
     'TCP 三次握手/四次挥手/TIME_WAIT/拥塞控制、HTTPS、epoll；进程线程协程、虚拟内存、死锁、IPC',
     '任何一道都能按「结论→原理→细节→追问」口述 90 秒'),
    ('第 2 周', 'MySQL + Redis',
     'B+ 树索引、事务与 MVCC、锁与日志；Redis 数据结构、持久化、穿透击穿雪崩、分布式锁',
     '画出索引结构图，讲清 MVCC 可见性判断与缓存三兄弟的区别'),
    ('第 3 周', '主力语言（按方向选一）',
     'Java：集合/并发/JVM/GC；C++：内存/多态/STL/智能指针；Go：GMP/channel/GC',
     '能讲清「为什么这么设计」而不只是背结论'),
    ('第 4 周', '机器学习 + 深度学习通用',
     '过拟合与正则、AUC/F1、BN vs LN、梯度消失爆炸、优化器、反向传播、损失函数',
     '手推一遍链式法则，说清 AdamW 与 Adam 的差别'),
    ('第 5 周', '大模型底座',
     'Transformer 与自注意力、位置编码、KV Cache、LoRA/QLoRA、量化与蒸馏、解码策略',
     '能把注意力复杂度、显存账、推理优化串成一条链'),
    ('第 6 周', 'AI 工程新考点',
     'RAG 全流程与评测、Agent 架构与工具调用、MCP、上下文工程、vLLM/连续批处理、灰度评测',
     '拿到任一场景题能套「九问模板」分层次作答'),
    ('第 7 周', '方向专攻 + 项目话术',
     '按选定方向补独占模块；HR 类：项目最难问题、量化收益、技术选型理由、职业规划',
     '写出 3 分钟项目稿，能抗住连续三层追问'),
    ('第 8 周', '冲刺复盘',
     'S 级速记卡每天过一遍，只看未打勾的题；补 A 级与错题',
     'S 级全部打勾，任一题能在 30 秒内开口'),
]

# 从 01 号文档取「重合度全景」表：哪些模块两侧都问、哪些等方向定了再攻
PENETRATION = []
_p = os.path.join(TXT, '01_开发算法重合高频必背.md')
if os.path.exists(_p):
    lines = open(_p, encoding='utf-8').read().splitlines()
    for i, ln in enumerate(lines):
        if ln.startswith('# 重合度全景'):
            for row in lines[i + 1:]:
                if row.startswith('<<ENDTABLE>>'):
                    break
                if row.startswith('| '):
                    cells = [c.strip() for c in row.strip('|').split('|')]
                    if len(cells) >= 7 and re.match(r'^[A-Z_]+$', cells[0]):
                        PENETRATION.append(dict(code=cells[0], name=cells[1], topics=cells[2],
                                                dev=cells[3], algo=cells[4], minv=cells[5], verdict=cells[6]))
            break

METHOD = [
    ('数据怎么来的', '全网 730 个去重来源、5276 条真实面经题目记录、1240 个归一化考点。'
     '频次 = 出现该考点的去重来源 URL 数（同一篇文章出现 30 次也只算 1 个来源），'
     '可用 scripts/analyze.py 与 analysis/report.md 复现。'),
    ('S / A / B 怎么分', 'S 级：开发侧 ≥4 个来源且算法侧 ≥4 个来源且合计 ≥8 —— 两岗通用，背了不白背；'
     'A 级：两侧各 ≥2、合计 ≥4；B 级：两侧都出现过但来源较少。全部是计数，没有主观加权。'),
    ('本册删了什么', '移除了「数据结构与算法（手撕代码）」整块（原文档 261 条记录、'
     '含 LeetCode 编号题、手写 LRU/快排/滑动窗口/二叉树等），以及散落在其他模块的手写类条目；'
     '常见问法里所有「手撕 / 手写 / LeetCode / 力扣 / 代码题」类刷题提示也已过滤。'
     '这类题靠刷题而不是背诵，请另用刷题平台安排。'),
    ('答案怎么用', '「答题骨架」是开口顺序，不是逐字稿。每题自己补一个项目里的例子；'
     '带「补」字的要点是来源没给答案时补写的通用要点，务必交叉验证一次。'),
    ('已知盲区', '知乎正文与小红书站内笔记受登录墙限制未能完整抓取（WebFetch 全部 403），'
     '这两个渠道改用浏览器读取正文，失败与替代路径在原始 04 号文档的「失败渠道」一节逐条列明。'
     '本册保留原 docx 作为存档，不删除原始文件。'),
]

DATA = dict(
    topics=TOPICS,
    modules=[dict(code=c, name=MODULE_SHORT.get(c, MODULE_NAMES.get(c, c)), group=g, count=MODULE_COUNT.get(c, 0))
             for g, codes in MODULE_GROUPS for c in codes if MODULE_COUNT.get(c, 0)],
    groups=[g for g, _ in MODULE_GROUPS],
    directions=[dict(code=k, name=v) for k, v in sorted(DIRECTION_NAMES.items())],
    levels=dict(LEVEL_COUNT),
    plan=PLAN,
    method=METHOD,
    penetration=PENETRATION,
    stats=dict(topics=len(TOPICS), questions=sum(len(t['questions']) for t in TOPICS),
               dropped=dropped_module, sources=730, records=5276,
               s=LEVEL_COUNT.get('S', 0), a=LEVEL_COUNT.get('A', 0), b=LEVEL_COUNT.get('B', 0)),
)

payload = json.dumps(DATA, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
with open(os.path.join(ROOT, '_tmp', 'handbook_data.json'), 'w', encoding='utf-8') as f:
    json.dump(DATA, f, ensure_ascii=False, indent=1)

# ---------------------------------------------------------------- HTML
HTML = r'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>八股背诵手册 · 只背需要理解的题</title>
<style>
:root{
  --bg:#f5f6fa; --surface:#fff; --surface2:#fafbfe; --text:#1b2130; --muted:#77809a;
  --line:#e6e9f2; --primary:#4f46e5; --primary-soft:#eef0ff; --shadow:0 2px 14px rgba(30,40,90,.06);
  --s:#e11d48; --s-bg:#fff0f3; --a:#c2740a; --a-bg:#fff6e6; --b:#2563eb; --b-bg:#eef4ff;
  --dev:#0e8f9e; --dev-bg:#e7f7f8; --algo:#7c3aed; --algo-bg:#f3edff; --other:#64748b; --other-bg:#f1f3f7;
  --radius:14px;
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--text);
  font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Microsoft YaHei","Hiragino Sans GB",sans-serif;
  font-size:14.5px;line-height:1.72;-webkit-font-smoothing:antialiased}
button,input,select{font-family:inherit;font-size:inherit;color:inherit}
a{color:var(--primary);text-decoration:none}
a:hover{text-decoration:underline}
code{font-family:"SFMono-Regular",Consolas,"Liberation Mono",Menlo,monospace;
  background:#f0f2fa;color:#3940a3;padding:1px 5px;border-radius:5px;font-size:.88em;
  word-break:break-word}
::-webkit-scrollbar{width:9px;height:9px}
::-webkit-scrollbar-thumb{background:#d3d8e6;border-radius:9px}
::-webkit-scrollbar-track{background:transparent}

/* ---------- layout ---------- */
.sidebar{position:fixed;left:0;top:0;bottom:0;width:266px;background:var(--surface);
  border-right:1px solid var(--line);display:flex;flex-direction:column;z-index:30}
.brand{padding:22px 20px 16px;border-bottom:1px solid var(--line)}
.brand h1{margin:0;font-size:18px;letter-spacing:.5px;font-weight:800;display:flex;align-items:center;gap:9px}
.brand .logo{width:30px;height:30px;border-radius:9px;background:linear-gradient(135deg,#5b53ee,#8b7cf6);
  display:grid;place-items:center;color:#fff;font-size:15px;font-weight:800;flex:none}
.brand p{margin:6px 0 0;font-size:11.5px;color:var(--muted);line-height:1.6}
.side-scroll{overflow-y:auto;padding:14px 12px 22px;flex:1}
.nav-title{font-size:10.5px;letter-spacing:1.4px;color:#9aa2b8;font-weight:700;
  margin:16px 10px 8px;text-transform:uppercase}
.nav-item{display:flex;align-items:center;gap:9px;width:100%;border:0;background:transparent;
  padding:8px 11px;border-radius:9px;cursor:pointer;text-align:left;font-size:13.5px;
  color:#48516b;transition:.15s}
.nav-item:hover{background:var(--surface2);color:var(--primary)}
.nav-item.active{background:var(--primary-soft);color:var(--primary);font-weight:700}
.nav-item .cnt{margin-left:auto;font-size:11px;color:#98a0b6;background:#f2f4f9;
  padding:1px 7px;border-radius:20px;font-variant-numeric:tabular-nums}
.nav-item.active .cnt{background:#fff;color:var(--primary)}
.nav-item .ico{width:17px;text-align:center;font-size:14px;opacity:.85;flex:none}
.nav-label{flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.progress-box{margin:14px 12px 4px;padding:14px;border:1px solid var(--line);
  border-radius:12px;background:var(--surface2)}
.progress-box .row{display:flex;justify-content:space-between;font-size:12px;color:var(--muted);margin-bottom:9px}
.progress-box b{color:var(--primary);font-size:15px}
.bar{height:7px;background:#e7eaf3;border-radius:9px;overflow:hidden}
.bar span{display:block;height:100%;background:linear-gradient(90deg,#5b53ee,#9b8cf8);border-radius:9px;transition:.3s}
.progress-box .tip{font-size:11px;color:#9aa2b8;margin-top:9px;line-height:1.5}

.main{margin-left:266px;min-height:100vh;padding:0 0 90px}
.topbar{position:sticky;top:0;z-index:20;background:rgba(245,246,250,.92);
  backdrop-filter:blur(12px);border-bottom:1px solid var(--line);padding:14px 34px;
  display:flex;gap:12px;align-items:center;flex-wrap:wrap}
.search{position:relative;flex:1;min-width:220px;max-width:520px}
.search input{width:100%;border:1px solid var(--line);background:#fff;border-radius:11px;
  padding:10px 14px 10px 38px;outline:none;box-shadow:var(--shadow);transition:.2s}
.search input:focus{border-color:#a8a2f5;box-shadow:0 0 0 3px rgba(79,70,229,.11)}
.search .mag{position:absolute;left:13px;top:50%;transform:translateY(-50%);color:#9aa2b8}
.search kbd{position:absolute;right:11px;top:50%;transform:translateY(-50%);font-size:10px;
  color:#a6adc0;background:#f4f6fb;border:1px solid var(--line);border-radius:5px;padding:1px 6px}
.tbtn{border:1px solid var(--line);background:#fff;border-radius:10px;padding:9px 13px;
  cursor:pointer;font-size:12.5px;color:#5a627c;white-space:nowrap;transition:.15s}
.tbtn:hover{border-color:#b9b3f5;color:var(--primary)}
.tbtn.on{background:var(--primary);border-color:var(--primary);color:#fff}
.wrap{max-width:1080px;margin:0 auto;padding:26px 34px 0}
.hamburger{display:none}

/* ---------- home ---------- */
.hero{background:linear-gradient(120deg,#4f46e5,#7c6cf0 55%,#9b8cf6);border-radius:20px;
  color:#fff;padding:34px 36px;position:relative;overflow:hidden;box-shadow:0 12px 30px rgba(79,70,229,.18)}
.hero:after{content:"";position:absolute;right:-70px;top:-90px;width:280px;height:280px;
  border-radius:50%;background:rgba(255,255,255,.09)}
.hero:before{content:"";position:absolute;right:80px;bottom:-130px;width:220px;height:220px;
  border-radius:50%;background:rgba(255,255,255,.07)}
.hero h2{margin:0 0 10px;font-size:27px;font-weight:800;letter-spacing:.5px;position:relative}
.hero p{margin:0;opacity:.93;max-width:660px;line-height:1.85;font-size:13.5px;position:relative}
.hero .pills{display:flex;gap:10px;flex-wrap:wrap;margin-top:20px;position:relative}
.hero .pill{background:rgba(255,255,255,.16);border:1px solid rgba(255,255,255,.25);
  padding:5px 13px;border-radius:20px;font-size:12px}
.hero .ctas{display:flex;gap:10px;margin-top:22px;position:relative;flex-wrap:wrap}
.hero .cta{border:0;background:#fff;color:#4f46e5;font-weight:800;font-size:12.5px;
  padding:9px 17px;border-radius:10px;cursor:pointer;box-shadow:0 4px 14px rgba(0,0,0,.1)}
.hero .cta.ghost{background:rgba(255,255,255,.15);color:#fff;border:1px solid rgba(255,255,255,.4)}
.stat-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-top:18px}
.stat{background:var(--surface);border:1px solid var(--line);border-radius:var(--radius);
  padding:17px 18px;box-shadow:var(--shadow)}
.stat .n{font-size:25px;font-weight:800;color:var(--primary);line-height:1.2;font-variant-numeric:tabular-nums}
.stat .l{font-size:11.5px;color:var(--muted);margin-top:4px}
.section{margin-top:30px}
.section > h3{font-size:16.5px;margin:0 0 14px;font-weight:800;display:flex;align-items:center;gap:9px}
.section > h3:before{content:"";width:4px;height:17px;border-radius:3px;background:var(--primary)}
.two-col{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.panel{background:var(--surface);border:1px solid var(--line);border-radius:var(--radius);
  padding:19px 21px;box-shadow:var(--shadow)}
.panel h4{margin:0 0 11px;font-size:14px;font-weight:800}
.panel p{margin:0 0 10px;color:#525b73;font-size:13px;line-height:1.85}
.panel ul{margin:0;padding-left:18px;color:#525b73;font-size:13px}
.panel li{margin:5px 0}
.flow{display:flex;gap:8px;flex-wrap:wrap;margin-top:6px}
.flow span{background:var(--primary-soft);color:var(--primary);border-radius:8px;
  padding:5px 11px;font-size:12px;font-weight:700}
.flow i{color:#a9a2f0;align-self:center;font-style:normal}
table{width:100%;border-collapse:collapse;font-size:12.8px;background:var(--surface);
  border-radius:var(--radius);overflow:hidden;box-shadow:var(--shadow);border:1px solid var(--line)}
th,td{padding:11px 13px;text-align:left;border-bottom:1px solid var(--line);vertical-align:top}
th{background:#f3f4fb;color:#4a5270;font-weight:700;font-size:12px;white-space:nowrap}
tr:last-child td{border-bottom:0}
td:first-child{white-space:nowrap;font-weight:700;color:var(--primary)}
.notice{background:#fff8ec;border:1px solid #f4dfb8;border-radius:12px;padding:14px 17px;
  font-size:12.8px;color:#7a5a20;line-height:1.8}

/* ---------- bank ---------- */
.filterbar{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin:2px 0 18px}
.chip{border:1px solid var(--line);background:#fff;border-radius:20px;padding:6px 13px;
  cursor:pointer;font-size:12.3px;color:#5d6580;transition:.15s;white-space:nowrap}
.chip:hover{border-color:#b9b3f5;color:var(--primary)}
.chip.on{background:var(--primary);color:#fff;border-color:var(--primary);font-weight:700}
select.sel{border:1px solid var(--line);background:#fff;border-radius:9px;padding:7px 10px;
  outline:none;font-size:12.5px;cursor:pointer;max-width:200px}
.result-line{font-size:12.5px;color:var(--muted);margin:0 0 14px;display:flex;
  justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px}
.result-line b{color:var(--text)}
.card{background:var(--surface);border:1px solid var(--line);border-radius:var(--radius);
  margin-bottom:14px;box-shadow:var(--shadow);overflow:hidden;transition:.18s}
.card:hover{box-shadow:0 6px 22px rgba(40,50,100,.09);border-color:#d9ddec}
.card.done{opacity:.62}
.card-head{display:flex;gap:13px;padding:16px 18px 13px;align-items:flex-start}
.tick{position:relative;flex:none;margin-top:3px;cursor:pointer}
.tick input{position:absolute;opacity:0;width:19px;height:19px;cursor:pointer}
.tick span{display:grid;place-items:center;width:19px;height:19px;border:1.7px solid #cbd2e2;
  border-radius:6px;color:#fff;font-size:12px;transition:.15s}
.tick input:checked + span{background:var(--primary);border-color:var(--primary)}
.tick input:checked + span:after{content:"✓"}
.head-main{flex:1;min-width:0}
.badges{display:flex;gap:6px;flex-wrap:wrap;margin-bottom:7px}
.lv{font-size:10.5px;font-weight:800;padding:2px 8px;border-radius:6px;letter-spacing:.3px}
.lv-S{background:var(--s-bg);color:var(--s)} .lv-A{background:var(--a-bg);color:var(--a)}
.lv-B{background:var(--b-bg);color:var(--b)} .lv-开发专属{background:var(--dev-bg);color:var(--dev)}
.lv-算法专属{background:var(--algo-bg);color:var(--algo)} .lv-方向考点{background:var(--other-bg);color:var(--other)}
.tag{font-size:10.5px;background:#f2f4fa;color:#7a839c;padding:2px 8px;border-radius:6px}
.card h3{margin:0;font-size:16.5px;font-weight:800;line-height:1.45;letter-spacing:.2px}
.card.done h3{text-decoration:line-through;text-decoration-color:#b7bdd0}
.meta{font-size:11.5px;color:var(--muted);margin-top:6px;display:flex;gap:12px;flex-wrap:wrap}
.meta em{font-style:normal;color:#59627e;font-weight:700}
.card-body{padding:0 18px 16px 50px}
.blk{margin-top:13px}
.blk-t{font-size:11.5px;font-weight:800;color:#79829b;letter-spacing:.8px;margin-bottom:7px;
  display:flex;align-items:center;gap:8px}
.blk-t:before{content:"";width:3px;height:11px;border-radius:2px;background:#c6cbe0}
.q-list{margin:0;padding:0;list-style:none}
.q-list li{position:relative;padding:6px 10px 6px 27px;background:var(--surface2);
  border:1px solid #eef0f7;border-radius:8px;margin-bottom:6px;font-size:13.2px;line-height:1.7;color:#2d3550}
.q-list li:before{content:attr(data-n);position:absolute;left:8px;top:8px;width:15px;height:15px;
  border-radius:50%;background:var(--primary-soft);color:var(--primary);font-size:9.5px;
  font-weight:800;display:grid;place-items:center}
.q-more{font-size:11.5px;color:var(--primary);cursor:pointer;background:none;border:0;padding:3px 0}
.ans-box{background:linear-gradient(180deg,#fbfbff,#f8f9fe);border:1px solid #eceefa;
  border-radius:11px;padding:13px 15px}
.steps{margin:0;padding:0;list-style:none;counter-reset:st}
.steps li{position:relative;padding:0 0 0 29px;margin-bottom:9px;font-size:13.2px;
  line-height:1.85;color:#333b56}
.steps li:last-child{margin-bottom:0}
.steps li:before{counter-increment:st;content:counter(st);position:absolute;left:0;top:3px;
  width:19px;height:19px;border-radius:6px;background:var(--primary);color:#fff;
  font-size:10.5px;font-weight:800;display:grid;place-items:center}
.reveal{width:100%;border:1px dashed #bcb6f2;background:#f7f6ff;color:var(--primary);
  border-radius:10px;padding:11px;cursor:pointer;font-size:12.5px;font-weight:700}
.reveal:hover{background:#efedff}
.hidden-ans .steps{display:none}
.hidden-ans .reveal{display:block}
.ans-box .reveal{display:none}
.hint{font-size:11.5px;color:#838da5;margin-bottom:9px;line-height:1.6}
.extra-box{margin-top:10px;background:#fbfcf7;border:1px solid #e9eede;border-left:3px solid #9db86a;
  border-radius:9px;padding:10px 13px;font-size:12.8px;color:#4c5740;line-height:1.85}
.extra-box b{font-size:10.5px;color:#7c9450;letter-spacing:1px;display:block;margin-bottom:4px}
.extra-box span{display:block;margin:3px 0}
.extra-box span:before{content:"· ";color:#9db86a;font-weight:800}
.details{margin-top:12px;border-top:1px dashed var(--line);padding-top:9px}
.details summary{cursor:pointer;font-size:12px;color:#8a92aa;list-style:none;outline:none}
.details summary:before{content:"▸ ";color:var(--primary)}
.details[open] summary:before{content:"▾ "}
.details .inner{padding:9px 2px 2px;font-size:12.5px;color:#5a627c;line-height:1.8}
.details .inner p{margin:0 0 7px}
.details .label{font-weight:800;color:#4a5270;margin-right:6px}
.src-links{display:flex;flex-wrap:wrap;gap:6px;margin-top:6px}
.src-links a{font-size:11px;background:#f2f4fa;border-radius:6px;padding:3px 8px;
  max-width:100%;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.scenes{display:flex;gap:5px;flex-wrap:wrap;margin-top:8px}
.scenes span{font-size:10.5px;background:#f3f4fb;color:#8790a8;border-radius:5px;padding:2px 7px}
.empty{text-align:center;padding:60px 20px;color:var(--muted)}
.empty .big{font-size:40px;margin-bottom:10px}
.loadmore{display:block;width:100%;max-width:320px;margin:22px auto;border:1px solid var(--line);
  background:#fff;border-radius:11px;padding:12px;cursor:pointer;color:var(--primary);font-weight:700}
.loadmore:hover{background:var(--primary-soft)}

/* ---------- flash cards ---------- */
.flash{display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:12px}
.fcard{background:#fff;border:1px solid var(--line);border-left:4px solid var(--s);
  border-radius:11px;padding:14px 16px;box-shadow:var(--shadow)}
.fcard h4{margin:0 0 8px;font-size:14px;font-weight:800;display:flex;gap:8px;align-items:center}
.fcard h4 .num{font-size:10.5px;color:var(--s);background:var(--s-bg);border-radius:5px;padding:1px 6px}
.fcard p{margin:0;font-size:12.4px;color:#555e78;line-height:1.85}
.fcard.done{opacity:.55}
.fcard .skeleton{font-size:12.4px;color:#3b4360}

.foot{text-align:center;color:#a2a9bd;font-size:11.5px;margin-top:40px;line-height:1.8}
.totop{position:fixed;right:22px;bottom:22px;width:40px;height:40px;border-radius:50%;
  border:1px solid var(--line);background:#fff;box-shadow:var(--shadow);cursor:pointer;
  color:var(--primary);font-size:17px;display:none;z-index:25}
.totop.show{display:block}
@media (max-width:960px){
  .sidebar{transform:translateX(-100%);transition:.25s;box-shadow:8px 0 30px rgba(0,0,0,.1)}
  .sidebar.open{transform:none}
  .main{margin-left:0}
  .hamburger{display:block}
  .wrap{padding:20px 18px 0}
  .topbar{padding:12px 18px}
  .stat-grid{grid-template-columns:repeat(2,1fr)}
  .two-col{grid-template-columns:1fr}
  .card-body{padding-left:16px}
}
@media print{
  .sidebar,.topbar,.totop,.loadmore,.q-more,.reveal{display:none!important}
  .main{margin:0}
  .card{break-inside:avoid;box-shadow:none}
  .hidden-ans .steps{display:block!important}
  .extra-box{display:block!important}
}
</style>
</head>
<body>
<aside class="sidebar" id="sidebar">
  <div class="brand">
    <h1><span class="logo">八</span> 八股背诵手册</h1>
    <p>只收需要背诵理解的题 · 刷题类已移出<br>730 来源 · 5276 条真实记录</p>
  </div>
  <div class="side-scroll" id="sideNav"></div>
  <div class="progress-box">
    <div class="row"><span>已背进度</span><span><b id="doneN">0</b> / <span id="totalN">0</span></span></div>
    <div class="bar"><span id="doneBar" style="width:0%"></span></div>
    <div class="tip">打勾会自动保存在本机浏览器，换设备不同步。</div>
  </div>
</aside>

<div class="main">
  <div class="topbar">
    <button class="tbtn hamburger" id="menuBtn">☰ 目录</button>
    <div class="search">
      <span class="mag">⌕</span>
      <input id="searchInput" type="search" placeholder="搜索考点、问法或答案关键词…" autocomplete="off">
      <kbd>/</kbd>
    </div>
    <button class="tbtn" id="quizBtn">🙈 自测模式</button>
    <button class="tbtn" id="undoneBtn">☐ 只看未背</button>
    <button class="tbtn" id="resetBtn" title="清空本机打勾记录">↺ 重置</button>
  </div>
  <div class="wrap" id="view"></div>
</div>
<button class="totop" id="totop" title="回到顶部">↑</button>

<script id="app-data" type="application/json">__DATA__</script>
<script>
(function(){
"use strict";
const D = JSON.parse(document.getElementById('app-data').textContent);
const T = D.topics, MODS = D.modules, GROUPS = D.groups, DIRS = D.directions;
const S = {view:'home', q:'', level:'all', module:'all', direction:'all',
           quiz:false, undone:false, sort:'level', page:1, pageSize:40};
const DONE_KEY='bagu.done.v2';
let done = {};
try{ done = JSON.parse(localStorage.getItem(DONE_KEY)||'{}'); }catch(e){ done={}; }
const save=()=>{ try{localStorage.setItem(DONE_KEY, JSON.stringify(done));}catch(e){} };

const LVORDER={'S':0,'A':1,'B':2,'开发专属':3,'算法专属':3,'方向考点':4};
const esc=s=>String(s==null?'':s).replace(/&/g,'&amp;').replace(/</g,'&lt;')
  .replace(/>/g,'&gt;').replace(/"/g,'&quot;').replace(/'/g,'&#39;');
/* 术语自动 code 化：中英混排时把英文标识符/复杂度/公式包起来 */
const TOKEN=/O\([^)]*\)|[A-Za-z_][A-Za-z0-9_.\/<>+\-*]*/g;
const STOP=new Set(['in','of','to','and','the','is','or','for','on','by','at','be','it','as','an','a','we','you','with','this','that','from','if','not','no','so','但','的']);
function fmt(s){
  let out='', last=0, m;
  s=String(s==null?'':s);
  TOKEN.lastIndex=0;
  while((m=TOKEN.exec(s))!==null){
    out+=esc(s.slice(last,m.index));
    const w=m[0];
    const plain=w.replace(/[.*\/<>+\-]/g,'');
    if(w.length>=2 && !/^\d+$/.test(w) && !STOP.has(w.toLowerCase()) && plain.length>=2)
      out+='<code>'+esc(w)+'</code>';
    else out+=esc(w);
    last=TOKEN.lastIndex;
  }
  return out+esc(s.slice(last));
}
const plain=s=>esc(s==null?'':s);
const lvClass=l=>'lv-'+l;
const lvText=l=>({'S':'S 级必背','A':'A 级进阶','B':'B 级扫盲','开发专属':'开发专属','算法专属':'算法专属','方向考点':'方向考点'}[l]||l);

/* ---------------- sidebar ---------------- */
function navHTML(){
  const lv=D.levels||{};
  const plain=S.view==='bank'&&S.level==='all'&&S.module==='all'&&S.direction==='all';
  const act=(v,level)=>{
    if(v==='home'||v==='flash'||v==='method') return S.view===v;
    if(v==='bank') return level==='all' ? plain
      : (S.view==='bank'&&S.level===level&&S.module==='all'&&S.direction==='all');
    return false;
  };
  const nav=[
    ['home','','⌂','总览与计划',''],
    ['bank','S','★','S 级必背',lv['S']||0],
    ['bank','A','◆','A 级进阶',lv['A']||0],
    ['bank','B','◇','B 级扫盲',lv['B']||0],
    ['bank','all','▤','全部考点',T.length],
    ['flash','','⚡','S 级速记卡',lv['S']||0],
    ['method','','ⓘ','口径与方法',''],
  ];
  let h='<div class="nav-title">背诵视图</div>';
  for(const [v,lvl,ico,label,cnt] of nav){
    h+=`<button class="nav-item ${act(v,lvl)?'active':''}" data-view="${v||'bank'}" ${lvl?`data-level="${lvl}"`:''}><span class="ico">${ico}</span><span class="nav-label">${label}</span>${cnt!==''?`<span class="cnt">${cnt}</span>`:''}</button>`;
  }
  h+='<div class="nav-title">按方向</div>';
  h+=`<button class="nav-item ${S.view==='bank'&&S.direction==='all'&&S.level==='all'&&S.module==='all'?'active':''}" data-view="bank" data-dir="all"><span class="ico">◈</span><span class="nav-label">全部方向</span></button>`;
  for(const d of DIRS){
    const n=T.filter(t=>t.directions.indexOf(d.code)>=0).length;
    if(!n) continue;
    h+=`<button class="nav-item ${S.view==='bank'&&S.direction===d.code?'active':''}" data-view="bank" data-dir="${d.code}" title="${esc(d.name)}"><span class="ico">›</span><span class="nav-label">${esc(d.name)}</span><span class="cnt">${n}</span></button>`;
  }
  for(const g of GROUPS){
    const ms=MODS.filter(m=>m.group===g);
    if(!ms.length) continue;
    h+=`<div class="nav-title">${esc(g)}</div>`;
    for(const m of ms){
      h+=`<button class="nav-item ${S.view==='bank'&&S.module===m.code?'active':''}" data-view="bank" data-module="${m.code}" title="${esc(m.name)}"><span class="ico">·</span><span class="nav-label">${esc(m.name)}</span><span class="cnt">${m.count}</span></button>`;
    }
  }
  return h;
}
function renderNav(){ document.getElementById('sideNav').innerHTML=navHTML(); }
function renderProgress(){
  const n=Object.keys(done).filter(k=>done[k]).length;
  document.getElementById('doneN').textContent=n;
  document.getElementById('totalN').textContent=T.length;
  document.getElementById('doneBar').style.width=(T.length?n/T.length*100:0).toFixed(1)+'%';
}

/* ---------------- views ---------------- */
function heroHTML(){
  const st=D.stats;
  return `<div class="hero">
    <h2>把要背的题，读成看得懂的样子</h2>
    <p>原来的 7 份 Word 又长又密：问法堆在一行、答案挤成一段。这里重排成「一题一卡」：
       问题单独列、答案拆成开口顺序、可隐藏答案自测、打勾自动记进度。
       纯刷题向的 LeetCode / 手撕代码题已从本册移出，只留需要背诵与理解的内容。</p>
    <div class="pills"><span class="pill">✅ 已移出 ${st.dropped} 条手撕代码记录</span>
      <span class="pill">🧩 ${st.sources} 个去重来源</span><span class="pill">📚 ${st.records} 条真实面经</span></div>
    <div class="ctas">
      <button class="cta" data-view="bank" data-level="S">从 S 级开始背 →</button>
      <button class="cta ghost" data-view="bank" data-level="all">浏览全部考点</button>
      <button class="cta ghost" data-view="flash">面试前看速记卡</button>
    </div>
  </div>
  <div class="stat-grid">
    <div class="stat"><div class="n">${st.topics}</div><div class="l">去重后的背诵考点</div></div>
    <div class="stat"><div class="n">${st.questions}</div><div class="l">清洗后的常见问法</div></div>
    <div class="stat"><div class="n">${st.s}</div><div class="l">S 级 · 两岗通用必背</div></div>
    <div class="stat"><div class="n">${st.a+st.b}</div><div class="l">A + B 级 · 按序推进</div></div>
  </div>`;
}
function homeHTML(){
  let h=heroHTML();
  h+=`<div class="section"><h3>怎么用这份手册</h3><div class="two-col">
    <div class="panel"><h4>① 按级别推进，不要跳级</h4>
      <p>S 级是开发侧与算法侧来源都 ≥4 的题，岗位没定也不会白背；A 级按模块顺序吃透；B 级留到面试前两周扫一遍要点。</p>
      <p>点卡片左上角的方框打勾，进度自动保存在本机。顶部可开「自测模式」先藏答案，自己开口说完再点开对照。</p></div>
    <div class="panel"><h4>② 一题怎么答才算会</h4>
      <p>骨架不是逐字稿。面试官验证的是原理链条，按这四层展开约 90 秒：</p>
      <div class="flow"><span>一句话结论</span><i>→</i><span>为什么这样设计</span><i>→</i><span>关键细节与边界</span><i>→</i><span>落到你的项目</span></div>
      <p style="margin-top:12px">每题自己补一个项目里的例子；带「补」的要点请再核对一次。</p></div>
  </div></div>`;
  h+=`<div class="section"><h3>8 周背诵计划（已剔除刷题周）</h3>
    <div class="notice">原计划第 1–2 周是手撕代码（DP / 链表 / LRU / TopK）。本册不收录刷题题，这两周改为从计算机基础起步；
      手撕请另行安排固定刷题时间，建议每天 1–2 题，不与背诵混在一起。</div>
    <table style="margin-top:14px"><thead><tr><th>周次</th><th>主题</th><th>背什么</th><th>验收标准</th></tr></thead><tbody>`;
  for(const p of D.plan) h+=`<tr><td>${esc(p[0])}</td><td><b>${esc(p[1])}</b></td><td>${fmt(p[2])}</td><td>${fmt(p[3])}</td></tr>`;
  h+=`</tbody></table></div>`;
  h+=`<div class="section"><h3>三档级别怎么来的</h3><div class="two-col">
    <div class="panel"><h4>全部是计数，没有主观加权</h4><ul>
      <li><b>S 级</b>：开发侧 ≥4 来源 且 算法侧 ≥4 来源 且 合计 ≥8</li>
      <li><b>A 级</b>：两侧各 ≥2、合计 ≥4</li>
      <li><b>B 级</b>：两侧都出现过，但来源较少</li>
      <li><b>方向专属</b>：只在开发侧或算法侧出现，方向定了再攻</li></ul></div>
    <div class="panel"><h4>本册做了哪些整理</h4><ul>
      <li>7 份 Word 合并去重，同一考点只留一张卡</li>
      <li>问法从「一长串分号」拆成独立可读的问题</li>
      <li>答案从密集长段拆成编号的开口顺序</li>
      <li>技术术语自动等宽标注，扫读更快</li>
      <li>来源 / 公司 / 原始链接收进折叠区，不挡正文</li></ul></div>
  </div></div>`;
  h+=footHTML();
  return h;
}
function methodHTML(){
  let h=`<div class="section" style="margin-top:4px"><h3>口径、证据与已知盲区</h3>`;
  for(const [t,b] of D.method){
    h+=`<div class="panel" style="margin-bottom:12px"><h4>${esc(t)}</h4><p style="margin:0">${fmt(b)}</p></div>`;
  }
  h+=`<div class="panel"><h4>原 Word 文档保留在 docs/</h4>
    <p style="margin:0">没有删除任何 docx：它们是数据来源与证据存档，本 HTML 是面向阅读的重写版。
    需要查某题出处、看完整频次榜或失败渠道清单时，再回到 04 号文档即可。</p></div></div>`;
  if(D.penetration && D.penetration.length){
    h+=`<div class="section"><h3>模块级渗透 · 先看这张表再决定投入</h3>
      <p style="font-size:12.8px;color:var(--muted);margin:-4px 0 12px">两侧数字都高 = 现在就开始背；只有一侧高 = 等方向定了再攻。DSALGO（手撕代码）已从本册移出。</p>
      <table><thead><tr><th>模块</th><th>名称</th><th>考点数</th><th>开发侧来源</th><th>算法侧来源</th><th>判定</th></tr></thead><tbody>`;
    for(const p of D.penetration){
      const dim=(p.code==='DSALGO')?' style="opacity:.45"':'';
      h+=`<tr${dim}><td>${esc(p.code)}</td><td>${esc(p.name)}</td><td>${esc(p.topics)}</td>
        <td>${esc(p.dev)}</td><td>${esc(p.algo)}</td><td>${esc(p.verdict)}</td></tr>`;
    }
    h+=`</tbody></table></div>`;
  }
  h+=footHTML(); return h;
}
function footHTML(){ return `<div class="foot">八股背诵手册 · 由 docs/ 下的 7 份 Word 重写生成<br>
  频次数字来自 730 个去重来源的统计，答案骨架来自采集原文压缩，请结合项目经验二次验证</div>`; }

/* ---------------- filtering ---------------- */
function filtered(){
  const q=S.q.trim().toLowerCase();
  let arr=T.filter(t=>{
    if(S.level==='S'||S.level==='A'||S.level==='B'){ if(t.level!==S.level) return false; }
    if(S.direction!=='all'&&t.directions.indexOf(S.direction)<0) return false;
    if(S.module!=='all'&&t.module!==S.module) return false;
    if(S.level==='dev'&&t.level!=='开发专属') return false;
    if(S.level==='algo'&&t.level!=='算法专属') return false;
    if(S.undone&&done[t.id]) return false;
    if(q){
      const hay=(t.title+' '+t.moduleName+' '+t.group+' '+t.questions.join(' ')+' '+
                 t.steps.join(' ')+' '+t.extras.join(' ')).toLowerCase();
      if(hay.indexOf(q)<0) return false;
    }
    return true;
  });
  if(S.sort==='freq') arr.sort((a,b)=>b.src-a.src||LVORDER[a.level]-LVORDER[b.level]);
  else if(S.sort==='module') arr.sort((a,b)=>a.module.localeCompare(b.module)||LVORDER[a.level]-LVORDER[b.level]||b.src-a.src);
  else arr.sort((a,b)=>LVORDER[a.level]-LVORDER[b.level]||b.src-a.src||a.title.localeCompare(b.title));
  return arr;
}
function filterBar(){
  const lv=[['all','全部级别'],['S','S 必背'],['A','A 进阶'],['B','B 扫盲'],['dev','开发专属'],['algo','算法专属']];
  let h='<div class="filterbar">';
  for(const [k,l] of lv) h+=`<button class="chip ${S.level===k?'on':''}" data-level="${k}">${l}</button>`;
  h+=`<select class="sel" id="moduleSel"><option value="all">全部模块</option>`;
  let g='';
  for(const m of MODS){
    if(m.group!==g){ if(g) h+='</optgroup>'; g=m.group; h+=`<optgroup label="${esc(g)}">`; }
    h+=`<option value="${m.code}" ${S.module===m.code?'selected':''}>${esc(m.name)} (${m.count})</option>`;
  }
  if(g) h+='</optgroup>';
  h+=`</select><select class="sel" id="sortSel">
    <option value="level" ${S.sort==='level'?'selected':''}>按级别排序</option>
    <option value="freq" ${S.sort==='freq'?'selected':''}>按来源频次排序</option>
    <option value="module" ${S.sort==='module'?'selected':''}>按模块排序</option></select>`;
  h+='</div>';
  return h;
}
function cardHTML(t,idx){
  const qshow=t.questions.slice(0,5), rest=t.questions.slice(5);
  let h=`<article class="card ${done[t.id]?'done':''}" data-id="${t.id}">
    <div class="card-head">
      <label class="tick" title="标记已背"><input type="checkbox" data-tick="${t.id}" ${done[t.id]?'checked':''}><span></span></label>
      <div class="head-main">
        <div class="badges"><span class="lv ${lvClass(t.level)}">${lvText(t.level)}</span>
          <span class="tag">${esc(t.moduleName)}</span>
          ${t.tracks.map(x=>`<span class="tag">${esc(x)}</span>`).join('')}</div>
        <h3>${esc(t.title)}</h3>
        <div class="meta"><span><em>${t.src}</em> 个去重来源</span>
          <span>开发 <em>${t.dev}</em> / 算法 <em>${t.algo}</em></span>
          ${t.hot?`<span>自标高频 <em>${t.hot}</em> 次</span>`:''}
          ${t.directionNames.length?`<span>${esc(t.directionNames.slice(0,2).join(' · '))}${t.directionNames.length>2?' 等':''}</span>`:''}</div>
      </div>
    </div>
    <div class="card-body">
      <div class="blk"><div class="blk-t">常见问法 · ${t.questions.length} 种</div>
        <ul class="q-list">${qshow.map((q,i)=>`<li data-n="${i+1}">${fmt(q)}</li>`).join('')}</ul>
        ${rest.length?`<button class="q-more" data-more="${t.id}">展开另外 ${rest.length} 种问法 ▾</button>
          <ul class="q-list" id="more-${t.id}" style="display:none">${rest.map((q,i)=>`<li data-n="${i+6}">${fmt(q)}</li>`).join('')}</ul>`:''}
        ${t.scenes.length?`<div class="scenes">${t.scenes.slice(0,4).map(s=>`<span>${esc(s)}</span>`).join('')}</div>`:''}
      </div>
      <div class="blk"><div class="blk-t">答题骨架 · 按顺序开口</div>
        <div class="hint">先一句话给结论，再讲原理，补关键细节与边界，最后落到自己的项目例子。</div>
        <div class="ans-box ${S.quiz?'hidden-ans':''}">
          <button class="reveal" data-reveal="${t.id}">🙈 先自己说一遍，再点开答案对照 ▾</button>
          ${t.steps.length?`<ol class="steps">${t.steps.map(s=>`<li>${fmt(s)}</li>`).join('')}</ol>`
            :`<div class="hint" style="margin:0">来源只给了题目没有答案骨架，请自行补充并验证。</div>`}
        </div>
        ${t.extras.length?`<div class="extra-box" style="${S.quiz?'display:none':''}"><b>补充要点 · 换个来源的说法</b>${t.extras.slice(0,5).map(x=>`<span>${fmt(x)}</span>`).join('')}</div>`:''}
      </div>`;
  const hasExtra=t.quote||t.evidence||t.provenance||t.urls.length;
  if(hasExtra){
    h+=`<details class="details"><summary>面经原话与来源证据</summary><div class="inner">`;
    if(t.quote) h+=`<p><span class="label">面经原话</span>${fmt(t.quote)}</p>`;
    if(t.provenance) h+=`<p><span class="label">答案出处</span>${fmt(t.provenance)}</p>`;
    if(t.evidence) h+=`<p><span class="label">证据</span>${fmt(t.evidence)}</p>`;
    if(t.urls.length){
      h+=`<p><span class="label">原始链接</span></p><div class="src-links">`+
        t.urls.map(u=>`<a href="${esc(u)}" target="_blank" rel="noopener" title="${esc(u)}">${esc(u.replace(/^https?:\/\//,'').slice(0,42))}</a>`).join('')+`</div>`;
    }
    h+=`</div></details>`;
  }
  h+=`</div></article>`;
  return h;
}
function bankHTML(){
  const arr=filtered();
  let h=`<div class="section" style="margin-top:4px"><h3>${viewTitle()}</h3>`;
  h+=filterBar();
  h+=`<div class="result-line"><span>共 <b>${arr.length}</b> 个考点${S.q?` · 关键词「<b>${esc(S.q)}</b>」`:''}${S.quiz?' · 自测模式已开启':''}</span>
      <span>S→A→B 按通用程度排序，数字为去重来源数</span></div>`;
  if(!arr.length){
    h+=`<div class="empty"><div class="big">🔍</div>没有匹配的考点，换个关键词或清除筛选试试。</div>`;
  }else{
    const show=arr.slice(0,S.page*S.pageSize);
    h+=`<div id="cards">${show.map((t,i)=>cardHTML(t,i)).join('')}</div>`;
    if(show.length<arr.length) h+=`<button class="loadmore" id="loadmore">继续加载（还有 ${arr.length-show.length} 题）</button>`;
  }
  h+=`</div>`+footHTML();
  return h;
}
function flashHTML(){
  const arr=T.filter(t=>t.level==='S').sort((a,b)=>b.src-a.src);
  let h=`<div class="section" style="margin-top:4px"><h3>S 级速记卡 · 一题一行开口骨架</h3>
    <div class="notice">面试前 3 天用：只看这一行能不能开口说完整；说不出就回到卡片看完整骨架。</div>
    <div class="flash" style="margin-top:16px">`;
  for(let i=0;i<arr.length;i++){
    const t=arr[i];
    const sk=t.steps.slice(0,3).map(s=>s.length>62?s.slice(0,62)+'…':s).join(' → ')||'（来源未给答案，需自行补充）';
    h+=`<div class="fcard ${done[t.id]?'done':''}">
      <h4><span class="num">${String(i+1).padStart(2,'0')}</span>
        <label class="tick" style="margin:0"><input type="checkbox" data-tick="${t.id}" ${done[t.id]?'checked':''}><span></span></label>
        ${esc(t.title)}</h4>
      <p class="skeleton">${plain(sk)}</p></div>`;
  }
  h+=`</div></div>`+footHTML();
  return h;
}
function viewTitle(){
  if(S.module!=='all'){ const m=MODS.find(x=>x.code===S.module); return '模块 · '+(m?m.name:S.module); }
  if(S.direction!=='all'){ const d=DIRS.find(x=>x.code===S.direction); return '方向专题 · '+(d?d.name:S.direction); }
  if(S.level==='S') return 'S 级必背 · 两岗通用底座';
  if(S.level==='A') return 'A 级进阶 · 按模块吃透';
  if(S.level==='B') return 'B 级扫盲 · 考前速览';
  if(S.level==='dev') return '开发专属考点';
  if(S.level==='algo') return '算法专属考点';
  return '全部背诵考点';
}
function render(keepScroll){
  const y=window.scrollY;
  const v=document.getElementById('view');
  if(S.view==='home') v.innerHTML=homeHTML();
  else if(S.view==='method') v.innerHTML=methodHTML();
  else if(S.view==='flash') v.innerHTML=flashHTML();
  else v.innerHTML=bankHTML();
  renderNav(); renderProgress();
  document.getElementById('quizBtn').classList.toggle('on',S.quiz);
  document.getElementById('undoneBtn').classList.toggle('on',S.undone);
  if(keepScroll) window.scrollTo(0,y); else window.scrollTo(0,0);
}

/* ---------------- events ---------------- */
document.addEventListener('click',e=>{
  const nav=e.target.closest('[data-view]');
  if(nav){
    const v=nav.dataset.view;
    S.page=1; S.q=''; document.getElementById('searchInput').value='';
    if(v==='home'||v==='flash'||v==='method'){
      S.view=v; S.level='all'; S.module='all'; S.direction='all';
    }else{
      S.view='bank';
      S.level=nav.dataset.level||'all';
      S.direction=nav.dataset.dir!==undefined?nav.dataset.dir:'all';
      S.module=nav.dataset.module!==undefined?nav.dataset.module:'all';
    }
    document.getElementById('sidebar').classList.remove('open');
    render(); return;
  }
  const chip=e.target.closest('[data-level]');
  if(chip){ S.level=chip.dataset.level; S.page=1; S.view='bank'; render(); return; }
  const more=e.target.closest('[data-more]');
  if(more){ const el=document.getElementById('more-'+more.dataset.more); el.style.display=el.style.display==='none'?'':'none';
    more.textContent=el.style.display==='none'?'展开另外 '+el.children.length+' 种问法 ▾':'收起 ▴'; return; }
  const rev=e.target.closest('[data-reveal]');
  if(rev){
    const box=rev.closest('.ans-box'); box.classList.remove('hidden-ans');
    const ex=box.parentElement.querySelector('.extra-box'); if(ex) ex.style.display='';
    return;
  }
  if(e.target.id==='loadmore'){ S.page++; render(true); return; }
  if(e.target.id==='menuBtn'){ document.getElementById('sidebar').classList.toggle('open'); return; }
  if(e.target.id==='quizBtn'){ S.quiz=!S.quiz; render(); return; }
  if(e.target.id==='undoneBtn'){ S.undone=!S.undone; S.page=1; render(); return; }
  if(e.target.id==='resetBtn'){
    if(confirm('确定清空本机所有打勾记录？此操作不可撤销。')){ done={}; save(); render(); }
    return;
  }
});
document.addEventListener('change',e=>{
  if(e.target.dataset.tick){
    const id=e.target.dataset.tick;
    if(e.target.checked) done[id]=1; else delete done[id];
    save(); renderProgress();
    const card=e.target.closest('.card'); if(card) card.classList.toggle('done',e.target.checked);
    const fc=e.target.closest('.fcard'); if(fc) fc.classList.toggle('done',e.target.checked);
    return;
  }
  if(e.target.id==='moduleSel'){ S.module=e.target.value; S.page=1; render(); return; }
  if(e.target.id==='sortSel'){ S.sort=e.target.value; S.page=1; render(); return; }
});
let timer=null;
document.getElementById('searchInput').addEventListener('input',e=>{
  clearTimeout(timer);
  timer=setTimeout(()=>{ S.q=e.target.value; S.page=1;
    if(S.view!=='bank'){ S.view='bank'; S.level='all'; S.module='all'; S.direction='all'; }
    render();
  },220);
});
document.addEventListener('keydown',e=>{
  if(e.key==='/' && document.activeElement.id!=='searchInput'){
    e.preventDefault(); document.getElementById('searchInput').focus();
  }
  if(e.key==='Escape'){ document.getElementById('sidebar').classList.remove('open'); }
});
window.addEventListener('scroll',()=>{
  document.getElementById('totop').classList.toggle('show',window.scrollY>500);
});
document.getElementById('totop').addEventListener('click',()=>window.scrollTo({top:0,behavior:'smooth'}));
render();
})();
</script>
</body>
</html>
'''
HTML = HTML.replace('__DATA__', payload)
with open(OUT, 'w', encoding='utf-8') as f:
    f.write(HTML)
print('生成:', OUT, '| 大小 %.2f MB' % (os.path.getsize(OUT) / 1024 / 1024))
