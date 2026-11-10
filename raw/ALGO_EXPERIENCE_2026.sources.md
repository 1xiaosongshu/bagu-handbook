# ALGO_EXPERIENCE_2026 —— 算法岗 2025-2026 真实面经逐题原题采集说明

AGENT_ID: `ALGO_EXPERIENCE_2026`
输出：`C:\Users\13831\Desktop\八股\raw\ALGO_EXPERIENCE_2026.jsonl`
最终自检：`python -c "import json;ls=[json.loads(l) for l in open(r'C:\Users\13831\Desktop\八股\raw\ALGO_EXPERIENCE_2026.jsonl',encoding='utf-8') if l.strip()];print(len(ls))"` → **400**
（校验项：id 全部唯一、无同 URL 同题重复、q 长度 ≤120 字、verbatim ≤200 字、17 个必填字段全部存在、UTF-8 无 BOM、无裸换行）

## 一、总量与分布

- 记录数：**400**
- 不同来源 URL：**39**
- 平台（5 个）：牛客 192 / CSDN 110 / 面试网站(面灵·码农掘金等) 90 / GitHub 7 / B站 1
- track：`algo` 244、`both` 156（**39.0%** 为"算法岗面经里的通用后端·CS基础·代码·HR 题"，落在预期的 30%~50%）
- level：校招 291 / 社招 34 / 实习 33 / 不清楚 1（余为面经原文未标注）
- module 覆盖 25 个：NLP_LLM 58、AIENGINEER 56、DSALGO 50、POSTTRAIN 32、RECSYS 25、HR 20、PERF 15、DL 14、ML 14、DB_REDIS 8、CV 7、RL 7、SPEECH 6…
- 传统开发八股 module（NET/OS/LANG_*/DB_*/MQ/LINUX/DIST/DESIGN/SEC）单条计数：**27**；加上 DSALGO 通用手撕与框架/设计题，"非算法专业题"实际体量远大于此（体现在 156 条 both）

## 二、来源清单（39 个 URL，按记录数降序）

### 面灵 / 面灵面经（www.mianlingai.com、mj.mianlingai.com）90 条
1. https://www.mianlingai.com/topics/ai-agent-interview-questions-2026/ —— AI Agent 155 道大厂真题（2026-09），每题括号标注实际出题公司，37 条
2. https://www.mianlingai.com/topics/llm-agent-interview-questions-2026/ —— 265 道大模型算法岗+AI应用开发岗真题（2026-08），九大主题，33 条
3. https://mj.mianlingai.com/interview/360-ai-application-first-round-2925722/ —— 360 AI 应用开发一面（2026-10），含 ConcurrentHashMap/MQ/树层序遍历，6 条
4. https://mj.mianlingai.com/interview/alibaba-qwen-agent-second-round-2921267/ —— 阿里千问 Agent 开发二面，含手写快排，5 条
5. https://mj.mianlingai.com/interview/ai-8-questions-2924260/ —— 16 家 AI 公司面经汇总 8 道高频题，5 条
6. https://mj.mianlingai.com/interview/ant-group-tech-2923791/ —— 蚂蚁集团二面（CIO 线）CLI 编译分发/Skill + HR，2 条
7. https://mj.mianlingai.com/interview/ai-rag-troubleshooting-2924376/ —— RAG 取不到数据排查，1 条
8. https://mj.mianlingai.com/interview/ai-company-interview-high-frequency-topics-937796073798516736/ —— 35 家 AI 公司考点热度统计（ML基础>项目深挖>Transformer），1 条
   （另核对了 /companies/（736 家）、/positions/、/tags/、/jobs/ 导航页：仅公司名+条目数，无题目正文，故未产出记录）

