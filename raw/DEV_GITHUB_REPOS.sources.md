# DEV_GITHUB_REPOS 来源清单（GitHub 结构化题库盘点）

AGENT_ID: DEV_GITHUB_REPOS　|　输出：`raw/DEV_GITHUB_REPOS.jsonl`（393 条，其中 freq_signal=high 255 条）
平台覆盖：GitHub(371) / 文档-书籍(12，小林coding 图解网络站点) / CSDN(7) / 博客园(3) —— 4 个平台，17 个来源，134 个不同 URL。
抓取方式：`curl`/GitHub REST API 取仓库元数据与 git tree（文件清单），正文用 raw.githubusercontent（因网络抖动改用 gh-proxy.com 与 cdn.jsdelivr.net 镜像读取原文），非 GitHub 页面用 WebSearch+WebFetch。
说明：凡 file 级 URL（github.com/…/blob/…）均由 git-tree API 确认路径真实存在后再写入；仓库级 URL 用于目录型来源。

## 一、已取到题目的仓库

| 仓库名 | star | 最近更新 | 覆盖方向 | 取了多少条 | 直达链接 |
|---|---|---|---|---|---|
| Snailclimb/JavaGuide | 158999 | 2026-10-12 | Java后端/中间件/分布式/CS基础（含 AI 应用开发章节） | 57 | https://github.com/Snailclimb/JavaGuide |
| doocs/advanced-java | 79152 | 2026-09-24 | Java 高并发/分布式/MQ/缓存/分库分表/高可用 | 21 | https://github.com/doocs/advanced-java |
| huihut/interview | 38247 | 2026-09-17 | C/C++、STL、数据结构算法、OS、网络、网络编程、数据库、设计模式、编译链接 | 22 | https://github.com/huihut/interview |
| 0voice/interview_internal_reference | 37258 | 2025-10-22 | 阿里/华为/百度/美团/头条/京东 真实面试题 + MySQL/Redis/ZK/Mongo 篇 | 31 | https://github.com/0voice/interview_internal_reference |
| AobingJava/JavaFamily | 36993 | 2025-11-03 | Java 面试全家桶（jvm/并发/集合/缓存/mq/计算机网络/面经） | 0（正文多为外链公众号，仅目录可用，未取条目） | https://github.com/AobingJava/JavaFamily |
| CyC2018/CS-Notes | 186227 | 2024-08-21 | 算法(剑指Offer/Leetcode)、OS、网络/HTTP/Socket、数据库、Java、系统设计 | 9 | https://github.com/CyC2018/CS-Notes |
| InterviewMap/CS-Interview-Knowledge-Map | 18226 | 2020-05-03 | 前端/JS/框架/网络/算法（偏前端，与双九后端+算法方向重合低，已停更） | 0 | https://github.com/InterviewMap/CS-Interview-Knowledge-Map |
| youngyangyang04/leetcode-master（代码随想录） | 62668 | 2026-08-03 | 手撕算法刷题路线（314 篇题解） | 0（作为 DSALGO 手撕来源索引，题目已由 CS-Notes/面经覆盖，避免重复灌水） | https://github.com/youngyangyang04/leetcode-master |
| NotFound9/interviewGuide（大厂面试指北） | 4016 | 2023-08-07 | Java基础/JVM/并发/MySQL/Redis/Kafka/ZK/系统设计/Linux | 0（已停更，条目与 JavaGuide 高度重复） | https://github.com/NotFound9/interviewGuide |
| hello-java-maker/JavaInterview | 4997 | 2024-05-03 | Java 面试 + 算法真题汇总 | 0（多为外链/汇总目录） | https://github.com/hello-java-maker/JavaInterview |
| 0voice/Campus_recruitment_interview_questions | 4051 | 2025-07-16 | 1000+ 道 2026 届真实校招题（阿里/腾讯/字节/百度/京东/网易/嵌入式/前端等 60+ 公司目录） | 37 | https://github.com/0voice/Campus_recruitment_interview_questions |
| guaguaupup/cpp_interview | 2282 | 2024-09-09 | C++ 语言/内存/虚函数/STL + Linux 系统调用/IO多路复用/零拷贝/服务器 | 24 | https://github.com/guaguaupup/cpp_interview |
| iswbm/golang-interview（Go语言面试宝典） | 244 | 2026-01-26 | Go 基础/进阶/原理（GMP、slice、map、GC、逃逸、defer、channel、context） | 12 | https://github.com/iswbm/golang-interview |
| wdndev/llm_interview_note | 15236 | 2026-06-14 | 大模型全栈八股：架构/训练数据/分布式训练/SFT/推理/RLHF+RAG+评估 | 24 | https://github.com/wdndev/llm_interview_note |
| km1994/LLMs_interview_notes（大模型面试宝典） | 2620 | 2026-10-11 | 800+ 高频大模型面试考点（基础/进阶/微调/RAG/PEFT/推理/预训练/评测/RL/显存/分布式/Agent/Tokenizer） | 18 | https://github.com/km1994/LLMs_interview_notes |
| aceliuchanghong/FAQ_Of_LLM_Interview | 2054 | 2026-09-17 | 大模型算法岗题库 + 2024/2025/2026 真实面试记录（淘天/赛力斯/南瑞/美团/商汤绝影/蚂蚁等） | 36 | https://github.com/aceliuchanghong/FAQ_Of_LLM_Interview |
| adongwanai/AgentGuide | 10808 | 2026-09-15 | AI Agent/大模型面试（theory/RAG/Agent/coding/算法岗专卷/开发岗专卷 + 1000 篇小红书AI算法岗面经整合，含搜广推分区） | 68 | https://github.com/adongwanai/AgentGuide |
| zhouzhupianbei/AgentInterview | 17 | 2026-09-12 | AIGC 时代开发者/AI 算法面试指南（题库+系统设计案例库，2026 新仓库） | 4 | https://github.com/zhouzhupianbei/AgentInterview |
| chehongshu/machine-learning-interview-chinese | 84 | 2022-05-13 | 全中文机器学习/深度学习算法工程师基础题（KNN/LR/树/SVM/聚类/PCA/反向传播） | 8 | https://github.com/chehongshu/machine-learning-interview-chinese |

