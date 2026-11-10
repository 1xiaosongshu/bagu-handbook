# DEV_SERVER 采集来源清单（sources）

- AGENT_ID: DEV_SERVER
- 输出主文件：`C:\Users\13831\Desktop\八股\raw\DEV_SERVER.jsonl`
- 记录数：**202**（自检命令 `python -c "import json;ls=[json.loads(l) for l in open(r'...DEV_SERVER.jsonl',encoding='utf-8') if l.strip()];print(len(ls))"` 输出 202）
- 去重来源 URL：**73**
- track 分布：dev 160 / both 42 / algo 0
- freq_signal 分布：high 131 / mid 6 / 空 65
- 采集方向：服务器开发 / 高性能服务端 / 游戏服务器 / 基础架构（含真实面经 + 岗位考点文章）

## 平台覆盖（记录数）

| 平台 | 记录数 |
|---|---|
| CSDN | 122 |
| 牛客 | 40 |
| 博客园 | 11 |
| 其他（腾讯云社区/GameRes/proginn/php.cn/百家号/quant67） | 12 |
| 掘金 | 5 |
| 面试网站(面灵/码农掘金等，小林coding) | 4 |
| 公众号（腾讯游戏学堂） | 3 |
| 文档/书籍（Skynet 条目、CNKI 论文） | 3 |
| B站（专栏） | 1 |
| GitHub | 1 |

## 主要来源（信息密度排序）

1. 记录秋招服务器开发面经（游戏服务器）字节/网易互娱/B站/米哈游/吉比特/好未来 —— https://blog.csdn.net/weixin_42151279/article/details/110455823 （33 条）
2. 【职场篇】游戏开发社招求职面试指南③——面试总结（网易/米哈游/心动/凉屋）—— https://blog.csdn.net/j756915370/article/details/109901970 （12 条）
3. 13 游戏服务器业务-面试题（Actor/Skynet/调度/热更）—— https://blog.csdn.net/bdarkray/article/details/154181625 （9 条）
4. lua 面试题收集 —— https://blog.csdn.net/weixin_40453090/article/details/158692677 （9 条）
5. 米哈游 服务器开发方向 C++ 一面 面经 —— https://www.nowcoder.com/discuss/868950545078284288 （7 条）
6. 面试八股文对校招的用处有多大？网络编程篇 —— https://www.nowcoder.com/discuss/678244498119364608 （5 条）
7. 米哈游后端开发岗面经-01 —— http://www.nowcoder.com/discuss/929184821304135680 （5 条）
8. Cocos Creator 面试技巧分享（帧同步/状态同步选型）—— https://juejin.cn/post/7538337346598387763 （4 条）
9. Skynet 游戏服务器框架深度解析 —— https://wenku.csdn.net/doc/6xwuxhf913 （4 条）
10. 阿里云公司面试真题（限流/熔断/排查）—— https://www.nowcoder.com/discuss/798535059505414144 （4 条）
11. 京东 AI Agent 开发岗校招一面（含拷打实习游戏后台同步）—— https://www.nowcoder.com/discuss/929134456961531904 （7 条）
12. 网易校招面经（游戏研发服务端）—— https://www.nowcoder.com/enterprise/149/interview （4 条）
13. 小林coding MySQL 面试题 —— https://www.xiaolincoding.com/interview/mysql.html （4 条）
14. 如果你的项目是烂大街 rpc（限流/熔断/注册中心/负载均衡）—— https://www.nowcoder.com/discuss/746038549828452352 （3 条）
15. 其余 50+ 来源各 1~3 条：游戏服务器架构/网关/存档/寻路/ECS/时间轮/内存池/反外挂/火焰图/KCP 等专题文章与面经，URL 已逐条写在 jsonl 的 `url` 字段中。

## 考点覆盖自检（按 topic 计数，前 20）

帧同步与状态同步 9；实体组件ECS 8；同步频率与带宽优化 8；Skynet框架与actor模型 8；游戏服务器架构(进程模型) 7；网关与前后端通信协议设计 6；战斗校验与反外挂 6；场景管理与寻路A* 5；内存池与对象池 5；AOI与九宫格与十字链表 4；长连接管理与心跳 4；存档与脏数据 4；跨服与匹配 4；网络丢包与插值补偿 3；断线重连 3；智能指针shared_ptr 3；网络I/O模型 3；协程在游戏服务器应用 3；火焰图与profiling 3；粘包拆包 2；另有 select/poll/epoll、epoll LT/ET、一致性哈希、熔断限流降级、时间轮、热更新、分布式ID、插值补偿、MySQL/Redis、手撕代码、HR 项目类。

## 抓取失败 / 未覆盖渠道（如实记录）

- 知乎专栏正文全部 403 Forbidden：`zhuanlan.zhihu.com/p/306777683`、`p/656641483`（改抓其 CSDN 镜像 `blog.csdn.net/j756915370/article/details/109901970`）。
- `cloud.tencent.com/developer/information/c%2B%2B%E5%B8%AE...` 搜索结果给出的编码链接 404，已改用正确编码 URL 并复核正文（帧同步/状态同步对比表、表现层坐标误差）后落盘。
- `blog.codingnow.com`（云风博客）WebFetch 返回 406 Session blocked，两条记录（freelist、32 位 Id）的原文取自搜索引擎索引到的该页原话。
- 牛客部分讨论页正文为动态渲染，WebFetch 只取到部分内容：`discuss/929184821304135680` 返回导航与脚本、`discuss/929134456961531904` 只返回 Agent 面经正文，这两处的题面文本来自搜索引擎对该 URL 索引的原文（属于"摘要即题面"，符合采集规范第 4 条例外）。
- `m.blog.csdn.net/*` 一律 301 到 `blog.csdn.net/*`，最终 url 统一写桌面版链接。
- 未拿到服务端具体面经题面的渠道（只搜到招聘 JD、客户端面经或汇总列表页，未记入 jsonl）：莉莉丝、鹰角、沐瞳、TP-LINK、华为 OD、招银/银行科技、Shopee（`iamshuaidi.com/shopee-interview` 仅列表页）、多益网络、西山居、Funplus、Tap4Fun。
- 完全未覆盖的平台：小红书、脉脉、面灵AI（`mj.mianlingai.com` / `www.mianlingai.com`）、卡码笔记（`notes.kamacoder.com`）、`interviewguide.cn`、B站视频（只覆盖 B站专栏）。检索这些站点关键词时未返回游戏服务器方向的直达题面条目。
- 说明：`asker_company` 字段只在确有面经证据时填写（字节/网易互娱/B站/米哈游/吉比特/好未来/心动/凉屋/腾讯/阿里云/京东），知识型文章一律留空，避免伪造公司归属。