### 牛客（nowcoder.com）192 条
9. https://www.nowcoder.com/discuss/927382851983544320 —— 美团算法岗面经-04（面经01-05，2026-01/02）：OneRec、RQ-VAE、MMoE/PLE、GRPO/GSPO/DAPO、熵崩溃、MLA、手撕 AUC、N 皇后、赛马题 —— 30 条
10. http://www.nowcoder.com/discuss/934238226980622336 —— 小红书大模型算法岗面经-02（面经01-05，2026-03/04）：**Redis 集群 Lua 原子性、令牌桶限流、秒杀超卖、ZSet 结构、TTL 惰性删除、if 嵌套方案、Go GMP、JSON diff、括号匹配** —— 27 条
11. https://www.nowcoder.com/discuss/646037378791940096 —— 大模型 LLM 面试题总结（2026-09，14 个分类） —— 26 条
12. https://www.nowcoder.com/discuss/925523582761857024 —— 字节大模型算法岗（强化学习方向）+ 得物电商搜索推荐一面（2026-08） —— 21 条
13. https://www.nowcoder.com/discuss/921942397339082752 —— 字节跳动大模型算法岗面经-02（2026-05/07） —— 20 条
14. https://www.nowcoder.com/discuss/882573284426932224 —— 快手面经总结【05/09】10 场（AI 应用算法/NLP 实习/推荐二面/大模型团队，同时含后端场做对照） —— 18 条
15. https://www.nowcoder.com/discuss/922592377364041728 —— 拼多多大模型算法一面（2026-07）：SFT 数据、GRPO 原理、reward hacking、vLLM/FlashAttention、rand7→rand10 —— 12 条
16. https://www.nowcoder.com/discuss/934254714856669184 —— 京东大模型算法岗面经-01（面经05/06，2026-04）：**LPUSH/LTRIM 窗口、设计模式、面向对象原则、秒杀系统设计、学习方法、DPO/PPO、SGD** —— 11 条
17. https://www.nowcoder.com/creation/subject/8603768d1f224b6bbaa48c6b32880a1a —— 大模型面经话题（美团算法一面/字节番茄多模态/淘天一面/小红书后训练） —— 9 条
18. https://www.nowcoder.com/enterprise/715/interview —— 小红书校招面经页（多模态算法实习一二面、后训练一面） —— 6 条
19. https://www.nowcoder.com/discuss/924823622970003456 —— 腾讯大模型算法岗面经-01（2026-07/08，含微信支付） —— 5 条
20. https://www.nowcoder.com/discuss/927019117670928384 —— 百度大模型算法岗面经-06（DPO/PPO、多模态 DPO 数据构造） —— 3 条
21. https://www.nowcoder.com/feed/main/detail/6e53cc7af7104524ba45a6bfd234f352 —— 得物算法工程师（策略）一面（推理时延吞吐、搜索二维矩阵 II） —— 2 条
22. https://www.nowcoder.com/discuss/934254955836297216 —— 京东大模型算法岗面经-02（M-RoPE 追问） —— 2 条

### CSDN（blog.csdn.net / devpress）110 条
23. https://blog.csdn.net/weixin_44025655/article/details/145514439 —— 拼多多/猿辅导/网易云音乐 NLP 算法面经（2025-02）：**最长回文手撕、LR/GBDT/SVM+拉格朗日、EM 与 Jensen、辛普森悖论、SQL 题、进程线程** —— 26 条
24. https://blog.csdn.net/m0_63171455/article/details/157363716 —— AIGC 大模型面经汇总（字节多模态、饿了么 AIGC；含牛客原帖引用） —— 12 条
25. https://blog.csdn.net/EnjoyEDU/article/details/147058475 —— 百度大模型岗一面/二面（股票四连手撕、手写 Tokenizer） —— 12 条
26. https://blog.csdn.net/EnjoyEDU/article/details/161382320 —— 2026 大模型应用开发秋招面经，**"传统八股"分类原文**：Go GMP/GC、Python 内存与 GC、Redis mget/zset、MySQL 索引/隔离级别/MVCC、分布式锁、Kafka Rebalance 与不丢数据、FastAPI、TCP 粘包、HTTP2、Linux 调优与进程定位 —— 9 条
27. https://blog.csdn.net/ytt0523_com/article/details/160628108 —— 南大 CS 硕士大厂 Agent 应用算法岗（Memory/推理断层/Tool Usage/两数之和 II/合并 K 链表） —— 8 条
28. https://blog.csdn.net/enjoyedu/article/details/148421517 —— 2025 大模型算法工程师面试题汇总 —— 6 条
29. https://blog.csdn.net/weixin_38037405/article/details/137190666 —— 滴滴机器学习算法岗（好的 embedding 怎么评估、QKV、scale 与 d、手撕打家劫舍） —— 6 条
30. https://blog.csdn.net/m0_63171455/article/details/140008464 —— 国内 20 家大模型岗面经（MiniMax numpy 手写 MLP 训练+梯度校验、商汤高分辨率/OCR grounding、零一万物手写 self-attention、蚂蚁风控 OCR 数据、字节哈希表/蓄水池采样） —— 5 条
31. https://blog.csdn.net/libaiup/article/details/156134607 —— 22 家大厂实录（**阿里夸克 cross 面问 probability+脑筋急转弯+OS**、商汤 leetcode+手写 MHA、潞晨模型切分、蚂蚁 research/engineering 不分） —— 5 条
32. https://devpress.csdn.net/v1/article/detail/158499150 —— 2026 春招大模型八股（MHA/MQA/GQA、Scaling Laws、架构对比、位置编码与 RoPE） —— 5 条
33. https://blog.csdn.net/zz12345600354/article/details/139794252 —— 大模型算法实习"通用面试内容"，**原话：通用内容适用于算法、后端开发、数据开发等研发岗，可「一稿多用」** —— 4 条
34. https://blog.csdn.net/2201_75499313/article/details/136075328 —— 美团/理想大模型算法实习（NL2SQL 项目拆解、HR 优缺点/岗位职责/入职时间） —— 4 条
35. https://blog.csdn.net/m0_57081622/article/details/159798716 —— 一周 7 个大模型算法岗 offer（DPO 为何稳、多数元素、多模态训练逻辑） —— 3 条
36. https://blog.csdn.net/2201_75499313/article/details/137384455 —— 美团大模型算法实习（P-Tuning、训练指标与步数、llama-factory、DPO、二分旋转数组） —— 3 条
37. https://blog.csdn.net/jiangjunshow/article/details/160287944 —— 2026 校招 AI 岗手撕清单（手写 softmax/交叉熵/单层全连接 + 二分/快排/链表反转/LIS/最大子数组和） —— 2 条

