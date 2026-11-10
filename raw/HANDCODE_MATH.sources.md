# HANDCODE_MATH 来源清单（collect_spec v1）

输出主文件：`HANDCODE_MATH.jsonl`（300 条记录，52 个不同 URL/来源，9 个平台）
采集范围：开发岗手撕题、算法岗手撕题（含 ML/DL 手写算子）、概率与数学题、智力题/开放题、大数据与 SQL 题。
track 口径：dev=仅开发侧材料出现；algo=仅算法侧材料出现；both=同一题在开发面经与算法面经（或全岗位合并统计来源）都出现，both 记录在 `verbatim`/`why_common` 里尽量给出频次或岗位标注证据。

## 一、信息密度最高的来源（已抓正文）

| 平台 | 来源 | URL | 记录数 | 用途 |
|---|---|---|---|---|
| 其他(腾讯云社区) | 后端校招算法题 Top 50 高频榜（2026·国内大厂/中厂，含 CodeTop 频次 + 后端专属 B 榜 E1–E20） | https://cloud.tencent.com/developer/article/2756554 | 52 | 开发侧频次基准；B 榜=开发岗独占工程手撕；原话「CodeTop 是全岗位合并统计（含算法工程师…）」 |
| 牛客 | 面试概率题搜罗（29 道概率/随机游走/期望题） | https://www.nowcoder.com/discuss/400248 | 29 | MATH/概率主力 |
| 牛客 | 算法岗手撕练习（秋招查漏补缺清单） | https://www.nowcoder.com/feed/main/detail/347eadbc31e942b6b84ccce81d68754b | 20 | 算法岗 ML 手写 + DS 手写 |
| CSDN | 手撕最常见的算法岗面试题（25 道，含公司标注） | https://blog.csdn.net/weixin_54338498/article/details/132135545 | 20 | 算法岗 LeetCode 手撕频次排序 |
| 力扣 | LeetCode 热题 100（官方 studyplan，Hash/双指针/滑窗/链表/树/图/回溯/二分/栈/堆/贪心/DP/Tricks） | https://leetcode.cn/studyplan/top-100-liked/ | 19 | 全技术岗公共题单（both 的基准集合） |
| 牛客 | 面试大手子必刷题（算法工程师题单，明确「还要和开发岗一样手撕代码」+「算法岗专属加餐」） | https://www.nowcoder.com/discuss/858719095976361984 | 14 | both 判定的关键原话来源 |
| CSDN | 人工智能算法工程师面试题及答案汇总（数学基础：线代/概率统计/优化） | https://blog.csdn.net/weixin_42376192/article/details/159493187 | 12 | MATH（PCA/SVD/正定/矩阵求导/CLT/假设检验/MLE-MAP/KKT/凸优化/熵） |
| CSDN | 微软面试 IQ 题（12 道智力题） | https://blog.csdn.net/loveyon/article/details/514737 | 12 | QUIZ 开发侧 |
| 其他(简书) | 算法工程师面试问题汇总（ML/NLP/推荐：AUC 与 GAUC、双塔、word2vec 负采样、beam search、BM25、HMM/CRF） | https://www.jianshu.com/p/130abd4546f6 | 7 | 算法岗手写与理论 |
| 牛客 | CV&感知算法面试常见手撕代码汇总（一）：2D 卷积/BN/NMS/Soft-NMS/IoU | https://www.nowcoder.com/discuss/756981253181542400 | 6 | CV 算法岗独占手写；「85% 以上互联网公司」手撕必经 |
| CSDN | 量化交易面试题（企业版：九坤/白鹭资管，赌徒破产、酒鬼过桥、糖果罐、硬币条件概率） | https://blog.csdn.net/zhaozhigen/article/details/127465945 | 6 | MATH/量化概率 |
| CSDN | 24 道互联网大厂最爱问智商题汇总（25 匹马、1000 瓶药水、过桥、鸡蛋、水壶、盲人分牌） | https://blog.csdn.net/qq_29966203/article/details/124213450 | 6 | QUIZ |
| 其他(Zero2Leetcode) | 字节跳动面试高频手撕【27 届暑期实习版】（5414 篇面经统计，三类题型 + 岗位侧重） | https://onefly.top/zero2Leetcode/05_interview/coding/bytedance-202604/ | 5 | both 判定的核心：LeetCode 原题=所有技术岗；ML 手撕=仅算法岗 |
| CSDN | 2026 腾讯校招备考全攻略（按岗位拆频次：后台/算法/客户端） | https://blog.csdn.net/TechPioneer_lp/article/details/159805142 | 5 | dev/algo 分岗频次证据 |
| CSDN | Hive 专题：数据开发面试高频题（TopN/留存/连续登录/漏斗/行列转换/拉链表/UV-PV） | https://blog.csdn.net/m0_46786082/article/details/160208620 | 5 | BIGDATA/SQL |
| CSDN | 小红书数据分析工程师面试题精选（10 道：SQL 留存、pandas 连续活跃、AB 测试、NumPy） | https://blog.csdn.net/ZHHHHH15/article/details/160498004 | 5 | SQL/统计/数据岗 |
| 掘金 | 前端手撕自用：JavaScript 手撕面试题合集（数组/字符串/Promise/定时器/设计模式/数学/排序/深拷贝） | https://juejin.cn/post/7600601482690248750 | 5 | 前端开发侧手写 |
| 其他(Zero2Leetcode) | 华为面试手撕高频题与备考规划（38 道高频 + Hot100 外补充） | https://onefly.top/zero2Leetcode/05_interview/coding/huawei/ | 4 | 开发侧频次 |
| 其他(Zero2Leetcode) | 腾讯面试高频手撕（LRU 123 次、912 手写快排 85 次等） | https://onefly.top/zero2Leetcode/05_interview/coding/tencent-202604/ | 4 | 开发侧频次 |
| 其他(新浪转载) | 算法岗位 LeetCode 高频题目和 26 备考建议（含补充题 4 手撕快排、补充题 6 手撕堆排序） | https://k.sina.cn/article_7879848900_1d5acf3c401902wnny.html?from=edu | 1 | 算法岗题单 |
| CSDN | 2024 百度数据岗面试真题解析（连续登录 7 天、TopN、差集、累计去重、执行顺序） | https://blog.csdn.net/weixin_29035147/article/details/164243576 | 4 | SQL |
| CSDN | 写给想转行机器学习深度学习的同学（卡方检验、自由度、特征值、级数求 e^x 真题） | https://blog.csdn.net/ctrigger/article/details/90672612 | 4 | MATH |

