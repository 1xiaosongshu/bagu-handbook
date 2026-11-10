# ALGO_INFRA_RAG — 来源清单与渠道覆盖说明

AGENT_ID: `ALGO_INFRA_RAG`
输出数据：`C:\Users\13831\Desktop\八股\raw\ALGO_INFRA_RAG.jsonl`（182 条，UTF-8 JSON Lines，已逐行 `json.loads` 校验通过）
采集时间：2026-10-14
范围（按主控收窄要求，仅这三块 + 额外记录的传统开发八股）：
1. Transformer/LLM 结构基础八股
2. 推理部署与性能（AI infra 岗）
3. RAG / Agent / 大模型应用算法
4. 额外：这些岗位面经里出现的传统开发八股（track=both，why_common 摘录"算法岗也被问"的证据）

## 一、成功抓取的来源（14 个不同 URL / 5 个平台）

| # | 来源标题 | 平台 | URL | 条数 | 内容形态 |
|---|---|---|---|---|---|
| 1 | AI Agent 面试题与八股文汇总：155 道大厂真题按主题拆解（2026 面经） | 面试网站(面灵/码农掘金等) | https://www.mianlingai.com/topics/ai-agent-interview-questions-2026/ | 41 | 题面原文 + 出题公司（九主题清单，完整抓取到题面级） |
| 2 | AIGC 应用工程师(5-10年)面试题与答案全解析（2026 前沿版） | CSDN | https://devpress.csdn.net/v1/article/detail/163945771 | 31 | Q1–Q68 题面 + 答案要点（含显存/QPS/吞吐数字） |
| 3 | AI infra面试收录（含字节/美团/小红书/智谱/Kimi/MiniMax/Meta/Anthropic 面经题单） | 博客园 | https://www.cnblogs.com/xmwblogs/p/19669357 | 28 | 各厂 AI Infra 岗真题题面原文（CUDA/NCCL/并行/量化/投机解码/系统设计/手撕） |
| 4 | 一份热乎的大模型应用面经！(已拿offer)（大模型应用开发面经，5 年经验） | CSDN | https://blog.csdn.net/2401_84204413/article/details/148830206 | 18 | 面经原文，含独立"八股"小节（Go/Python/Redis/MySQL/Kafka/FastAPI/TCP/Linux）+ 系统设计题 |
| 5 | RAG 面试题介绍（小林笔记 23 道 RAG 真题） | 面试网站(面灵/码农掘金等) | https://xiaolinnote.com/ai/rag/rag_info.html | 16 | 23 题题面原文清单（基础/索引构建/检索优化/生产落地/选型） |
| 6 | 最全AI大模型面试题合集，600+ 张手绘图解（小林面试笔记·大模型工程 22 题） | 面试网站(面灵/码农掘金等) | https://xiaolincoding.com/other/ai.html | 11 | 22 题题面原文清单 |
| 7 | wdndev/llm_interview_note（LLMs 相关知识及面试题，15.2k star） | GitHub | https://github.com/wdndev/llm_interview_note | 11 | 章节目录即知识点/面试题条目（推理、MHA_MQA_GQA、位置编码、显存问题、幻觉来源与缓解、RAG） |
| 8 | Transformer 与大模型基础知识：面试问题与答题技巧 | CSDN | https://blog.csdn.net/ailuloo/article/details/163694027 | 9 | 题面 + 答案链路（Self-Attention 计算链、√dk 论述原文） |
| 9 | 面试必看！大模型高频考点全覆盖（含 LoRA、DPO、MoE、ZeRO、KV Cache） | CSDN | https://blog.csdn.net/m0_65555479/article/details/161293129 | 5 | 真实多轮面经题面（KV Cache 显存题、Dense vs MoE 延迟、专家切换成本、API 定价、手撕） |
| 10 | 2026 最全 AI 大模型面试题（小林面试笔记·大模型工程面试题入口页） | 面试网站(面灵/码农掘金等) | https://xiaolincoding.com/project/xiaolinnote.html | 4 | 题面原文（含"大模型网关框架"一题） |
| 11 | 百度面经-百度大模型算法岗面经-01（含 2026-08-13/08-11 两场） | 牛客 | http://www.nowcoder.com/discuss/927017322374533120?sourceSSR=home | 3 | 面经逐题原文 |
| 12 | 2025-2026 年 AI 部署与 MLOps 大厂面试高频问题（含快手常考知识点） | 牛客 | http://www.nowcoder.com/discuss/926062135560372224?sourceSSR=home | 2 | 公司分组的高频知识点 + 真题原文 |
| 13 | 小红书校招面经页（大模型算法岗面经-02/03 + 搜索岗评论） | 牛客 | https://www.nowcoder.com/enterprise/715/interview | 2 | 面经原文片段（Redis 集群题、"传统八股问麻了"） |
| 14 | 【三年面试五年模拟】2026-09-01 阿里云 AI Agent 算法一面面经全解析 | CSDN | https://blog.csdn.net/Rocky6688/article/details/164331069 | 1 | KV Cache 显存估算公式与 4GiB 算例原文 |

平台覆盖：`面试网站(面灵/码农掘金等)` 72 / `CSDN` 64 / `博客园` 28 / `GitHub` 11 / `牛客` 7（共 5 个平台，满足 ≥4）。