### GitHub 7 条
38. https://github.com/bcefghj/learn-cs336/blob/main/interview/06-面经汇总.md —— 17 场面经按「公司/岗位/轮次/难度」表格化；代码题含 sqrt 保留 6 位小数、合并 K 个有序链表、滑动窗口最大值、二叉树 LCA、拓扑排序/图 BFS、KMP/Trie、并查集/最短路、大数相加/高精度乘法、并行前缀和、反向传播草图、CUDA warp/bank conflict

### B站（视频文字稿，经 page.sm.cn 可访问镜像读取）1 条
39. https://page.sm.cn/blm/video-page-710/video?h=www.bilibili.com&id=26_e1fcaa26f8c946dcfc875d2296640efb —— 0 基础大厂大模型算法实习经验：**把 LeetCode Hot100 当算法岗手撕大纲、被两次手撕多头注意力**

## 三、公司覆盖（asker_company 去重后 52 个取值）
主力：字节跳动/字节(Seed、抖音、剪映、番茄、RL 方向) ≈87、快手 ≈45、美团 ≈40、小红书 ≈39、京东 ≈29、拼多多 ≈27、阿里系(淘天/阿里妈妈语义的电商搜索/通义·千问/阿里云/夸克/饿了么/阿里巴巴/蚂蚁) ≈45、百度 ≈18、腾讯(含微信支付) ≈14、得物 ≈10、DeepSeek ≈6、智谱、MiniMax、零一万物、商汤、潞晨科技、360、滴滴、猿辅导、网易/网易云音乐、理想、Shopee、蔚来、携程、唯品会、货拉拉、TikTok、腾讯混元、阿里千问、OPPO、拼多多、通义、月之暗面(Kimi 长上下文)、大疆 等。
未采到独立面经正文的公司：华为、B站(公司岗)、知乎(公司岗)、米哈游、旷视、银行/国企科技岗（仅在面灵 /companies/ 列表页看到"农业银行信息科技岗面经合集"入口，未打开正文，可交由下一批补充）。

