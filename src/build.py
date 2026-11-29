# -*- coding: utf-8 -*-
"""把内容改造合并进 bagu-handbook/index.html。"""
import json, io, os, sys, importlib

BASE = os.path.dirname(os.path.abspath(__file__))   # .../bagu-handbook/src
ROOT = os.path.dirname(BASE)                        # .../bagu-handbook
SRC = os.path.join(BASE, "original-index.html")
OUT = os.path.join(ROOT, "index.html")
sys.path.insert(0, os.path.join(BASE, "content"))
sys.path.insert(0, os.path.join(BASE, "content_ab"))
sys.path.insert(0, os.path.join(BASE, "content_vein"))

# ---------- 1. 加载内容 ----------
content = {}
for m in ["c_os","c_net","c_db","c_dl","c_nlp","c_aieng","c_cpp","c_go_math_ml","c_infer","c_hr","c_iq"]:
    mod = importlib.import_module(m)
    content.update(mod.C)
for m in ["c_A1","c_A2","c_A3","c_B1","c_B2","c_B3","c_B4","c_B5","c_D1","c_D2","c_D3","c_D4","c_E1","c_E2","c_E3","c_E4"]:
    mod = importlib.import_module(m)
    content.update(mod.C)

diagrams = {}
for m in ["diag_a","diag_b","diag_c"]:
    mod = importlib.import_module(m)
    diagrams.update(mod.D)

import c_vein, diag_vein
VEINS = c_vein.VEINS
VEIN_INDEX = c_vein.VEIN_INDEX
vein_diagrams = diag_vein.D

# 考点 -> 脉络路径 的反向索引（取第一个匹配）
topic_vein = {}
for _v in VEINS:
    for _b in _v.get("branches", []):
        for _c in _b.get("children", []):
            for _tid in _c.get("topics", []):
                if _tid not in topic_vein:
                    topic_vein[_tid] = {"vein": _v["id"], "veinName": _v["name"],
                                        "branch": _b["id"], "branchName": _b["name"],
                                        "child": _c["name"]}

# ---------- 2. 读取原 HTML 与数据 ----------
html = io.open(SRC, encoding="utf-8").read()
start = html.index('<script id="app-data" type="application/json">') + len('<script id="app-data" type="application/json">')
end = html.index('</script>', start)
data = json.loads(html[start:end])
topics = data["topics"]

# ---------- 3. 校验覆盖率 ----------
s_ids = [t["id"] for t in topics if t.get("level") in ("S", "A", "B", "开发专属", "算法专属")]
missing = [i for i in s_ids if i not in content]
extra = [i for i in content if i not in s_ids]
assert not missing, "missing content: %s" % missing
assert not extra, "extra content: %s" % extra
print("coverage OK: %d topics" % len(s_ids))

# ---------- 4. 写入字段 ----------
for t in topics:
    if t["id"] not in content:
        continue
    c = content[t["id"]]
    t["plain"] = c.get("plain", "")
    t["qa"] = c.get("qa", [])
    if c.get("diagram"):
        assert c["diagram"] in diagrams, "no diagram %s" % c["diagram"]
        t["diagram"] = c["diagram"]
    if c.get("img"):
        t["img"] = c["img"]
    if c.get("table"):
        t["table"] = c["table"]
    if c.get("hear"):
        t["hear"] = c["hear"]
    if t["id"] in topic_vein:
        t["vein"] = topic_vein[t["id"]]

data_json = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
html = html[:start] + data_json + html[end:]

# ---------- 5. 注入 DIAGRAMS ----------
diag_json = json.dumps(diagrams, ensure_ascii=False, separators=(",", ":"))
marker = "const T = D.topics, MODS = D.modules, GROUPS = D.groups, DIRS = D.directions;"
assert marker in html
html = html.replace(marker, marker + "\nconst DIAGRAMS = " + diag_json + ";", 1)
vein_json = json.dumps(VEINS, ensure_ascii=False, separators=(",", ":"))
vein_idx_json = json.dumps(VEIN_INDEX, ensure_ascii=False, separators=(",", ":"))
vein_diag_json = json.dumps(vein_diagrams, ensure_ascii=False, separators=(",", ":"))
html = html.replace(marker, marker + "\nconst VEINS = " + vein_json + ";\nconst VEIN_INDEX = " + vein_idx_json + ";\nconst VEIN_DIAGRAMS = " + vein_diag_json + ";", 1)

