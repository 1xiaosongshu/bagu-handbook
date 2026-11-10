# DEV_CPP 采集来源清单（C++ 开发八股 + C++ 真实面经）

AGENT_ID: `DEV_CPP`  输出文件: `raw/DEV_CPP.jsonl`
采集时间: 2026-10-14  工具: WebSearch 找候选 + WebFetch 抓正文（均走只读抓取代理）

## 一、结果概览

| 指标 | 值 |
|---|---|
| 记录数 | **331** |
| 去重后来源 URL | **29**（要求 >=6，已超） |
| 平台数 | **5**（CSDN / 牛客 / 面试网站(面灵·小林·帅地·卡码) / GitHub / 其他(思否)） |
| track=both（同一材料开发+算法都问） | 136 |
| answer 以 `补:` 开头（来源只列题、要点由我补写） | 17 |
| freq_signal=high | 约 110 |
| 带具体公司 asker_company | 100+ |

模块分布：LANG_CPP 150 / NET 53 / OS 33 / DSALGO 32 / PERF 14 / HR 13 / LINUX 11 / DESIGN 8 / NLP_LLM 6 / SCENE 4 / GAME_SERVER 4 / SEC 1 / AIENGINEER 1 / QUIZ 1

## 二、来源明细（题数由多到少）

| 来源 | 平台 | URL | 记录数 |
|---|---|---|---|
| 小林coding C++面试题 | 面试网站(面灵/码农掘金等) | https://www.xiaolincoding.com/interview/cpp.html | 56 |
| 超全面的后端开发C/C++面经(neverever01，7万字) | CSDN | https://blog.csdn.net/neverever01/article/details/108237531 | 36 |
| 牛客 C++工程师精选面经合集（校招/实习/社招） | 牛客 | https://www.nowcoder.com/experience/640 | 27 |
| 牛客 C++秋招高频自测题 | 牛客 | https://www.nowcoder.com/discuss/914448147210829824 | 21 |
| 25届秋招大厂C++面试八股文总结(零声教育，含B站/大疆/迅雷/金山/网易) | CSDN | https://blog.csdn.net/lingshengxueyuan/article/details/147310477 | 19 |
| 牛客 C++网络编程面经总结｜30道高频题 | 牛客 | http://www.nowcoder.com/discuss/901414939871494144 | 18 |
| 滴滴C++实习面经 | CSDN | https://blog.csdn.net/CS_SKILL/article/details/162014071 | 18 |
| 大厂C/C++ 2023-2025面试答案题汇总 | CSDN | https://blog.csdn.net/2502_94387000/article/details/164065687 | 13 |
| 快手AI Infra一面面经21问全解析 | CSDN | https://blog.csdn.net/Rocky6688/article/details/166949657 | 13 |
| AI Infra工程师的C++与Python底层必修课 | 其他 | https://segmentfault.com/a/1190000048198400 | 11 |
| 牛客 智元机器人内推C++面经 | 牛客 | https://www.nowcoder.com/discuss/767759996862935040 | 10 |
| 牛客 刷了30+家大厂C++面经后的总结 | 牛客 | https://www.nowcoder.com/discuss/924210054524346368 | 10 |
| 牛客 美团后端开发岗面经-03 | 牛客 | http://www.nowcoder.com/discuss/927390794518917120 | 10 |
| 牛客 字节跳动C++面经 | 牛客 | https://www.nowcoder.com/discuss/894531017640296448 | 9 |
| huihut/interview（37k star C/C++面试总结） | GitHub | https://github.com/huihut/interview | 9 |
| Linux系统编程24：核心知识+面试+工业级选型 | CSDN | https://blog.csdn.net/x1649545783/article/details/162843319 | 8 |
| 牛客 2025暑期实习游戏开发/Unity面经总结（腾讯/字节/网易/高德/快手） | 牛客 | https://www.nowcoder.com/discuss/1495985 | 7 |
| 2025-2026年C++专题面试高频知识点洞察(八股精2570条统计) | CSDN | https://blog.csdn.net/ocean2103/article/details/165491855 | 6 |
| 牛客 2024秋招个人面经汇总 | 牛客 | https://www.nowcoder.com/discuss/528655112546308096 | 5 |
| 完美世界校招技术笔试复盘（C++/数据结构/游戏服务端） | CSDN | https://blog.csdn.net/weixin_29001423/article/details/164133355 | 5 |
| 面灵AI 秋招真实面经汇总（金证/同为股份/小厂 C++） | 面试网站(面灵/码农掘金等) | https://mj.mianlingai.com/tag/%E7%A7%8B%E6%8B%9B/ | 4 |
| 网易互娱C++两轮面经 | CSDN | https://blog.csdn.net/weixin_41896265/article/details/120933816 | 4 |
| 牛客 C++必考八股文总结(面了30+大厂) | 牛客 | https://www.nowcoder.com/discuss/924597973177094144 | 3 |
| 腾讯后台研发秋招面试全流程复盘 | CSDN | https://blog.csdn.net/weixin_33826609/article/details/92210393 | 3 |
| 搜狗电话面试：网络/MySQL/Redis/锁/Linux命令 | CSDN | https://blog.csdn.net/TechPioneer_lp/article/details/162041217 | 2 |
| 阿里云 C++后端暑期实习面经（epoll 一路追问） | CSDN | https://blog.csdn.net/TechPioneer_lp/article/details/161900310 | 1 |
| Socket 进阶之路终章：网络编程面试高频考点 | CSDN | https://blog.csdn.net/u011697185/article/details/164033522 | 1 |
| 【C++】面试：网络编程（select/poll/epoll 对比表） | CSDN | https://blog.csdn.net/qq_40344790/article/details/162366348 | 1 |
| 深入理解I/O多路复用：从select、epoll到io_uring | CSDN | https://bbs.csdn.net/weixin_31412781/article/details/100360092 | 1 |