## 二、非 GitHub 补充来源（用于平台多样性与质量佐证）

| 来源 | 时间 | 方向 | 条数 | 链接 |
|---|---|---|---|---|
| 小林coding 图解网络目录（xiaolincoding.com，GitHub 侧未找到对应仓库，内容以站点为准） | 2026-07 | 网络/TCP/HTTP/HTTPS/抓包（开发+算法通用基础） | 12 | https://www.xiaolincoding.com/network/ |
| 博客园·小林coding（MySQL 锁/NULL 存储、TCP 序列号） | 2026-06 | MySQL/网络 | 3 | https://www.cnblogs.com/xiaolincoding/p/ |
| CSDN·青松【NLP算法面经】百度算法岗三面复盘（含大模型高频面题整理） | 2025-03 | 机器学习/深度学习/手撕/智力题 | 7 | https://blog.csdn.net/weixin_44025655/article/details/145996611 |

质量佐证（搜索/浏览但未取条目）：牛客帖《GitHub 这份校招面试题库火了，但你真的会用吗？》推荐 0voice/Campus_recruitment_interview_questions（https://www.nowcoder.com/discuss/777182489998565376，正文为前端渲染，仅能读到标题与仓库指向）；另一牛客帖推荐同一仓库并列出模块（OS/网络/Redis/数据库，https://www.nowcoder.com/discuss/777539762830831616）。

## 三、失败/未命中的渠道（不编造，未写入记录）

1. `SnailTyan/cpp_interview` —— GitHub API 404（该 owner 无此仓库，实际 C++ 八股仓库为 `guaguaupup/cpp_interview`，已替换收录）；`SnailTyan/quora` git-tree 404（仓库不存在/改名）。
2. `xiaolincoding` GitHub 组织与 `xiaolincoding/CS-Base`、`xiaolincoding/interview_guide` 均 404；`user:xiaolincoding` 搜索返回 422。结论：小林coding 的图解系列未在 GitHub 开源，以官网 xiaolincoding.com / 博客园镜像为来源。
3. `barrywang/*`（仅 2 个无关仓库）、`tonybai-topics/tonybai`（各分支 404）、`SystemDesign-Interviews/interview-questions-zh`、`CyberSuzaku`、`iamgyx`、`kanghenbaobei`、`vischrit`、`michael-lin`、`WangShuyuan`、`NLP-Interview`、`Data-Interview`、`hello系统设计`（仓库形式）均未在 GitHub API 命中同名可用仓库。
4. GitHub 搜索词 `推荐系统 面试 八股`、`推荐 广告 搜索 面试 算法`、`算法岗 面试 大模型 八股`、`搜广推` 命中的多为论文/实践聚合仓库（如 Doragd/Algorithm-Practice-in-Industry，搜广推工业实践文章聚合，非题库），因此搜广推题目取自 AgentGuide 的《1000 篇小红书 AI 算法岗面经》分区（搜索与检索/推荐模型/CTR-CVR/广告算法/冷启动/指标实验）与 FAQ_Of_LLM_Interview 面经。
5. `javaguide/*`、`interview_guide` 等猜测路径 404；JavaGuide 正确仓库是 `Snailclimb/JavaGuide`。
6. 网络限制：github.com 与 raw.githubusercontent.com 直连多次超时/连接重置，改用 gh-proxy.com、cdn.jsdelivr.net 与 data.jsdelivr 文件清单；api.github.com 未认证配额 60/小时，中途耗尽（403 rate limit），因此部分仓库 star/更新时间改用 search API 返回值，未再重复请求。

## 四、字段与统计约定

* module/topic 严格按 `_taxonomy.md` 归一，topic=OTHER 的条目已填 topic_new。
* track=dev 231 条、algo 134 条、both 28 条（both 主要来自 AgentGuide 明确标注「岗位：通用/算法岗+开发岗都考」的题，以及小林图解网络这类通用基础）。
* freq_signal=high 255 条（来源明确写「面试常客/必考/高频/真题」，例如 JavaGuide「TCP 三次握手和四次挥手(面试常客)」、AgentGuide「必考⭐⭐⭐」「公司：字节、阿里（高频）」、km1994「800+ 高频面试考点」、AgentGuide 小红书面经每条目带公司名）。
* answer 多为对仓库正文的提炼；当仓库只给题面（文件名式条目）时以「补:」前缀标注。
