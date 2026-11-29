# -*- coding: utf-8 -*-
"""内联 SVG 小工具，统一图解风格。"""

def svg(w, h, body, label=""):
    return (f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{label}" '
            f'style="display:block;width:100%;height:auto;margin-top:6px">'
            f'<defs><marker id="ar" markerWidth="9" markerHeight="9" refX="7" refY="2.6" orient="auto">'
            f'<path d="M0,0 L7,2.6 L0,5.2 Z" fill="#64748b"></path></marker></defs>'
            f'{body}</svg>')

F = "font-family='-apple-system,Segoe UI,PingFang SC,Microsoft YaHei,sans-serif'"

def T(x, y, s, size=12, fill="#334155", anchor="middle", weight="400"):
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" '
            f'font-weight="{weight}" {F}>{s}</text>')

def R(x, y, w, h, fill="#f1f5f9", stroke="#cbd5e1", rx=8, sw=1.4):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"></rect>'

def L(x1, y1, x2, y2, stroke="#64748b", sw=1.5, dash=None, mark=True):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    m = ' marker-end="url(#ar)"' if mark else ''
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="{sw}"{d}{m}></line>'

def P(d, stroke="#64748b", sw=1.5, mark=True, dash=None):
    da = f' stroke-dasharray="{dash}"' if dash else ''
    m = ' marker-end="url(#ar)"' if mark else ''
    return f'<path d="{d}" fill="none" stroke="{stroke}" stroke-width="{sw}"{da}{m}></path>'