### 抓取方式说明（诚实声明，便于主控判断证据强度）
- **全文深读（WebFetch 返回完整题目+答案正文）**：小林coding(72题原文)、neverever01(101 题目录原文)、牛客 30道网络编程、牛客 C++秋招高频自测题、牛客 刷30+家总结、大厂C/C++ 2023-2025 答案汇总、滴滴面经、完美世界笔试复盘、快手AI Infra 21问、segmentfault AI Infra、美团面经-03、字节C++面经、智元机器人面经、牛客 C++必考八股、huihut/interview(README)、面灵AI 秋招页。
- **题面来自搜索结果摘要（页面正文被前端脚本/登录墙拦截，但摘要本身就是逐字题面）**：牛客 experience/640 的部分条目、CSDN 零声教育大厂清单、Linux系统编程24、Socket 终章、select/poll/epoll 对比表、io_uring 演进文、腾讯复盘、搜狗/阿里云面经、网易互娱面经、牛客 2024 秋招汇总、牛客 2025 游戏实习面经。
- 以上两类都未编造 URL：url 字段即实际访问/检索到的地址；verbatim 字段保留可核对的原句；仅当我自己补写答案时才用 `补:` 前缀（共 17 条）。

## 三、失败/低产出渠道（按要求记录检索式与原因）

