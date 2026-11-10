# DEV_NOWCODER_2026 · 来源清单与覆盖说明

采集对象：**2026 届（重点 2026 年 8–10 月秋招）真实面经原题**，逐题拆条，track 以 dev 为主。
唯一数据输出：`raw/DEV_NOWCODER_2026.jsonl`（413 条，UTF-8，每行一个 JSON，已用 `json.loads` 逐行校验通过）。

## 统计概览

- 记录数：413（去重规则：同一 URL + 同一 module+topic/topic_new 只记一次；单篇超长合集另设 45 条上限，避免单一来源在频次统计中权重过高）
- 不同来源 URL：35
- 平台：面试网站(面灵/码农掘金等)、牛客、CSDN、其他（阿里云开发者社区）、力扣 —— 共 5 类
- 岗位子方向覆盖（均已归一到 _taxonomy 的 sub 枚举）：Java后端、C++后端、Go后端、通用基础(开发侧)（含原"后端通用"多语言混合面经）、测开、客户端、大数据开发、AI工程/Agent开发、驱动/嵌入式、游戏服务器
- 时间分布：2026-10（169）、2026-09（153）、2026-03（66）、2026-08/06/04、2025-11/09/04，另有力扣讨论区 2021 年 7 条（仅作平台覆盖与经典题交叉验证）
- 轮次/级别：校招 385、实习 21、社招 7
- 子方向条数：通用基础(开发侧) 97、AI工程/Agent开发 83、Java后端 81、C++后端 62、测开 32、Go后端 25、大数据开发 15、客户端 14、驱动/嵌入式 3、游戏服务器 1
- track：dev 367、both 46（both = 同一条原题在面经里被标注为开发岗与算法岗/AI 岗都会问）

## 实际打开并取到题目原文的来源（35 个 URL）

### 面灵面经（聚合牛客/脉脉真实面经，按公司-岗位-技术点索引）
1. https://mj.mianlingai.com/
2. https://mj.mianlingai.com/company/%E5%AD%97%E8%8A%82%E8%B7%B3%E5%8A%A8/ （字节跳动）
3. https://mj.mianlingai.com/company/%E8%85%BE%E8%AE%AF/ （腾讯）
4. https://mj.mianlingai.com/company/%E7%99%BE%E5%BA%A6/ （百度）
5. https://mj.mianlingai.com/company/%E9%98%BF%E9%87%8C%E5%B7%B4%E5%B7%B4/ （阿里巴巴）
6. https://mj.mianlingai.com/company/%E7%BE%8E%E5%9B%A2/ （美团）
7. https://mj.mianlingai.com/company/%E5%BF%AB%E6%89%8B/ （快手）
8. https://mj.mianlingai.com/company/%E5%B0%8F%E7%BA%A2%E4%B9%A6/ （小红书）
9. https://mj.mianlingai.com/company/%E6%8B%BC%E5%A4%9A%E5%A4%9A/ （拼多多）
10. https://mj.mianlingai.com/company/%E4%BA%AC%E4%B8%9C/ （京东）
11. https://mj.mianlingai.com/company/%E5%8D%8E%E4%B8%BA/ （华为）
12. https://mj.mianlingai.com/company/%E7%BD%91%E6%98%93/ （网易）
13. https://mj.mianlingai.com/company/%E6%8B%9B%E5%95%86%E9%93%B6%E8%A1%8C/ （招商银行/招银网络）
14. https://mj.mianlingai.com/tag/Go/
15. https://mj.mianlingai.com/tag/Redis/
16. https://mj.mianlingai.com/tag/%E7%A7%8B%E6%8B%9B/ （秋招专页，含 BIGO 客户端、Shopee、米哈游游戏测试、同为股份、卓望、信锐、招行群面等）
17. https://mj.mianlingai.com/interview/meituan-agent-development-first-round-2924661/ （美团 Agent 开发一面 26 问，逐题原文）
18. https://mj.mianlingai.com/interview/tencent-backend-first-round-932406596901015552/ （腾讯后台开发一面 31 问，逐题原文）
19. https://mj.mianlingai.com/interview/tencent-entertainment-test-development-2923018/ （腾讯娱乐测开，逐题原文）
20. https://mj.mianlingai.com/interview/tencent-cpp-round1-2823505/ （腾讯 C++ 一面 33 问，逐题原文）
21. https://mj.mianlingai.com/interview/bytedance-backend-first-round-2923244/ （字节 Go 后端一面 15 问，逐题原文）
22. https://mj.mianlingai.com/interview/bytedance-backend-first-round-2925500/ （字节 TikTok 直播后端实习一面 21 问，逐题原文）
23. https://mj.mianlingai.com/interview/baidu-go-backend-first-round-2925724/ （百度 Go 后端一面 13 问，逐题原文）
24. https://mj.mianlingai.com/interview/pinduoduo-client-dev-first-round-2922526/ （拼多多客户端一面 20 问，逐题原文）
25. https://mj.mianlingai.com/interview/meituan-ai-data-dev-first-round-2916268/ （美团 AI 数据开发一面 31 问，逐题原文）
26. https://mj.mianlingai.com/interview/jd-test-development-934253799953166336/ （京东测开面经合集，79 题逐题原文）
27. https://www.mianlingai.com/topics/ai-agent-interview-questions-2026/ （155 道 AI Agent 大厂真题，按主题归类并标注出题公司）
28. https://www.mianlingai.com/jobs/jd/ （真实面经按被问次数排序的高频题榜：TCP/UDP 1214 次、HTTP/HTTPS 700 次等）