# ---------- 6. 替换 cardHTML ----------
new_card = r'''function qaHTML(t){
  let h=`<div class="qa" data-id="${t.id}">`;
  h+=`<div class="blk-t">一问一答 · 点问题看对应答案</div>`;
  h+=`<div class="qa-tabs">${t.qa.map((x,i)=>`<button class="qa-tab ${i===0?'on':''}" data-i="${i}"><span class="qn">${i+1}</span><span>${esc(x.q)}</span></button>`).join('')}</div>`;
  h+=`<div class="qa-ans ${S.quiz?'hidden-ans':''}">`;
  if(S.quiz) h+=`<button class="reveal" data-reveal="${t.id}">🙈 先自己说一遍，再点开答案对照 ▾</button>`;
  h+=`<ol class="steps">${t.qa[0].pts.map(p=>`<li>${fmt(p)}</li>`).join('')}</ol>`;
  h+=`</div></div>`;
  return h;
}
function legacyQHTML(t){
  const qshow=t.questions.slice(0,5), rest=t.questions.slice(5);
  let h=`<div class="blk"><div class="blk-t">常见问法 · ${t.questions.length} 种</div>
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
  return h;
}
function tableHTML(tb){
  let h=`<thead><tr>${tb.head.map(x=>`<th>${esc(x)}</th>`).join('')}</tr></thead><tbody>`;
  for(const r of tb.rows) h+=`<tr>${r.map((c,i)=>`<td${i===0?' class="rowh"':''}>${fmt(c)}</td>`).join('')}</tr>`;
  return h+`</tbody>`;
}
function cardHTML(t,idx){
  let h=`<article class="card ${done[t.id]?'done':''}" data-id="${t.id}">
    <div class="card-head">
      <label class="tick" title="标记已背"><input type="checkbox" data-tick="${t.id}" ${done[t.id]?'checked':''}><span></span></label>
      <div class="head-main">
        <div class="badges"><span class="lv ${lvClass(t.level)}">${lvText(t.level)}</span>
          <span class="tag">${esc(t.moduleName)}</span>
          ${t.tracks.map(x=>`<span class="tag">${esc(x)}</span>`).join('')}</div>
        <h3>${esc(t.title)}</h3>
        ${t.vein?`<div class="vein-crumb"><span class="vc-label">脉络</span><button class="vc-node" data-vcrumb="${t.vein.vein}|${t.vein.branch}">${esc(t.vein.veinName)}</button><span class="vc-sep">›</span><button class="vc-node" data-vcrumb="${t.vein.vein}|${t.vein.branch}">${esc(t.vein.branchName)}</button><span class="vc-sep">›</span><span class="vc-child">${esc(t.vein.child)}</span></div>`:''}
        <div class="meta"><span><em>${t.src}</em> 个去重来源</span>
          <span>开发 <em>${t.dev}</em> / 算法 <em>${t.algo}</em></span>
          ${t.hot?`<span>自标高频 <em>${t.hot}</em> 次</span>`:''}
          ${t.directionNames.length?`<span>${esc(t.directionNames.slice(0,2).join(' · '))}${t.directionNames.length>2?' 等':''}</span>`:''}</div>
      </div>
    </div>
    <div class="card-body">
      ${t.plain?`<div class="plain"><b>一句话说人话</b>${fmt(t.plain)}</div>`:''}
      ${t.img?`<div class="blk"><div class="blk-t">图解</div><figure class="ai-fig"><img src="src/img/${t.img}" alt="${esc(t.title)}" loading="lazy"></figure></div>`:''}
      ${t.qa?qaHTML(t):legacyQHTML(t)}
      ${t.qa&&t.extras&&t.extras.length?`<div class="blk"><div class="blk-t">补充要点 · 换个来源的说法</div><div class="extra-box quiz-hide"><b>换个来源的说法</b>${t.extras.slice(0,5).map(x=>`<span>${fmt(x)}</span>`).join('')}</div></div>`:''}
      ${t.diagram&&DIAGRAMS[t.diagram]?`<div class="blk"><div class="blk-t">图解</div><div class="diagram">${DIAGRAMS[t.diagram]}</div></div>`:''}
      ${t.table?`<div class="blk"><div class="blk-t">对比表</div><div style="overflow-x:auto"><table class="cmp">${tableHTML(t.table)}</table></div></div>`:''}
      ${t.hear&&t.hear.length?`<div class="hear"><b>面试官想听什么</b><ul>${t.hear.map(x=>`<li>${fmt(x)}</li>`).join('')}</ul></div>`:''}`;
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
function veinHTML(){
  const IMGS=Object.assign({},DIAGRAMS,VEIN_DIAGRAMS);
  const v=VEINS.find(x=>x.id===S.vein)||VEINS[0];
  let h=`<div class="section" style="margin-top:4px"><h3>知识脉络 · 从抽象到具体</h3>`;
  h+=`<div class="notice">每条脉络是一棵知识树：顶端是最抽象的本质，逐层向下到具体考点。读到具体题看不懂时，顺着树往上看抽象讲解。</div>`;
  h+=`<div class="vein-tabs">`;
  for(const x of VEIN_INDEX){
    const on=VEINS.find(y=>y.id===x.id);
    h+=`<button class="vein-tab ${v&&v.id===x.id?'on':''}" data-vein="${x.id}" ${on?'':'disabled'}>${esc(x.name)}${on?'':' <span style="opacity:.6;font-weight:400">（待铺开）</span>'}</button>`;
  }
  h+=`</div>`;
  if(!v){ h+=`<div class="empty"><div class="big">🧭</div>这条脉络还在整理中。</div></div>`+footHTML(); return h; }
  h+=`<div class="vein-root"><div class="vr-tag">${esc(v.tagline)}</div><div class="vr-text">${fmt(v.root)}</div></div>`;
  if(v.diagram&&IMGS[v.diagram]) h+=`<div class="blk"><div class="blk-t">总体图</div><div class="diagram">${IMGS[v.diagram]}</div></div>`;
  for(const b of v.branches){
    h+=`<div class="vein-branch" id="vb-${b.id}">`;
    h+=`<div class="vb-head"><span class="vb-name">${esc(b.name)}</span></div>`;
    h+=`<div class="vb-text">${fmt(b.text)}</div>`;
    if(b.diagram&&IMGS[b.diagram]) h+=`<div class="diagram">${IMGS[b.diagram]}</div>`;
    h+=`<div class="vb-children">`;
    for(const c of b.children){
      h+=`<div class="vb-child"><div class="vc-name">${esc(c.name)}</div><div class="vc-text">${fmt(c.text)}</div>`;
      if(c.diagram&&IMGS[c.diagram]) h+=`<div class="diagram">${IMGS[c.diagram]}</div>`;
      if(c.topics&&c.topics.length){
        h+=`<div class="vc-topics">`;
        for(const tid of c.topics){
          const t=T.find(x=>x.id===tid);
          if(t) h+=`<button class="topic-link" data-goto="${tid}">${esc(t.title)}<span class="tl-lv">${esc(t.level)}</span></button>`;
        }
        h+=`</div>`;
      }
      h+=`</div>`;
    }
    h+=`</div></div>`;
  }
  h+=`</div>`+footHTML();
  return h;
}
'''
a = html.index("function cardHTML(t,idx){")
b = html.index("function bankHTML(){")
html = html[:a] + new_card + html[b:]