| 渠道 | 尝试的 URL / 检索式 | 结果与原因 |
|---|---|---|
| 知乎 | https://www.zhihu.com/question/451327108/answer/2085962825 （检索式「如果你是一个C++面试官，你会问哪些问题」） | **HTTP 403 Forbidden**，正文不可读；改用检索式 `C++ 面经 八股 知乎` 只得到导航信息，未收录。 |
| 掘金 | 检索式 `juejin.cn C++ 秋招 面经 八股 整理 虚函数 STL 内存`、`掘金 C++ 后端 面经 八股 虚函数 智能指针 epoll 高频 juejin.cn` | 命中的多为 CSDN/牛客转载页；`https://juejin.cn/post/7574619023805546534` 正文只有学习路线与阶段安排，**无逐条题面**，按规范未采信，故最终无 掘金 平台记录。 |
| 卡码笔记 | https://notes.kamacoder.com/interview/cpp/ | 页面抓取成功但**只列出面经标题清单（字节/百度/亚信安全/宇视/小鹏/广联达等）与技术分类目录，无题面正文**；子页未逐条打开，0 条入库。 |
| 代码随想录 | https://programmercarl.com/ | 正文为课程/路线介绍，**无具体题目清单可摘**；手撕题改由牛客游戏面经、大厂答案汇总、字节面经等来源覆盖。 |
| 面试鸭 | https://www.mianshiya.com/category/cpp | 抓取返回**纯 CSS/骨架，无题目文本**（需 JS 渲染），0 条入库。 |
| 帅地 | https://www.iamshuaidi.com/3483.html | 只返回 11 条面经链接目录，**无题面正文**；同站 https://www.iamshuaidi.com/tencent-c 亦同。 |
| B站 | 检索式 `B站 C++ 八股 视频 文字稿 面经 虚函数 智能指针 epoll 整理 bilibili` | 未找到可抓取的文字稿/专栏页，搜索结果全部指向牛客与 CSDN，**B站渠道 0 条**。 |
| GitHub 其他仓库 | https://github.com/SnailTyan/cpp_interview（检索式同名）、lisonghui2017/InterviewExperience、CyberZ20 C 类仓库 | 检索未命中 SnailTyan 的 C++ 面试仓库（其仓库为 deep-learning-papers-translation）；实际采用 **huihut/interview**（README 目录，经 raw.githubusercontent.com 直取失败后由检索代理取到目录）。 |
| 牛客部分帖 | https://www.nowcoder.com/discuss/919899206335070208（30道必备C++八股）、https://www.nowcoder.com/discuss/911572695882469376（OPPO/腾讯/小米） | 返回“仅页面脚本/元数据与导航链接，无题面正文”；其题目内容已由同作者其他可抓页面覆盖。 |

## 四、统计口径提示（给主控脚本）

- `topic` 已尽量归一到 `_taxonomy.md` 规范名；只有 15 条左右确无规范名时使用 `topic=OTHER` + `topic_new`（如 `野指针与悬空指针`、`函数指针`、`extern C`、`RAII`、`lambda表达式`、`定时器与时间轮`、`sizeof与数组指针`、`内存分区`、`栈与堆区别`、`coredump调试`、`gdb调试`、`valgrind与ASan`、`Makefile与编译优化`、`RSS与VSS`、`ICMP与ping`、`DDoS与SYNFlood`、`几何判定题`、`switch与if-else`、`C++版本升级取舍`、`移动后对象状态`）。跨源比对时建议 **先按 (module, topic) 聚合，再把 topic_new 与规范名做同义合并**。
- `track=both` 的判定依据：该来源同时面向开发岗与算法/算法工程岗，或题目属于两类岗位共同底盘（进程线程、TCP、死锁、内存对齐、手撕快排/TopK/LRU/线程安全队列、AI Infra 里的 C++ 资源生命周期与移动语义）。证据最强的三类：
  1. 手撕（快排、TopK、LRU、线程安全队列、生产者消费者）——面经同时出现在 C++ 后端与 AI Infra 岗；
  2. 进程/线程/协程区别、死锁四条件——OS 底盘两类都问；
  3. 智能指针/移动语义/内存对齐——算法工程化与部署岗（vLLM/SGLang/CUDA 方向）明确按 C++ 底层追问。
- 2026 新考点已收录：AI Infra/C++ 数据面定位、RAII 管 CUDA 显存、Tensor/Storage/stride、GIL 释放、PyBind11/JIT vs AOT、vLLM(PagedAttention) vs SGLang(RadixAttention)、KV Cache(MQA/GQA/MLA)、continuous batching 与 prefill/decode 混合调度、量化(AWQ/GPTQ/W8A16)、投机解码、Triton vs CUDA、Roofline、profile 定位算子瓶颈，以及 HR/AIENGINEER 类的「你平时怎么用 AI 写代码」。
- 自检命令：
  `python -c "import json;ls=[json.loads(l) for l in open(r'C:\Users\13831\Desktop\八股\raw\DEV_CPP.jsonl',encoding='utf-8') if l.strip()];print(len(ls))"` → **331**