### 牛客
29. https://www.nowcoder.com/discuss/927390794518917120 （美团后端开发岗面经合集 01–23，2026-01~03 逐题原文）
30. https://www.nowcoder.com/enterprise/795/interview （海康威视校招面经列表：汇川、OPPO 多媒体、海康嵌入式/前端/测试/BSP 逐题原文）
31. https://www.nowcoder.com/experience/640 （C++ 工程师精选面经合集：光子精密、米哈游、bilibili、招银网络、金山、同为股份、来也科技等）
32. https://www.nowcoder.com/discuss/925892198904664064 （2025-2026 计算机网络面试高频知识点洞察，约 6975 条真实面试记录统计）

### CSDN
33. https://m.blog.csdn.net/u014267900/article/details/159893409 （字节跳动后端一面全解析·2026 最新版，HashMap/B+树/LRU 真题与追问链）

### 其他（阿里云开发者社区）
34. https://developer.aliyun.com/article/1768470 （2026 后端工程师面试技术栈汇总，含追问链、场景题与 AI 工程化新增考点原题）

### 面试网站（CodeCV 后端面经大全）
35. https://www.codecvcv.com/mianjing?position=houduan （18 篇面经/131 题：字节 AI Infra、腾讯元宝后端、美团校招 AI 后端、快手留用实习、字节抖音电商 Go、滴滴后端等，含 2026-08/09 秋招原题）

### 力扣
36. https://leetcode.cn/discuss/post/3157634/23jie-hou-duan-ri-chang-shi-xi-mian-jing-c3nc/ （后端日常实习面经汇总·百度/字节/阿里/商汤，用于跨平台经典题交叉验证，级别标注为实习，日期如实写 2021-07）

> 说明：28 与 35 同属"面试网站"类，36 为 2021 年老帖，仅贡献 7 条，不影响 2026 频次主体。

## 抓取失败/未采信渠道（已如实记录，未编造任何 URL 或题目）

| 渠道 | 结果 |
| --- | --- |
| https://mj.mianlingai.com/tag/MySQL/ | 打开成功，但正文只给摘要，未拿到逐题原文 → 未从中取题 |
| https://www.nowcoder.com/experience/639 （Java 精选面经合集） | 打开成功但正文未渲染（仅返回导航/脚本） → 未取题 |
| https://www.nowcoder.com/discuss/925185107952939008 （腾讯后端开发岗面经-08） | 正文未渲染，只有搜索摘要可见部分题面 → 未取题 |
| https://www.nowcoder.com/discuss/920081831838371840 （百度后端一面复盘） | 返回首页导航/热榜，正文未渲染 → 未取题 |
| https://www.nowcoder.com/enterprise/179/interview （美团校招面经） | 正文未渲染（搜索摘要中有题面但未采信） → 未取题 |
| https://www.nowcoder.com/discuss/796747192839991296 （26 届字节后端二+三面） | 正文未渲染 → 未取题 |
| https://zhuanlan.zhihu.com/p/560335908 （知乎 C/C++ 后端面经合集） | 403 Forbidden → 未取题 |
| https://github.com/0voice/Campus_recruitment_interview_questions | 只取到 README/目录结构，公司面经文件正文未渲染 → 未取题 |
| https://github.com/zhouzhupianbei/AgentInterview | 同上，仅资源汇总页可见 → 未取题 |
| https://notes.kamacoder.com/interview/ （卡码笔记面经页） | 只有分类链接与站点导航，无题目原文 → 未取题 |
| 小红书、一亩三分地 | 无可直接 fetch 的公开面经正文页 → 未采集 |
| 用友 / 海康（除牛客企业页外）/ 蔚来 / 小鹏 / 米哈游（专页） | 仅拿到条目标题，未取得逐题原文 → 只保留了已拿到原文的部分（海康经牛客企业页、米哈游经 C++ 合集与秋招 tag 页） |

## 采集方式

WebSearch 广度检索 8 组检索式（按公司/岗位/平台/技术点）→ WebFetch 深读 40+ 页面 → 逐题拆条并落盘。
新式考点（Agent / RAG / MCP / Skill / Harness / AI Coding / 大模型追问 / 评测与幻觉治理）已单独成条，module 用 `AIENGINEER`、`NLP_LLM`；手撕题统一 `q="手撕：xxx"` + `module=DSALGO`；项目/HR/反问类拆成具体问题，`module=HR`。
面经未给答案的题目，answer 均以 `补:` 前缀补写要点。