# ---------- 7. 更新 reveal 处理 ----------
old_rev = """  const rev=e.target.closest('[data-reveal]');
  if(rev){
    const box=rev.closest('.ans-box'); box.classList.remove('hidden-ans');
    const ex=box.parentElement.querySelector('.extra-box'); if(ex) ex.style.display='';
    return;
  }"""
new_rev = """  const rev=e.target.closest('[data-reveal]');
  if(rev){
    const box=rev.closest('.qa-ans')||rev.closest('.ans-box');
    if(box) box.classList.remove('hidden-ans');
    const card=rev.closest('.card'); if(card) card.classList.add('revealed');
    rev.remove(); return;
  }"""
assert old_rev in html
html = html.replace(old_rev, new_rev, 1)

# ---------- 8. 增加 qa-tab 点击 ----------
qa_listener = """
document.addEventListener('click',e=>{
  const tab=e.target.closest('.qa-tab');
  if(!tab) return;
  const qa=tab.closest('.qa'); if(!qa) return;
  const i=+tab.dataset.i, id=qa.dataset.id;
  qa.querySelectorAll('.qa-tab').forEach(x=>x.classList.toggle('on',+x.dataset.i===i));
  const t=T.find(x=>x.id===id); if(!t||!t.qa) return;
  const ol=qa.querySelector('.qa-ans .steps'); if(ol) ol.innerHTML=t.qa[i].pts.map(p=>`<li>${fmt(p)}</li>`).join('');
});
"""
mk = "document.addEventListener('keydown',e=>{"
assert mk in html
html = html.replace(mk, qa_listener + mk, 1)

# ---------- 9. render() 里标记 quiz ----------
old_render = "  renderNav(); renderProgress();"
assert old_render in html
html = html.replace(old_render, old_render + "\n  document.getElementById('view').classList.toggle('quiz',S.quiz);", 1)

# ---------- 9b. 脉络视图：状态 / 入口 / 渲染 / 事件 ----------
old_s = "const S = {view:'home', q:'', level:'all', module:'all', direction:'all',"
assert old_s in html
html = html.replace(old_s, "const S = {view:'home', q:'', level:'all', module:'all', direction:'all', vein:'infer',", 1)