## 四、抓取与判定方法
1. 先用 10+ 组检索式做广度（面灵按主题/公司/岗位、牛客 discuss+enterprise+creation 话题+feed、CSDN、GitHub、B站/小红书镜像、知乎、掘金、力扣、脉脉），再用 WebFetch 逐页打开正文。
2. 每读完 1~2 个来源立刻落盘追加（共 9 次批次写入），避免中断丢数据。
3. **一场面经逐题拆条**；"深挖项目"拆成具体问题（指标怎么量化、为什么选该模型/底座、数据集怎么构建、badcase 怎么归因）。
4. **非算法专业题一律照实拆条**：Redis/MySQL/Kafka/Go GMP/Python GC/Linux 排查/设计模式/OOP 原则/秒杀系统/TCP 粘包/HTTP2/进程线程/概率与智力题/SQL/JSON diff/框架 API/HR 与反问 —— 这类记录 track 统一标 `both`。
5. `why_common` 只在来源明确说明"开发/算法都问"或同一题同时出现在两类岗位面经时填写，且摘录原话（例：面灵 16 家汇总的"Agent 开发和传统前后端开发，最大的区别是什么？"；CSDN 139794252 的"通用的面试内容可以适用于不同的研发岗，包括算法、后端开发、数据开发等等，可以'一稿多用'"；面灵 360 一场内 Java 集合八股与算法题同场；阿里夸克 cross 面"问了 probability 和脑筋急转弯，最后问一些 OS 的问题"）。
6. `freq_signal`：来源标注"几乎必问/高频/超高频/主线占比最高/100%问"→ high；标注难度星级或同题多次出现 → mid；仅出现一次无标注 → 空。
7. `answer` 全部填写；面经只列题不给答案的以 `补:` 前缀补写要点。
8. URL 全部为实际访问地址，未做任何结构猜测；聚合题库页（无具体公司）在 asker_company 写 `未标注(大厂通用题库)` 或 `多厂…`，便于主控过滤。

## 五、失败渠道（如实记录）
- **知乎**：`zhuanlan.zhihu.com/p/694464483`、`p/683860215` 直读返回 **403 Forbidden**；`p/2058150232085607301`、`p/2045561625164374358`、`p/679841725` 只能拿到搜索摘要、正文不可核对题面，按规范未入库。
- **小红书**：`page.sm.cn/blm/midpage-317/index?...id=28_15a2637d738b8ce4047533cf53aa2581`（"大厂逃亡计划之小红书大模型算法面经"）打开后只有作者自述与"后续分享"引言，**无逐条题面**；`...id=28_1148f19bb2ab7c76e6be7ab3135dde28` 只有薪资/权重统计；`xiaohongshu.com` 原生页需登录。故小红书未产出记录（其统计口径信息未拆条）。
- **掘金**：检索只命中 MCP 科普/汇总文（如 `juejin.cn/post/7495598542405730331`），无逐题面经，未采集。
- **力扣讨论区**：`leetcode.cn/circle/topic/yan-fa-gang-mian-jing/` 返回 **404**，未找到可匿名读取的算法岗面经专区正文。
- **脉脉 / 一亩三分地**：无可匿名访问的具体面经正文（结果只有"可在一亩三分地搜面经"的转述，无题面）。
- **GitHub `aceliuchanghong/FAQ_OF_LLM_Interview`**：raw 与页面直读失败/仅目录级信息，且 README **不标注公司/岗位/轮次**，不符合"真实面经逐题"要求，未入库；`adongwanai/AgentGuide` README 只给出"小红书 AI 算法岗面经题库"入口名，正文被截断，未入库。
- **牛客部分 discuss 页前端渲染**（924823622970003456、934254714856669184 的完整面经列表、927019117670928384 面经 02 之后）：WebFetch 只返回导航/脚本。处理方式：用同一 URL 的搜索引擎正文快照中的**题面原文**逐条核对后入库，`verbatim` 保留可回溯原句；若快照亦无题面则放弃该场。
- **面灵 /companies/ /positions/ /tags/ 列表页**：只有公司名与条目计数，无题目正文，未产出记录。

## 六、可直接用于频次比对的口径提示
- 算法侧证据主体是 2026 年（3-10 月）面经；`date` 已尽量精确到月。
- 想做"算法岗也问开发八股"的频次：筛选 `track="both"`（156 条），或筛 `module ∈ {NET,OS,LANG_*,DB_MYSQL,DB_REDIS,MQ,LINUX,DIST,DESIGN,SEC,DSALGO,HR,QUIZ}`。
- 想做"重合高频考点"：按 `module+topic` 归一后计数即可，本批 topic 已基本复用 `_taxonomy.md` 规范名，OTHER 全部带 `topic_new`（如 Agent Skill机制、大规模工具检索、Agent死循环防护、GSPO与DAPO、在线策略蒸馏OPD、语义ID与RQ-VAE、知识库版本控制、CLI编译分发与Skill、LLM生成Embedding、Query理解与改写、牛顿迭代求平方根、蓄水池采样 等）。
