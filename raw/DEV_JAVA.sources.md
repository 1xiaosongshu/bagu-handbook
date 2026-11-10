# DEV_JAVA 采集来源清单

输出文件：`DEV_JAVA.jsonl`，共 **280** 条记录（略超 150~250 目标区间，均为真实抓取内容，未灌水）。
覆盖 **22 个不同 URL**、**8 个平台**：牛客 / 博客园 / 掘金 / GitHub / 面试网站(面灵/码农掘金等，含卡码笔记) / 力扣 / 公众号(腾讯云开发者转载) / 其他(腾讯新闻)。

## 成功来源（均实际打开正文）
| # | 平台 | 来源 | URL | 说明 |
|---|------|------|-----|------|
| 1 | 牛客 | 整理了十几家大厂面经后，这30道Java题几乎年年都考 | https://www.nowcoder.com/discuss/911366869016141824 | 30题逐条拆 |
| 2 | 牛客 | Java现在是真的卷麻了，这些八股不会压根约不到面试 | http://www.nowcoder.com/discuss/911660198962397184 | 分板块高频清单逐条拆 |
| 3 | 博客园 | 2026年9月 Java 面试题整理：200道高频复习清单 | https://www.cnblogs.com/lmcz/p/23004528 | 18板块200题全量提取(curl HTML解析)，选取约86题 |
| 4 | 面试网站 | 面灵AI 后端开发面试高频题Top25热度榜(2026-07版) | https://www.mianlingai.com/topics/backend-hot-interview-questions-2026-07/ | 含热度+出题公司 |
| 5 | 面试网站 | 面灵AI AI Agent面试题与八股文汇总155道(2026面经) | https://www.mianlingai.com/topics/ai-agent-interview-questions-2026/ | 2026新考点(Agent/MCP/Skills/Spring AI) |
| 6 | 面试网站 | 卡码笔记：阿里巴巴面经 | https://notes.kamacoder.com/interview/java/alibaba-interview.html | 16题含完整答案 |
| 7 | 面试网站 | 卡码笔记：美团Java后端技术面经 | https://notes.kamacoder.com/interview/java/meituan-java-backend-tech-3-1.html | 13题含答案 |
| 8 | 面试网站 | 卡码笔记：小红书Java面经 | https://notes.kamacoder.com/interview/java/xiaohongshu-java-interview-4-3.html | 10题含答案 |
| 9 | 面试网站 | 卡码笔记：字节跳动一面Java面经 | https://notes.kamacoder.com/interview/java/bytedance-backend-interview-1-10.html | 含手撕第K大 |
| 10 | 掘金 | 程序员鱼皮：2025热门高频Java面试题200题+答案 | https://juejin.cn/post/7485938326337536051 | 10分类题单全量提取 |
| 11 | 掘金 | 小米Java二面面经 | https://juejin.cn/post/7545699564210241590 | 9题逐条 |
| 12 | 掘金 | 用友美团三面全过(实习高频清单) | https://juejin.cn/post/7257519248032563255 | 面经问题逐条 |
| 13 | 牛客 | 招商银行信息科技岗面经(2026/2027届Java后端) | https://www.nowcoder.com/discuss/938196217295593472 | 一二面+HR面实录 |
| 14 | 牛客 | 长沙Java后端现场一面面经帖 | https://www.nowcoder.com/feed/main/detail/c561139c73504eeba38ffb4ec74aaf76 | 项目深挖/基础/MySQL实录 |
| 15 | 牛客 | jdy京东后端开发面经(已挂) | https://www.nowcoder.com/discuss/922155405713645568 | HR面+项目深挖逐条 |
| 16 | 牛客 | 话题：聊一聊AI面试 | http://www.nowcoder.com/creation/subject/2e9de3f1ab8d4163ad6bc6de77ee0016 | 开发/算法考点重合直接证据 |
| 17 | 力扣 | 讨论区：常见面试算法题合集2 | https://leetcode.cn/discuss/post/1317208/chang-jian-mian-shi-suan-fa-ti-he-ji-2-b-hbkk/ | 手撕题清单(module=DSALGO) |
| 18 | GitHub | Snailclimb/JavaGuide README 题目清单 | https://raw.githubusercontent.com/Snailclimb/JavaGuide/master/README.md | 仓库题目条目原句 |
| 19 | GitHub | doocs/advanced-java README 题目清单 | https://raw.githubusercontent.com/doocs/advanced-java/master/README.md | 高频架构题原句 |
| 20 | 公众号 | 腾讯云开发者(公众号鲲志说)：新鲜出炉java后端高频面经总结 | https://cloud.tencent.com/developer/article/2512056 | 2025-04，含问答式题面 |
| 21 | 其他 | 腾讯新闻：明显感觉到Java后端面试已经完全变了 | https://news.qq.com/rain/a/LNK2025042208420400 | 2026 AI追问趋势佐证 |

## 失败/未采用的渠道（检索式 + 结果）
- 知乎 `2025 Java后端面试最新八股+场景题`：https://zhuanlan.zhihu.com/p/1964777997316891953 → **WebFetch 403 Forbidden**，正文无法打开，仅在搜索结果可见题号目录，按规范未采信。
- 卡码笔记 Java 专栏目录页 https://notes.kamacoder.com/java/：侧边栏题目为 JS 渲染，首次抓取只得板块计数；后经 sitemap.xml 拿到各题页直链，改抓具体面经文章页成功（上表6-9）。
- 牛客 `java大厂面经速览` https://www.nowcoder.com/discuss/860520061339987968 → 列表为聚合卡片，正文题目在子帖内，未逐帖展开，未采用。
- 面试鸭 https://www.mianshiya.com/category/hot → 搜索摘要仅板块介绍，无题面正文，未采用（掘金鱼皮200题与之同源，已由掘金覆盖）。
- javaguide.cn 站内各专题长文（如 Redis/MySQL 面试题总结）→ WebFetch 返回为概要非逐题列表，改用 GitHub raw README 题目清单替代。
- leetcode-cn.com/discuss/topic/ba-gu-wen → 未搜索到可直达的该 slug 页面（不猜测 URL 结构），改用检索到的力扣讨论区算法题合集帖（来源17）。

## 采集方法说明
WebSearch 广度检索 6+ 组检索式 → WebFetch/curl 深读正文（静态页用 urllib 直取同一 URL 原文，规避 WebFetch 摘要丢失题面的问题）→ 逐题拆行。面经类 q 均为原文抄录；来源未给答案的记录 answer 以 `补:` 前缀由采集方补写要点。
