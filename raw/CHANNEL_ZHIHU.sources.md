# CHANNEL_ZHIHU 来源清单与平台覆盖说明

AGENT_ID = CHANNEL_ZHIHU ｜ 平台 = 知乎 ｜ 记录数 = 160 ｜ 输出文件 = `raw/CHANNEL_ZHIHU.jsonl`

## 1. 抓取方式说明（重要）

前序代理用 WebFetch 抓知乎几乎全部 403。本次改用**浏览器工具**（`navigate_page` + `evaluate_script` 抽取
`.Post-RichTextContainer` / `.RichText` 的 innerText），**成功真实打开并读取了知乎正文**，
未使用任何转载页替代，platform 一律为「知乎」，url 均为本次浏览器实际访问到的地址。

- 可正常读取：`zhuanlan.zhihu.com/p/<id>` 专栏文章（全文 innerText 可取，长度 2.7K~15.9K 字符）
- 可正常读取：`www.zhihu.com/question/<id>` 问题页（问题标题、关注数、浏览量、回答数、回答正文均可取）
- **不可用**：`www.zhihu.com/search?type=content&q=...` 搜索结果页 —— 页面本身返回 200 且能渲染，
  但结果区被登录墙拦截，正文只有「未搜索到相关内容，提问快速获得回答」+ 热榜 + 登录弹窗，
  拿不到任何条目。因此**候选 URL 全部由 WebSearch 限定 `zhihu.com` / `zhuanlan.zhihu.com` 域名检索获得**，
  再用浏览器逐个打开。

## 2. 本次真实打开的页面（8 个不同 URL，全部成功读取正文）

| # | URL | 标题 | 正文长度 | 贡献记录 |
|---|-----|------|---------|---------|
| 1 | https://www.zhihu.com/search?type=content&q=后端%20八股%20面经 | 后端 八股 面经 - 搜索结果 - 知乎 | 被登录墙拦（0 条） | 0 |
| 2 | https://zhuanlan.zhihu.com/p/1890496770213134994 | 跨考转码拿到美团offer ｜ 尝试教大家背八股（一） | 2757 | 10 |
| 3 | https://zhuanlan.zhihu.com/p/695950597 | 2025届cpp转码选手暑期实习总结 | 3258 | 12 |
| 4 | https://zhuanlan.zhihu.com/p/706767709 | 2024届搜广推算法岗校招经验分享 | 5511 | 25 |
| 5 | https://zhuanlan.zhihu.com/p/620290527 | 万字长文！我的校招算法岗面经总结！ | 14239 | 43 |
| 6 | https://zhuanlan.zhihu.com/p/1926725871697395766 | 择难路，未有疑，四非学院本运气拉满，春招拿下大厂后端 | 15917 | 27 |
| 7 | https://zhuanlan.zhihu.com/question/654103120 | 面试前夕，大家是怎么刷java八股文的？（19 个回答） | 可读 | 9 |
| 8 | https://zhuanlan.zhihu.com/p/2028042387369333429 | 干货｜国内大厂算法岗上岸全攻略（2026-04） | 6695 | 17 |
| 9 | https://zhuanlan.zhihu.com/p/129129087 | 嵌入式Linux设备驱动面试题汇总 | 11299 | 19 |

（表内 1 为失败的搜索页；2~9 共 8 个**成功读取正文**的不同页面，覆盖开发、算法、搜广推、大模型、驱动嵌入式四条线。）

## 3. 记录分布

- track：dev 58 / algo 62 / both 40（both = 同一材料里两类岗位都会问，或岗位对比论述）
- module TOP：HR 42、NLP_LLM 20、DRIVER 17、DSALGO 15、DL 11、RECSYS 8、LANG_JAVA 6、ML 5、MATH 5、DIST 4、OS 3、DB_REDIS 3、LINUX 2、其余 NET/MQ/BIGDATA/PERF/SCENE/AIENGINEER/PRETRAIN/POSTTRAIN/PRETRAIN 等
- sub 覆盖 15+：Java后端、C++后端、Go后端、中间件、服务器开发、驱动/嵌入式、运维/SRE、通用基础(开发侧)、搜广推、后训练/LLM、预训练、NLP、深度学习通用、机器学习/数据挖掘、算法工程化/部署、AI工程/Agent开发、通用基础(算法侧)
- freq_signal：high/mid 均取自来源的显式标注（「高频」「必问」「基本每场都问」「一定要会」等措辞），无标注留空

## 4. 「开发 vs 算法 / 方向选择」重点材料（用户正卡在选方向）

集中在以下记录，verbatim 均保留原话：
- CHANNEL_ZHIHU-011 ~ 014、021：C++/Java/中间件/服务器/驱动方向的岗位边界与竞争度对比（「如果是web开发这一套内容，那后端确实是JAVA的天下，没有C/C++一点关系」）
- CHANNEL_ZHIHU-048：算法岗几乎不考计网/OS/计组/数据库/设计模式的原话（与开发岗形成最强对照）
- CHANNEL_ZHIHU-079、086、087、089：算法岗对数据结构/语言/手撕的深度要求明显低于开发岗
- CHANNEL_ZHIHU-115 ~ 124：国内大厂算法岗两大赛道（搜广推 vs 大模型三层岗），硕士应选应用/后训练岗、预训练几乎只招博士
- CHANNEL_ZHIHU-127、128：简历宽泛程度直接决定八股比重（开发与算法同一机制）
- CHANNEL_ZHIHU-138 ~ 143（原编号）：驱动/中断上下文/设备树等方向独有考点，后端八股不涉及

## 5. 失败与被限制的渠道（如实记录）

1. `https://www.zhihu.com/search?type=content&q=后端 八股 面经` —— 页面 200，但返回文本为
   「未搜索到相关内容，提问快速获得回答」+「登录知乎，您可以享受以下权益」+ 扫码登录弹窗，搜索结果为登录墙后内容，无法采集。
   已用 WebSearch（限定 zhihu 域名）替代站内搜索，共执行检索式：
   - `后端 八股 面经 site:zhihu.com`
   - `算法岗 八股文 面试问题 汇总 推荐 搜广推 site:zhuanlan.zhihu.com`
   - `大模型算法岗 面经 LLM 八股 后训练 问题清单`（无结果）
   - `开发还是算法岗 怎么选 区别 八股 考点差异`（无结果）
   - `嵌入式 驱动 面试 八股 问题 site:zhuanlan.zhihu.com`
2. 浏览器标签页为共享实例，抓取过程中被另一代理**两次抢占并跳转到 xiaohongshu**（发生在
   p/620290527 与 p/1890496770213134994 读取期间）。处理方式：重新 navigate 并立即抽取，
   p/620290527 因此只拿到中段约 5.5K 字符正文（已产出 43 条），其开头与「各厂面试题目」小节尾部未完整取到。
3. 未尝试成功的路径：知乎盐选/付费咨询内容、需登录的「收藏夹/话题」页、问题页的更多回答（默认只渲染前若干条，
   `ProblemAnswer` 列表在登录墙后）。本次所有 verbatim 均来自无遮挡可见正文。
