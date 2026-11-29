# -*- coding: utf-8 -*-
"""知识脉络图解（SVG）。风格与 content/_svg_util 保持一致。
- 大模型推理：手绘 3 张（vein_infer 总图 / vein_kv / vein_gqa）
- 其余 7 条：overview() 自动生成总图（根 + 分支卡片）
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "content"))
from _svg_util import svg, T, R, L, P
from c_vein import VEINS

D = {}

# ---------- 1. 大模型推理 · 脉络总图 ----------
_cards = [
    (20,  "① 推理在算什么", ["逐 token 自回归", "Q × 历史 K/V", "复杂度 O(n²)"], "#dc2626"),
    (165, "② 两阶段",       ["prefill：算力受限", "decode：带宽受限", "优化手段分开"], "#c2740a"),
    (310, "③ KV Cache",     ["O(n²)→O(n) 追加", "MHA→MQA→GQA→MLA", "PagedAttention / 量化"], "#16a34a"),
    (455, "④ 系统层",       ["连续批处理", "投机解码 / PD 分离", "TP·PP·DP 并行"], "#2563eb"),
    (600, "⑤ 数值层",       ["量化 INT8/INT4/FP8", "算子融合 / CUDA Graph", "混合精度 BF16/FP8"], "#7c3aed"),
    (745, "⑥ 工程观测",     ["定位 CPU/GPU 瓶颈", "profiling / 火焰图", "MFU · P99 长尾"], "#0e8f9e"),
]
_body = (
    R(250, 18, 400, 76, "#eef0ff", "#a5a0f0", 12)
    + T(450, 50, "大模型推理", 18, "#4f46e5", weight="800")
    + T(450, 75, "在「带宽 / 算力 / 显存」三角约束下，把逐 token 自回归生成做得又快又省", 11.5, "#6b63c8")
    + P("M450,94 L450,120", mark=False)
    + L(87, 120, 812, 120, "#c6cbe0", 1.2, mark=False)
)
for x, name, lines, color in _cards:
    _body += R(x, 150, 135, 150, "#f8fafc", "#e2e8f0")
    _body += T(x + 67, 178, name, 11.5, "#334155", weight="700")
    for i, ln in enumerate(lines):
        _body += T(x + 67, 208 + i * 26, ln, 10, "#475569")
    _body += P("M%d,120 L%d,150" % (x + 67, x + 67), mark=False)
_body += T(450, 342, "读法：顶端是最抽象的本质，逐层向下到具体考点；读到具体题看不懂时，顺着树往上看抽象讲解", 11, "#94a3b8")
D["vein_infer"] = svg(900, 370, _body, "大模型推理知识脉络总图")

# ---------- 2. KV Cache：把「重算前缀」变成「追加」 ----------
_body = (
    T(450, 24, "KV Cache：把「重算前缀」变成「追加」", 14, "#334155", weight="700")
    + T(225, 56, "没有 Cache：每步重算整个前缀", 12, "#dc2626", weight="700")
    + R(60, 82, 70, 40, "#fff0f3", "#fda4af") + T(95, 107, "t1", 12, "#be123c")
    + R(165, 82, 70, 40, "#fff0f3", "#fda4af") + T(200, 107, "t2", 12, "#be123c")
    + R(270, 82, 70, 40, "#fff0f3", "#fda4af") + T(305, 107, "t3", 12, "#be123c")
    + P("M305,122 C305,150 95,150 95,128", "#f87171", 1.2, mark=False)
    + P("M305,122 C305,158 200,158 200,126", "#f87171", 1.2, mark=False)
    + P("M305,122 L305,128", "#f87171", 1.2, mark=False)
    + T(225, 178, "第 3 步要重算 t1~t3 的 K/V", 10.5, "#64748b")
    + T(225, 200, "总计算量 O(n²)", 11, "#dc2626", weight="700")
    + T(675, 56, "有 Cache：只算新 token，再追加", 12, "#16a34a", weight="700")
    + R(500, 82, 210, 40, "#f0fdf4", "#86efac") + T(605, 107, "历史 K/V 缓存（t1, t2）", 11, "#15803d")
    + R(740, 82, 70, 40, "#fffbeb", "#fcd34d") + T(775, 107, "t3", 12, "#b45309")
    + L(740, 102, 710, 102, "#16a34a", 1.6)
    + T(675, 178, "第 3 步只算 t3 的 K/V，追加到缓存", 10.5, "#64748b")
    + T(675, 200, "解码变成 O(n)", 11, "#16a34a", weight="700")
    + R(60, 228, 780, 58, "#f8fafc", "#e2e8f0", 10)
    + T(450, 252, "KV Cache 大小 = 2 × 层数 × KV 头数 × head_dim × 序列长度 × batch", 12, "#334155", weight="700")
    + T(450, 278, "长上下文时它比权重还大 → 省 KV 头、分页管理、KV 量化成为关键", 11, "#64748b")
)
D["vein_kv"] = svg(900, 320, _body, "KV Cache 原理")

# ---------- 3. 省 KV 头：MHA → MQA → GQA → MLA ----------
_cols = [
    (20,  "MHA", 4, "KV 头 4 · 最费显存", "#64748b"),
    (240, "MQA", 1, "KV 头 1 · 最省但掉点", "#dc2626"),
    (460, "GQA", 2, "KV 头 2 · 主流折中", "#16a34a"),
    (680, "MLA", 1, "低秩压缩 · DeepSeek", "#7c3aed"),
]
_body = T(450, 24, "省 KV 头：MHA → MQA → GQA → MLA", 14, "#334155", weight="700")
for x, name, nkv, note, color in _cols:
    _body += R(x, 40, 200, 290, "#f8fafc", "#e2e8f0")
    _body += T(x + 100, 66, name, 14, color, weight="800")
    qpos = [(x + 24, 84), (x + 70, 84), (x + 24, 120), (x + 70, 120)]
    for qx, qy in qpos:
        _body += R(qx, qy, 36, 26, "#eef0ff", "#a5a0f0", 6)
    _body += T(x + 100, 168, "Q 头 × 4", 10, "#6b63c8")
    if name == "MHA":
        kvpos = [(x + 8, 200), (x + 52, 200), (x + 96, 200), (x + 140, 200)]
        for kx, ky in kvpos:
            _body += R(kx, ky, 36, 26, "#f0fdf4", "#86efac", 6)
    elif name == "GQA":
        kvpos = [(x + 26, 200), (x + 94, 200)]
        for kx, ky in kvpos:
            _body += R(kx, ky, 60, 26, "#f0fdf4", "#86efac", 6)
    elif name == "MLA":
        _body += R(x + 34, 200, 92, 26, "#f3edff", "#c4b5fd", 6)
        _body += T(x + 80, 218, "低秩隐向量", 10, "#7c3aed")
        kvpos = [(x + 80, 200)]
    else:
        _body += R(x + 44, 200, 72, 26, "#f0fdf4", "#86efac", 6)
        kvpos = [(x + 80, 200)]
    qb = [(qx + 18, qy + 26) for qx, qy in qpos]
    if name == "MHA":
        for (qx, qy), (kx, ky) in zip(qb, kvpos):
            _body += L(qx, qy, kx + 18, ky, "#94a3b8", 1.1, mark=False)
    elif name == "GQA":
        _body += L(qb[0][0], qb[0][1], kvpos[0][0] + 30, kvpos[0][1], "#94a3b8", 1.1, mark=False)
        _body += L(qb[1][0], qb[1][1], kvpos[0][0] + 30, kvpos[0][1], "#94a3b8", 1.1, mark=False)
        _body += L(qb[2][0], qb[2][1], kvpos[1][0] + 30, kvpos[1][1], "#94a3b8", 1.1, mark=False)
        _body += L(qb[3][0], qb[3][1], kvpos[1][0] + 30, kvpos[1][1], "#94a3b8", 1.1, mark=False)
    else:
        for qx, qy in qb:
            _body += L(qx, qy, kvpos[0][0] + (30 if name == "GQA" else 36), kvpos[0][1], "#94a3b8", 1.1, mark=False)
    _body += T(x + 100, 256, note, 10, color, weight="700")
    _body += T(x + 100, 276, "（Q 头不变）", 9, "#94a3b8")
_body += T(450, 312, "省的是 KV 头，不是 Q 头", 11, "#334155", weight="700")
_body += T(450, 330, "KV Cache ∝ KV 头数，Q 头用完即弃", 10, "#64748b")
D["vein_gqa"] = svg(900, 345, _body, "MHA MQA GQA MLA 对比")


# ---------- 通用总图生成器 ----------
def overview(vein):
    """根节点 + 分支卡片（short + 前几个子节点名）+ 连线。"""
    name, tagline, branches = vein["name"], vein["tagline"], vein["branches"]
    n = len(branches)
    W = 900
    gap = 10
    cw = min(158, (W - 40 - gap * (n - 1)) // n)
    total = n * cw + (n - 1) * gap
    x0 = (W - total) // 2
    body = (
        R(W // 2 - 200, 16, 400, 72, "#eef0ff", "#a5a0f0", 12)
        + T(W // 2, 46, name, 17, "#4f46e5", weight="800")
        + T(W // 2, 71, tagline, 11, "#6b63c8")
        + P("M%d,88 L%d,112" % (W // 2, W // 2), mark=False)
        + L(x0 + cw // 2, 112, x0 + total - cw // 2, 112, "#c6cbe0", 1.2, mark=False)
    )
    for i, b in enumerate(branches):
        x = x0 + i * (cw + gap)
        body += R(x, 140, cw, 150, "#f8fafc", "#e2e8f0")
        body += T(x + cw // 2, 166, b.get("short", b["name"]), 11.5, "#334155", weight="700")
        kws = [c["name"][:12] for c in b.get("children", [])][:3]
        for j, kw in enumerate(kws):
            body += T(x + cw // 2, 194 + j * 24, kw, 9.5, "#475569")
        body += P("M%d,112 L%d,140" % (x + cw // 2, x + cw // 2), mark=False)
    body += T(W // 2, 322, "读法：顶端是最抽象的本质，逐层向下到具体考点；读到具体题看不懂时，顺着树往上看抽象讲解", 11, "#94a3b8")
    return svg(W, 350, body, name + "知识脉络总图")


for _v in VEINS:
    if _v["id"] == "infer":
        continue
    D[_v["diagram"]] = overview(_v)