track 分布：`both` 93 / `algo` 88 / `dev` 1。
module 分布：NLP_LLM 70、AIENGINEER 54、PERF 19、DSALGO 9、DL 5、POSTTRAIN 3、DB_REDIS 3、HR 3、DIST 2、NET 2、LINUX 2、OS 2、LANG_PY 2、其余为 SEC/LANG_GO/LANG_JAVA/DB_MYSQL/MQ/SCENE 各 1–2。

## 二、检索式（共 8 个，中文为主）

1. `大模型 面试 八股 Transformer KV Cache 自注意力 面经`
2. `vLLM 面试 连续批处理 PagedAttention 面经 推理优化`
3. `RAG 面试题 召回率 rerank 分块 评测 面经 大厂`
4. `Agent 面试 面经 MCP Function Calling 区别 ReAct Skill`
5. `AI infra 面试 推理优化 量化 GPTQ AWQ FP8 掉点 面经`
6. `算法岗 面经 也被问 开发八股 Redis GIL Linux 大模型算法`
7. `GitHub llm_interview_note wdndev 大模型 面试 LLM八股 KV Cache MoE`
8. `面灵 大模型面试题合集 推理优化 Transformer 高频 mianlingai`

## 三、抓取失败 / 未能取题的渠道（如实记录）

- **知乎**：`https://zhuanlan.zhihu.com/p/1928735725647562675`（大模型应用开发面经 5 年经验）WebFetch 返回 **403 Forbidden**，反爬拦截。已改用同一篇面经的 CSDN 转载页（来源 #4）取到"八股"清单，未编造知乎正文内容。
- **面灵AI 265 题汇编**：`https://www.mianlingai.com/topics/llm-agent-interview-questions-2026/` 连续两次 WebFetch 被限流（403 / code 10605，isQueued）。其内容未入库，仅在同一站点 155 题页（来源 #1）取样。
- **牛客正文渲染**：`https://www.nowcoder.com/discuss/938174747332956160`（阿里/蚂蚁 AI Agent 研发一面，含 28 题）与 `.../discuss/933730597812334592`（B 站 AI Agent 开发一面）为前端渲染，WebFetch 多次只拿到导航/元数据，仅通过接口摘要确认"Skill/MCP/FC 三层区别、Skill 契约与渐进式加载、RAG 召回定位链路"等要点存在，**未把无法核对到原文的题面写成记录**。`https://www.nowcoder.com/discuss/922659486983036928`（字节 AI Agent 开发岗面经-02）同样只拿到搜索摘要，题面与摘要一致时才收录（本次未单列）。
- **小红书（App/站点）**：无任何可直达的公开笔记页，搜索结果均为聚合站转载。**未采到**。
- **脉脉**：需登录，无公开可抓取页面。**未采到**。
- **GitHub 仓库内文件路径**：`wdndev.github.io/llm_interview_note` 是 docsify 单页（HTML 只有配置代码），`github.com` 仓库主页 WebFetch 直接 `fetch failed`；改用 GitHub REST API（api.github.com 的 repo/contents 接口）成功取到 README 与目录条目，因此来源 #7 的 verbatim 是**目录条目原文**而非正文段落。
- **指定仓库未覆盖**：`km1994/LLMs_interview_notes`、`aceliuchanghong/FAQ_Of_LLM_Interview`、`adongwanai/AgentGuide` 三个仓库本轮未抓取到内容（时间与限流限制），仅 wdndev 一个仓库入库。
- **掘金 / InfoQ / 百度开发者社区 / 内容农场站**（如 `juejin.cn/post/7665657351876427826` 量化横向实测、`xie.infoq.cn` vLLM 实战、`developer.baidu.com` 推理框架选型、`mhpq.cn`、`oryoy.com`、`plumephp.com`）：多为无题面清单的技术长文或低质转载站，判为不适合"题库"用途，未收录，其结论仅作为已有记录 answer 的补充依据。
- **B 站 / 公众号 / 课程站**：本轮未取到可直接解析的题面清单，未收录。

## 四、质量与口径说明

1. `topic` 尽量复用 `_taxonomy.md` 规范名；确无对应规范名时用 `OTHER` + `topic_new`（共 7 条，如"语义缓存与Redis区别""百万QPS推理系统设计""LLM网关""Agent Harness工程"等 2026 新考点）。
2. 来源只给题不给答案的（面灵 155 题、小林 22/23 题、AI infra 收录），answer 一律以 `补:` 前缀标明是我补写的要点，未冒充原文。
3. 面灵 155 题页原始条目为 155，本文件只收录与本次三块范围（Transformer 基础 / 推理部署 / RAG+Agent）直接相关的 41 条；Agent 中的系统设计压轴题与手撕题一并收录，HR 类只留与岗位重合度高的。
4. 传统开发八股一律 `track=both`，并在 `why_common` 摘录能证明"算法/AI 岗也被问"的原文（如小红书大模型算法岗面经问 Redis 集群、"传统八股问麻了…加上算法题面了快80分钟"、大模型应用面经单列"八股"小节等）。
5. 全部 URL 均来自搜索结果或官方 API 返回值，未做任何路径猜测或编造。