其余来源（1–3 条）：GitHub `WeThinkIn/AIGC-Interview-Book`（字节跳动高频面试题.md，ML 手撕+第 K 大+井字棋）；博客园《2026 腾讯/快手校招备考全攻略》（分岗频次）；CSDN《2026 京东校招全攻略》《华为开发岗备战全攻略》《华为 2026.6.24 AI 岗机考》《头条 ai-lab 视觉组实习面经》《商汤算法岗实习面经》《量化面试绿皮书：赛马比赛》《经典逻辑面试题解析》《Hive 经典面试题实战：行列转换与连续登录》；牛客《26 届字节多模态大模型面经》《2026 大疆校招备考攻略》《前端手撕总结》《前端面试必刷题单》《AI 面试高频题实测》《字节后端开发岗面经合集》（50 亿 URL 求共同）；知乎《算法工程师面试最全常考手撕题》《概率论——样本空间与概率》；CSDN《赌徒破产问题》；网易新闻《凯利公式》；刷刷题《数学概率面试题答案大全》；51CTO 博客《算法工程师面试常考手撕题（一）》；头条《面了 30 个大模型工程师》；掘金《拿下字节/阿里/美团 Offer（附手写源码）》；艾编程《JavaScript、ES6 高频重点面试题》；中国人才网《智力类面试题目/13 道面试推理题/经典逻辑笔试题》；360doc《经典智力测试题及答案集锦》。

## 二、平台覆盖（9 个）

牛客(82)、CSDN(98)、其他/腾讯云社区+简书+51CTO+头条+新浪+Zero2Leetcode(76)、力扣(19)、博客园(5)、掘金(6)、面试网站(10)、GitHub(3)、知乎(1)。
未覆盖平台：小红书（站外无直达笔记，改用 CSDN《小红书数据分析工程师面试题精选》替代）、B 站（视频页无法取正文，25 匹马等题改用 CSDN/量化绿皮书文字版）、脉脉、公司官网、课程(慕课)、StackOverflow/英文站（本批以中文手撕/概率题为主，未收录）。

## 三、抓取失败与降级说明（诚实标注）

1. `https://zhuanlan.zhihu.com/p/688654285`（算法工程师面试最全常考手撕题）：WebFetch 返回 **403 Forbidden**，正文不可读。该 URL 下 4 条记录（beam search/温度采样/Top-K/CNN-RNN-LSTM/LoRA/KV Cache 手写）的题目清单取自**搜索结果索引中该页的原文目录片段**，题面为原文照抄，answer 全部为「补:」自写要点。若主控需严格正文级证据，可忽略这 4 条或用 51CTO/简书同族记录替代。
2. `https://raw.githubusercontent.com/youngyangyang04/leetcode-master/master/README.md`：fetch failed（网络层失败），未收录；GitHub 侧改用 `WeThinkIn/AIGC-Interview-Book` 的字节跳动高频面试题.md（blob 页面，题面来自搜索索引摘要）。
3. 牛客多个 discuss 页（如 discuss/925185107952939008 腾讯后端面经、discuss/859723587287060480 AI 面试高频题实测、feed 页 ce451a35…、926274355078664192）直接 WebFetch 只返回站外导航/JS 骨架，正文靠**搜索结果索引中展示的原文段落**取题面（这些片段本身就是逐条问题清单，符合 spec 第 4 条例外），已在 verbatim 中照抄。
4. 51CTO `blog.51cto.com/u_15240054/10029601`：WebFetch 返回混淆 JS，正文不可读；beam_search 代码片段取自搜索索引摘要。
5. 面灵AI（mianlingai.com）topics 手撕/算法页、面试鸭：本批未成功抓取（页面需登录/动态渲染），未收录对应 URL。
6. 一亩三分地 / 牛客会员题解（如 discuss/927390794518917120 类需付费/登录）：未抓取。
7. 所有 URL 均来自 WebSearch 返回结果或实际 WebFetch 访问；无任何推测拼接链接。

## 四、频次比对口径提示

- 开发侧频次：CodeTop 累计投稿次数（腾讯云 Top50 榜）、分岗位频次（腾讯/快手/京东/华为备考攻略：如「反转链表 后台 30 次 / 算法 5 次 / 客户端 3 次」「atoi 后台+算法均出现」）。
- 算法侧频次：Zero2Leetcode 字节统计（LC3 174 次、LRU 72 次、215 64 次等，且原文标注 ML 手撕 212 次/28 类仅适用算法岗）、算法岗题单（牛客算法岗手撕练习、CSDN 25 道、简书汇总、CV 感知手撕汇总）。
- both 判定依据两类：①同一来源同时给出开发岗与算法岗频次/岗位标注；②同一 topic 分别在开发侧材料与算法侧材料出现（多条记录，不同 URL）。