old_nav = "  ['bank','all','▤','全部考点',T.length],"
assert old_nav in html
html = html.replace(old_nav, old_nav + "\n  ['vein','','🧭','知识脉络',''],", 1)

old_act = "    if(v==='home'||v==='flash'||v==='method') return S.view===v;"
assert old_act in html
html = html.replace(old_act, "    if(v==='home'||v==='flash'||v==='method'||v==='vein') return S.view===v;", 1)

old_rv = "  else if(S.view==='flash') v.innerHTML=flashHTML();"
assert old_rv in html
html = html.replace(old_rv, old_rv + "\n  else if(S.view==='vein') v.innerHTML=veinHTML();", 1)

old_nc = "    if(v==='home'||v==='flash'||v==='method'){"
assert old_nc in html
html = html.replace(old_nc, "    if(v==='home'||v==='flash'||v==='method'||v==='vein'){", 1)

vein_listener = """
document.addEventListener('click',e=>{
  const vtab=e.target.closest('.vein-tab');
  if(vtab&&!vtab.disabled){ S.vein=vtab.dataset.vein; S.page=1; render(); return; }
  const tl=e.target.closest('.topic-link');
  if(tl){
    const tid=tl.dataset.goto;
    S.view='bank'; S.level='all'; S.module='all'; S.direction='all'; S.q='';
    document.getElementById('searchInput').value='';
    const arr=filtered(); const idx=arr.findIndex(x=>x.id===tid);
    S.page=Math.max(1,Math.floor(idx/S.pageSize)+1);
    render();
    setTimeout(()=>{ const card=document.querySelector('.card[data-id="'+tid+'"]');
      if(card){ card.scrollIntoView({behavior:'smooth',block:'center'}); card.classList.add('hit'); } },60);
    return;
  }
  const crumb=e.target.closest('[data-vcrumb]');
  if(crumb){
    const parts=crumb.dataset.vcrumb.split('|');
    S.view='vein'; S.vein=parts[0]; S.page=1; render();
    setTimeout(()=>{ const el=document.getElementById('vb-'+parts[1]); if(el) el.scrollIntoView({behavior:'smooth',block:'start'}); },60);
    return;
  }
});
"""
assert mk in html
html = html.replace(mk, vein_listener + mk, 1)

# ---------- 9c. 图片点击放大 ----------
lb_js = """<script>
document.addEventListener('click',e=>{
  const im=e.target.closest('.ai-fig img'); if(!im) return;
  const ov=document.createElement('div'); ov.className='lb-ov';
  const big=document.createElement('img'); big.src=im.src; big.alt=im.alt||'';
  ov.appendChild(big); document.body.appendChild(ov);
  ov.addEventListener('click',()=>ov.remove());
});
</script>"""
html = html.replace("</body>", lb_js + "</body>", 1)

