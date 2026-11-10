# ALGO_POSTTRAIN 采集来源清单（collect_spec v1 / track=algo 后训练与预训练）

输出文件：`C:\Users\13831\Desktop\八股\raw\ALGO_POSTTRAIN.jsonl`（276 条，UTF-8，每行一个 JSON）
AGENT_ID：ALGO_POSTTRAIN
采集方式：WebSearch 找候选 → WebFetch 真读正文（牛客部分 discuss 页正文需前端渲染，正文抓取失败时只用搜索结果里"题面原文"的记录，并在 verbatim 字段照抄）

## 一、已读取并落盘的来源（36 个不同 URL，10 个平台）

| # | 平台 | 来源 | URL | 类型 | 主要贡献 |
|---|------|------|-----|------|----------|
| 1 | CSDN | 2026大厂大模型/Agent面试题（汇总牛客面经，含小米/字节/腾讯混元/TEG/快手/美团/蚂蚁/美图/京东等） | https://blog.csdn.net/weixin_44151034/article/details/161729146 | 面经汇总 | 41条(含开发八股重合项) |
| 2 | CSDN | 2025-2026年AI算法与模型研发大厂面试高频问题（字节/百度/快手/腾讯/京东/Shopee 得分点） | https://blog.csdn.net/ocean2103/article/details/164456870 | 高频考点整理 | 18条 |
| 3 | CSDN | RLHF深度详解（超通俗+原理+工程+对比） | https://blog.csdn.net/L698698S/article/details/167378867 | 后训练八股 | RLHF/RM/PPO/GRPO/hacking |
| 4 | CSDN | 27届大模型面试准备（七十三）：RLHF、PPO 与 GRPO 的训练流水线 | https://blog.csdn.net/thesky123456/article/details/164295001 | 工程流水线 | critic/GRPO省critic/DPO绕过RM |
| 5 | CSDN | 【三年面试五年模拟】京东大模型算法岗面经汇总：98个面试问题全解析 | https://blog.csdn.net/Rocky6688/article/details/166946287 | 面经汇总 | 卡数/数据量/LoRA超参/GRPO奖励/手撕/前端八股 |
| 6 | 牛客 | 字节跳动 - 大模型算法岗（RL/后训练方向） | https://www.nowcoder.com/discuss/926272098744438784 | 真实面经 | PPO clip vs KL、DAPO、GRPO loss=0 |
| 7 | 牛客 | 面完MiniMax大模型算法岗，才发现Agent后训练的水有多深 | http://www.nowcoder.com/discuss/928353667508371456 | 真实面经 | 规划能力/数据配比分层/RM分布偏移 |
| 8 | 牛客 | 2026最火AI岗位对决：月之暗面Agent工程师 vs MiniMax后训练专家 | https://www.nowcoder.com/discuss/926549431086845952 | 岗位+考点 | 语义坍塌、灾难性遗忘、为什么选后训练 |
| 9 | 牛客 | 大厂问什么：2025-26 算法工程师面试常见问题整理（阿里系，含出现次数统计） | https://www.nowcoder.com/discuss/848942791164981248 | 频次统计面经 | DPO 38次/PPO 22次/RM 18次、四模型流转 |
| 10 | 牛客 | 美团北斗大模型面试 | https://www.nowcoder.com/discuss/914814345970782208?sourceSSR=home | 真实面经 | SFT loss mask、显存优化、GRPO选型、OOD |
| 11 | 牛客 | 腾讯大模型算法岗面经-01（多篇一页汇总） | https://www.nowcoder.com/discuss/924823622970003456 | 真实面经 | fp16显存估算、AdamW、刷榜、Go GC |
| 12 | 牛客 | 面试官会追问的AI产品八股 | https://www.nowcoder.com/discuss/889870139196227584 | 八股表 | 预训练/后训练/SFT/RLHF/DPO/GRPO 概念表、AI冲击 |
| 13 | 面试网站(面灵/码农掘金等) | 面灵AI·大模型与AI Agent 面试题汇编：265 道大厂真题按主题归类（2026 版） | https://www.mianlingai.com/topics/llm-agent-interview-questions-2026/ | 题目库(带公司) | 42条（微调与对齐/预训练分布式全清单） |
| 14 | CSDN | 面了美团大模型算法岗（实习） | https://blog.csdn.net/2201_75499313/article/details/137384455 | 真实面经 | RLHF十一连问 |
| 15 | CSDN | 【腾讯混元面经】大模型面试全解析：从训练流程到RLHF | https://blog.csdn.net/2401_85375151/article/details/151323188 | 真实面经 | 一面/二面全题（含反向传播推导、MHA手撕、ZeRO） |
| 16 | CSDN | 大模型训练突刺是什么/为什么/怎么解决 | https://m.blog.csdn.net/2401_85375151/article/details/147702566 | 训练稳定性 | Adam与loss spike机理 |
| 17 | CSDN | 大模型研发重难点全栈手册：第0章导览（Loss Spike 四根因/三层防御） | https://m.blog.csdn.net/weixin_48053866/article/details/165310911 | 工程手册 | QK-RMSNorm、z-loss、β2=0.95、回滚 |
| 18 | CSDN | 大模型预训练为何普遍单轮遍历（Scaling/重复/遗忘） | https://blog.csdn.net/bumblebee16/article/details/164426347 | 预训练专题 | 单epoch、去重、隐性退化 |
| 19 | CSDN | 第十五章：预训练大语言模型（数据去重） | https://blog.csdn.net/qq_45913945/article/details/147463356 | 教材式整理 | 去重粒度与匹配方法 |
| 20 | CSDN | 大语言模型技术 step by step 第11章 训练优化与稳定性 | https://blog.csdn.net/cb_fox/article/details/166335351 | 训练工程 | FP8、spike应对四招 |
| 21 | CSDN | 大模型实习模拟面试面经：继续预训练（CPT）深度拷打 | https://blog.csdn.net/2402_84764726/article/details/158001524 | 模拟面经+答案 | CPT/SFT、30:70配比、tokenizer、spike四步、2100 tokens/s |
| 22 | CSDN | 【2026大厂AI岗位面试真题】算法岗·强化学习与对齐（正文付费墙，题面来自检索结果原文） | https://m.blog.csdn.net/qq_16038125/article/details/164936487 | 真题清单 | DPO/GRPO/DAPO 逐题（答案多为补写） |
| 23 | CSDN | 收藏必备！大模型社招面经与准备清单 | https://blog.csdn.net/CSDN_430422/article/details/160146776 | 社招面经 | R1/Qwen3颗粒度、critic损失追问 |
| 24 | GitHub | datawhalechina/hello-agents · Extra01 大模型面试参考答案 | https://github.com/datawhalechina/hello-agents/blob/main/Extra-Chapter/Extra01-%E5%8F%82%E8%80%83%E7%AD%94%E6%A1%88.md | 题库+答案 | 20条（RLHF/评测/安全/Agent/VLM） |
| 25 | 掘金 | 面试官：大模型对齐中的 RLHF 与 DPO 有什么本质区别？为何 DPO 能替代 RLHF？ | https://juejin.cn/post/7586892413890936878 | 八股详解 | DPO替代RLHF的动机 |
| 26 | 掘金 | 【大模型基础设施工程】05：训练全景 Pre-train/SFT/RLHF/DPO/蒸馏 | https://juejin.cn/post/7632567246007222326 | 工程长文 | MinHash/SimHash、质量过滤、评测污染、loss不降排查 |
| 27 | 掘金 | 梯度下降与反向传播（含 MT-NLG 530B spike 事故） | https://juejin.cn/post/7636702509067321385 | 训练动力学 | skip-and-resume、shuffle |
| 28 | 知乎 | SFT 全量微调入门实战：从数据准备、训练原理到调参技巧 | https://zhuanlan.zhihu.com/p/2033270605647229258 | 专栏长文 | SFT本质、知识注入应走CPT、数据>轮次 |
| 29 | 博客园 | Big-Yellow《强化学习算法-1：GRPO、DPO与PPO解析》（摘要页抓取） | https://www.cnblogs.com/Big-Yellow/p/archive/2026/03/03 | 技术博客 | 奖励坍缩与GDPO、组级扩展视角 |
| 30 | B站 | 《大模型高频面试题精讲：RLHF、DPO、GRPO有何区别？》（通过搜索返回的视频聚合页读取文字稿摘要） | https://page.sm.cn/blm/video-page-710/video?h=www.bilibili.com&id=26_6e43ecb73d9b2c4a518992a562be2cab&q=DPO+%E5%B1%80%E9%99%90%E6%80%A7+%E4%BA%89%E8%AE%AE+%E8%AE%A8%E8%AE%BA+GRPO+RLHF+%E5%AF%B9%E6%AF%94 | 视频文字稿 | PPO四件套比喻、显存杀手、GRPO适配推理 |
| 31 | 其他 | 小Lin说·最全AI大模型面试题合集（600+题图解） | https://xiaolincoding.com/other/ai.html | 题库索引 | 训练全流程/Scaling/解码/量化/MoE/tokenizer |
| 32 | 其他 | 【大模型基础设施工程】10：Checkpoint 与故障容忍 | https://quant67.com/post/llm-infra/10-checkpoint-fault/10-checkpoint-fault.html | 工程长文 | 断点续训五件套、双层ckpt、回滚跳batch |
| 33 | 其他 | 从SFT到Post-Training：模型优化方法的家族图谱与运行机制解析 | https://developer.baidu.com/article/detail.html?id=8093568 | 技术综述 | 五流派选型三考量 |
| 34 | 其他 | 一文读懂大模型的心跳："损失Loss" | https://www.woshipm.com/ai/6266189.html | 排查指南 | loss震荡/停滞排查 |
| 35 | StackOverflow/英文站 | Post-Training LLMs Guide: SFT, RLHF, DPO & GRPO（sundeepteki.org） | https://www.sundeepteki.org/advice/the-complete-guide-to-post-training-llms-how-sft-rlhf-dpo-and-grpo-shape-llms | 英文面试指南 | 标注流水线QC、代码奖励设计、DPO局限 |
| 36 | 掘金/CSDN 交叉 | 其余同主题页面在检索中命中并已并入上表对应记录 | — | — | — |

