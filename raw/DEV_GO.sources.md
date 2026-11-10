# DEV_GO 采集来源清单（AGENT_ID = DEV_GO）

输出：`DEV_GO.jsonl`，共 **209 条**记录；**34 个不同 URL**；覆盖平台 **9 个**：牛客、掘金、CSDN、博客园、GitHub、知乎、B站、面试网站(面灵/码农掘金等)、其他(腾讯云开发者社区/华为云等)。

采集范围：Go 后端 / 云原生 / 中间件与基础架构方向的八股 + 真实面经（含 2026 新考点：Agent/MCP/Skill/向量库/推理网关）。

## 来源明细

### 面经类（逐题拆解）
| # | 来源 | URL | 平台 | 说明 |
|---|------|-----|------|------|
| 1 | 后端/全栈面经一次性放出（百度北京后端 2026-08 纯八股 46 问） | https://www.nowcoder.com/discuss/932058602422956032 | 牛客 | WebFetch 全文逐题抄录 |
| 2 | 26届暑期QQ后台开发二面凉经（腾讯） | https://www.nowcoder.com/feed/main/detail/fa7ccbbcb2984823806006595b16da4f | 牛客 | WebFetch 逐题抄录(65条原话) |
| 3 | 被迫内卷的man（腾讯云Go一面+百度一面/二面） | https://www.nowcoder.com/profile/149772688 | 牛客 | 搜索摘要含完整题面，已核对 |
| 4 | 腾讯后端开发岗面经 01/02/04/06（2026 合集） | https://www.nowcoder.com/discuss/922860300762611712 / 924491135685234688 / 924492374045118464 / 924807867226411008 | 牛客 | Agent/MCP/Go基础高频 |
| 5 | 后端太卷了吧（米哈游golang / bilibili服务端 2026） | https://www.nowcoder.com/feed/main/detail/7bbbef101fd2468d95361486496c5c53 | 牛客 | 数据分析Agent深挖 |
| 6 | 快手暑期实习面经 | https://www.nowcoder.com/feed/main/detail/2a2163d9018c49e492ca508650a70401 | 牛客 | 中间件选型拷打30min |
| 7 | 面经记录\|社招（新片场Go一面） | https://www.nowcoder.com/discuss/512257122206298112 | 牛客 | channel重复关闭 |
| 8 | Go常见八股整理与解析 | https://www.nowcoder.com/discuss/617667868515229696 | 牛客 | GMP答法+CFS对比 |
| 9 | 刚出的百度面经：从GMP到库存扣减 | https://juejin.cn/post/7622970046429184043 | 掘金 | WebFetch 逐题+答案 |
| 10 | 15~30K，3年以上golang开发经验面经 | https://juejin.cn/post/7493473243576352804 | 掘金 | WebFetch 11题带答案 |
| 11 | 2025 GO开发岗位面试真题分析（168道带出现次数） | https://juejin.cn/post/7524308480909344806 | 掘金 | freq_signal 依据出现次数 |
| 12 | 万字长文2024最全Go面经汇总（腾讯/字节/阿里） | https://juejin.cn/post/7434352545870184485 | 掘金 | WebFetch 返回为摘要，题面取自搜索原文 |
| 13 | 多家大厂php+go面经八股文 | https://juejin.cn/post/7361618046597398528 | 掘金 | GMP队列细节 |
| 14 | 一天约了4个面试复盘（云原生/运维K8s+Go） | https://www.cnblogs.com/wangzhongyang/p/17175441.html | 博客园 | WebFetch 逐题抄录 |
| 15 | go面经（1）牛客面经整理 | https://blog.csdn.net/2302_80304843/article/details/158947283 | CSDN | WebFetch 9题 |
| 16 | 百度golang后端日常实习面经三轮 | https://blog.csdn.net/m0_48634217/article/details/106987064 | CSDN | 搜索摘要含完整题面 |
| 17 | 好多kafka难题啊（Go后端5年面经） | https://blog.csdn.net/w425772719/article/details/141918968 | CSDN | WebFetch |
| 18 | 2024百度文库golang后端一面+二面 | https://m.bilibili.com/opus/953278453923184661 | B站 | 手撕交替打印/智力题 |
| 19 | 京东后端开发面经（Go+运维平台） | https://zhuanlan.zhihu.com/p/676044964 | 知乎 | 中间件选型/项目深挖 |
| 20 | 面灵面经聚合站（百度秋招/小黑盒Go/帆软/百度多场合集） | https://mj.mianlingai.com/ | 面试网站(面灵/码农掘金等) | 题面来自站内搜索结果原文 |
| 21 | 2026大厂Go后端通关手册：35道高频面试题 | https://cloud.tencent.com/developer/article/2647941 | 其他 | WebFetch 全35题题面 |
| 22 | 快手java实习二面（本地生活·中间件方向） | https://m.blog.csdn.net/renhai1/article/details/148588458 | CSDN | 中间件选型/AI融合 |

### 题库/知识清单类
| # | 来源 | URL | 平台 | 说明 |
|---|------|-----|------|------|
| 23 | xiaobaiTech/golangFamily 超全golang面试题合集 | https://github.com/xiaobaiTech/golangFamily/ (README raw 全文抓取) | GitHub | 30条Go核心题 |
| 24 | JavaGuide 2026分布式系统面试题总结 | https://javaguide.cn/distributed-system/distributed-system-interview-questions.html | 面试网站(面灵/码农掘金等) | CAP/Raft/一致性哈希 |
| 25 | Go pprof 与火焰图实战 | https://blog.csdn.net/gitblog_00880/article/details/151491672 / https://m.blog.csdn.net/SimTrans/article/details/153408616 | CSDN | PERF考点 |
| 26 | Prometheus+Grafana 可观测性 | https://blog.csdn.net/ll945608651/article/details/143113217 / https://m.blog.csdn.net/FuncFun/article/details/153815193 | CSDN | Pull/SD/指标类型 |
| 27 | Go云原生 Operator+Istio 实战 | https://blog.csdn.net/Bruce2048/article/details/159549115 / https://blog.csdn.net/qq_65032048/article/details/166575801 / https://www.php.cn/linux-3131452.html | CSDN/其他 | K8s operator/Service Mesh |

## 尝试过但未能深抓的渠道（如实记录）
- learnku(Golang中文社区)/一亩三分地/Golang Cafe：站内检索未见独立成篇的新Go面经，未采集。
- 卡码笔记/小林coding：无 Go 专门篇（小林coding以网络/MySQL为主），未采 Go 题。
- Awhysing/Go-Interview、tech-school(tonybai)、barrywang 等 GitHub 仓库：搜索结果未直接命中可信仓库页，为避免编造 URL 未收录；实际采到 golangFamily 与 interview-go(经CSDN介绍页佐证，未单独成条)。
- goclub.space（多人共建Go社区）：仅在B站视频简介提及，未做直接抓取验证，弃用。
- 面灵面经主页直接抓取未渲染题单，采用其搜索摘要中的逐题原文（标注 verbatim）。
- 掘金 WebFetch 部分页面被渲染为摘要：题面均改用搜索返回的原文片段核对，未编造。

## 统计特征（供主控参考）
- track 分布：dev 134 / both 75。both 集中在：OS进程线程协程、NET(TCP/TLS/DNS/epoll)、Redis数据结构、MySQL(MVCC/日志/B+树)、手撕(LRU/链表/二分)、Raft/一致性哈希、概率智力题、RAG/向量检索——即"开发/算法都考"的公共带。
- Go 语言专属题（GMP/channel/map/slice/GC/逃逸/panic）全部标 dev，是开发岗独享核心区。