# ---------- 10. 追加样式 ----------
css = """
.plain{background:var(--surface2);border:1px solid #eceefa;border-left:4px solid var(--primary);
  border-radius:10px;padding:11px 14px;margin:13px 0 4px;font-size:13.6px;line-height:1.85;color:#2d3550}
.plain b{display:block;font-size:10.5px;color:var(--primary);letter-spacing:1px;margin-bottom:3px}
.qa{margin-top:13px}
.qa-tabs{display:flex;flex-direction:column;gap:7px;margin:9px 0 12px}
.qa-tab{display:flex;align-items:center;gap:9px;text-align:left;cursor:pointer;
  border:1px solid var(--line);background:var(--surface2);border-radius:9px;padding:8px 11px;
  font-size:13px;font-weight:700;font-family:inherit;color:var(--text)}
.qa-tab:hover{background:#f3f4f6}
.qa-tab.on{border-color:var(--primary);background:var(--primary-soft);color:var(--primary)}
.qa-tab .qn{flex:none;width:19px;height:19px;border-radius:50%;background:#e6e9f2;color:#5b6478;
  font-size:10.5px;display:grid;place-items:center;font-weight:800}
.qa-tab.on .qn{background:var(--primary);color:#fff}
.qa-ans{border-left:3px solid var(--primary);padding:2px 0 2px 14px}
.qa-ans .reveal{display:none}
.qa-ans.hidden-ans .reveal{display:block}
#view.quiz .quiz-hide{display:none}
#view.quiz .card.revealed .quiz-hide{display:block}
table.cmp{width:100%;border-collapse:collapse;font-size:12.8px;margin-top:6px}
table.cmp th,table.cmp td{border:1px solid var(--line);padding:8px 10px;text-align:left;vertical-align:top}
table.cmp th{background:var(--surface2);font-weight:800}
table.cmp td.rowh{font-weight:700;background:#fafbfd;white-space:nowrap}
.diagram{overflow-x:auto}
.diagram svg{max-width:100}
.hear{margin-top:14px;background:#f4fbf5;border:1px solid #d9ecd9;border-left:4px solid #5aa06a;
  border-radius:10px;padding:11px 14px;font-size:13px;line-height:1.85;color:#33403a}
.hear b{display:block;font-size:10.5px;color:#4c7d57;letter-spacing:1px;margin-bottom:4px}
.hear ul{margin:6px 0 0;padding-left:20px}
.hear li{margin:4px 0}
.vein-tabs{display:flex;gap:8px;flex-wrap:wrap;margin:14px 0 18px}
.vein-tab{border:1px solid var(--line);background:#fff;border-radius:10px;padding:9px 14px;
  cursor:pointer;font-size:13px;font-weight:700;color:#48516b;transition:.15s}
.vein-tab:hover{border-color:#b9b3f5;color:var(--primary)}
.vein-tab.on{background:var(--primary);border-color:var(--primary);color:#fff}
.vein-tab:disabled{opacity:.5;cursor:not-allowed}
.vein-root{background:linear-gradient(135deg,#eef0ff,#f5f3ff);border:1px solid #d9d4f5;
  border-radius:14px;padding:20px 24px;margin:6px 0 18px}
.vein-root .vr-tag{font-size:11px;color:var(--primary);letter-spacing:1px;font-weight:800;margin-bottom:6px}
.vein-root .vr-text{font-size:14.5px;line-height:1.95;color:#2d3550}
.vein-branch{background:#fff;border:1px solid var(--line);border-radius:14px;
  padding:18px 20px;margin-bottom:14px;box-shadow:var(--shadow)}
.vb-head{margin-bottom:8px}
.vb-name{font-size:15.5px;font-weight:800;color:var(--text)}
.vb-text{font-size:13.5px;line-height:1.9;color:#3b4360;margin-bottom:6px}
.vb-children{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:10px;margin-top:12px}
.vb-child{background:var(--surface2);border:1px solid #eef0f7;border-radius:10px;padding:12px 14px}
.vc-name{font-size:13px;font-weight:800;color:var(--primary);margin-bottom:5px}
.vc-text{font-size:12.6px;line-height:1.8;color:#4a5270}
.vc-topics{display:flex;gap:6px;flex-wrap:wrap;margin-top:9px}
.topic-link{border:1px solid #d9d4f5;background:#fff;border-radius:7px;padding:4px 9px;
  font-size:11.5px;cursor:pointer;color:#4f46e5;font-weight:700;display:inline-flex;gap:6px;align-items:center}
.topic-link:hover{background:var(--primary-soft)}
.topic-link .tl-lv{font-size:9.5px;background:#eef0ff;color:#6b63c8;border-radius:4px;padding:0 4px;font-weight:800}
.vein-crumb{display:flex;align-items:center;gap:5px;flex-wrap:wrap;margin:7px 0 0;font-size:11px;color:#8a92aa}
.vein-crumb .vc-label{font-weight:800;color:#a5a0f0;margin-right:2px}
.vein-crumb .vc-node{border:0;background:none;color:var(--primary);cursor:pointer;font-size:11px;
  font-weight:700;padding:0;text-decoration:underline;text-decoration-color:#d9d4f5}
.vein-crumb .vc-sep{color:#c6cbe0}
.vein-crumb .vc-child{color:#6b63c8;font-weight:700}
.card.hit{animation:hit 1.6s ease}
@keyframes hit{0%{box-shadow:0 0 0 3px rgba(79,70,229,.5)}100%{box-shadow:var(--shadow)}}
.ai-fig{margin:2px 0 0}
.ai-fig img{width:100%;border-radius:10px;border:1px solid var(--line);cursor:zoom-in;display:block}
.lb-ov{position:fixed;inset:0;background:rgba(20,22,40,.85);display:grid;place-items:center;z-index:999;cursor:zoom-out;padding:24px}
.lb-ov img{max-width:96vw;max-height:92vh;border-radius:10px;box-shadow:0 20px 60px rgba(0,0,0,.45)}
"""
html = html.replace("</style>", css + "</style>", 1)

# ---------- 11. 输出 ----------
os.makedirs(os.path.dirname(OUT), exist_ok=True)
io.open(OUT, "w", encoding="utf-8").write(html)
print("written:", OUT, len(html), "bytes")
print("diagrams:", len(diagrams))