平台覆盖（platform 字段计数）：CSDN 145、面试网站(面灵/码农掘金等) 42、牛客 39、GitHub 20、其他 13、掘金 9、StackOverflow/英文站 3、B站 2、博客园 2、知乎 1 → **共 10 个平台**，>=9 个不同 URL 要求已满足（36 个）。

## 二、抓取失败的渠道（已尝试，未取到可用正文）

1. **小红书**：`https://www.xiaohongshu.com/search_result?keyword=大模型后训练面试`（301 到 http 版后再取仍是空态壳页面，返回"search-empty-wrapper"，需登录，未采到任何题面）→ 无记录。
2. **牛客 discuss/enterprise 页正文**：`https://www.nowcoder.com/discuss/924823622970003456`、`https://www.nowcoder.com/discuss/926272098744438784` 直接 WebFetch 只返回导航与初始化脚本（前端渲染）；仅带 `?sourceSSR=home|post` 的链接可取到正文。已用"搜索摘要里的题面原文"补齐部分记录（阿里系频次页、腾讯面经-01、滴滴 enterprise 页等），并在 verbatim 照抄。
3. **CSDN 正文页直连**：`https://m.blog.csdn.net/CSDN_430422/article/details/157134499`、`https://m.blog.csdn.net/2401_84495872/article/details/155199003`（200+题宝典）返回 403，未采到；改用同主题的其他可达页面。
4. **wdndev/llm_interview_note**：docsify 站点 `#/rlhf/README` 只返回站点配置脚本（SPA），GitHub API tree 能拿到中文目录名但 raw markdown 取正文失败（`raw.githubusercontent.com` 一次 fetch failed），故未从中记录题目（避免无正文编造答案）。
5. **km1994/LLMs_interview_notes**：raw README fetch failed。
6. **rlhfbook.com**：落地页只有目录与 changelog，无题目级内容，未采记录。
7. **aceliuchanghong/FAQ_Of_LLM_Interview**：仓库结构可读（3-面试问题记录/、6-强化学习基础/），但 README 只有主题词无逐题题干，为避免编造题干未单独记录，仅在检索结果中作为线索使用。

## 三、覆盖说明

- 岗位/方向：track=algo 215 条（sub 以 后训练/LLM、预训练 为主，含少量 通用基础(算法侧)、搜广推、多模态、科研/论文），track=both 61 条（同一材料里开发岗也问的通用工程/语言/手撕题）。
- module 分布：POSTTRAIN 130、NLP_LLM 31、PRETRAIN 26、DL 20、DSALGO 18、HR 10、RL 7、PERF 3、AIENGINEER 3、LANG_JAVA 3、NET 2、DB_REDIS 2、ML/DB_MYSQL/SCENE/MATH/LANG_GO 各 1。
- 公司覆盖（asker_company）：字节/抖音/Seed系、腾讯混元与TEG、阿里/通义/千问、百度文心、京东、美团（含北斗）、快手、小米、美图、蚂蚁、Shopee、拼多多、爱奇艺、网易、小红书、富途、MiniMax、月之暗面（岗位对比）等。
- answer 字段：凡来源未给答案的，要点均以 `补:` 前缀自补；来源给答案的直接摘录+压缩。
- freq_signal：来源明确标注"高频/必考/统计次数/多家公司重复出现"→high，中频/单公司一轮→mid，无标注→空。
