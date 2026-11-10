# CHANNEL_SOCIAL 来源清单与平台覆盖（collect_spec v1 / AGENT_ID=CHANNEL_SOCIAL）

JSONL：`CHANNEL_SOCIAL.jsonl`，共 218 条记录，29 个不同 URL，覆盖 13 类平台。

## 一、平台覆盖清单（成功渠道）

| 平台 | 记录数 | 状态 | 代表来源(URL) |
|---|---|---|---|
| 小红书 | 1（直接笔记）+ 40+（小红书岗位题经 GitHub/牛客/脉脉转载） | ⚠️部分成功：主站登录墙，成功读取1篇笔记正文(Quark镜像)+AIGC-Interview-Book《小红书高频面试题》30题+牛客《小红书后端实习面经》《小红书大模型算法岗面经-02》+脉脉《小红书多模态实习爆料》 | https://page.sm.cn/blm/midpage-317/index?h=v1.mcn_note_produce.quark.cn&id=28_15a2637d738b8ce4047533cf53aa2581 |
| 知乎 | 5 | ⚠️部分成功：zhihu.com/zhuanlan 主站 WebFetch 403；《2024届搜广推算法岗校招经验分享》题目清单由搜索缓存正文验证（题面即摘要） | https://zhuanlan.zhihu.com/p/706767709 |
| 脉脉 | 8 | ✅成功（maimai.cn 文章页可直接抓取） | https://maimai.cn/article/detail?fid=1886334516 |
| B站 | 7 | ✅成功（经 Quark 视频文字稿镜像读取字幕全文） | https://page.sm.cn/blm/video-page-710/video?h=www.bilibili.com&id=26_f098a555cb4de105266cd77cfc142d69 |
| 公众号 | 12 | ✅成功（mp.weixin.qq.com 主站出"环境异常"验证页；改用其 CSDN/转载页正文，如 EnjoyEDU 百度大模型岗面经） | https://blog.csdn.net/EnjoyEDU/article/details/147058475 |
| CSDN | 80 | ✅成功 | https://blog.csdn.net/ocean2103/article/details/164456870 、 .../164424384 、 DevPress转载 https://2048ai.net/69a25c5e0a2f6a37c5941b94.html |
| GitHub | 41 | ✅成功（learn-cs336 面经汇总、AIGC-Interview-Book 小红书高频题、LCPython 一亩三分地转载） | https://github.com/bcefghj/learn-cs336/blob/main/interview/06-面经汇总.md |
| 博客园 | 12 | ✅成功（AutoDriver 真实面经频次统计系列） | https://www.cnblogs.com/autodriver/p/19818840 |
| 牛客 | 12 | ✅成功（社交属性帖子：评论区共识/面经原文） | https://www.nowcoder.com/feed/main/detail/25e8d4a18bbf4bcba4521c24fc9efd13 |
| 掘金 | 1 | ✅成功 | https://juejin.cn/post/7486738482276352026 |
| StackOverflow/英文站 | 5 | ✅成功（英文原文的中文转载页：Google 7轮面试指南、Connor Leech 英文站面试分类文、TeachYourselfCS-CN） | https://blog.csdn.net/coderising/article/details/105828578 |
| 一亩三分地 | 6 | ⚠️间接成功：主站 fetch failed（反爬），经 GitHub `vincentj93/LCPython/amazon_onsite.md`（内容含"来源一亩三分地论坛"水印）读取 Amazon 真题 | https://github.com/vincentj93/LCPython/blob/master/amazon_onsite.md |
| 面试网站(面灵AI) | 3 | ✅成功 | https://www.mianlingai.com/topics/ai-agent-interview-questions-2026/ |
| 其他(华为云/腾讯云/阿里云开发者社区) | 14 | ✅成功 | https://bbs.huaweicloud.com/blogs/477973 、 https://cloud.tencent.com/developer/article/2756554 、 https://developer.aliyun.com/article/1768470 |

## 二、失败/受限渠道（检索式 + 原因，未编造）

| 渠道 | 检索式/访问 | 失败原因 |
|---|---|---|
| 小红书主站 | 尝试经搜索定位 xiaohongshu.com/explore 笔记链接 | 主站需登录、正文JS渲染，WebFetch 无法读取；改读 Quark 镜像(h=v1.mcn_note_produce.quark.cn)，镜像只含笔记文字部分，图中题目未包含（该笔记题目在图片内，无法提取） |
| 知乎主站 | `https://www.zhihu.com/question/485065074`、`https://zhuanlan.zhihu.com/p/1997251223712190963` | WebFetch 返回 403 Forbidden（知乎反爬登录墙） |
| 微信公众号 | `https://mp.weixin.qq.com/s/AFqrIcsmgVHH9P0KXt1Hlw`、`https://mp.weixin.qq.com/s/sfo-U0Ru0uOPl9eqjwXMzQ` | 返回"环境异常"安全验证页，非正文；改用 CSDN/博客园等公众号转载页替代 |
| 一亩三分地主站 | `https://www.1point3acres.com/bbs/thread-1057886-1-1.html`、搜索式"1亩三分地 面试经验 SDE OS design" | fetch failed（连接层被拒/反爬），帖子正文需登录(鳄梨)；改用 GitHub/Telegram 转载（t.me/s/usinterview 也 fetch failed） |
| B站主站 | `https://www.bilibili.com/read/cv20056569`、`https://page.sm.cn/...id=26_ca240aef...`（米哈游视频） | read页与部分视频镜像返回纯JS无正文；成功读取另3条视频文字稿(1w粉方法论/算法岗vs开发岗/搜广推学习路线/ChatGPT算法岗) |
| raw.githubusercontent | `curl https://raw.githubusercontent.com/bcefghj/...` | 沙箱网络无法解析(exit 6)；改用 github.com/blob 页面多次定向抓取 |
| 米哈游B站视频 | page.sm.cn 视频镜像 | 返回JS壳，未拿到字幕；米哈游题单已改由牛客《米哈游大模型算法岗面经》覆盖(其他代理采集范围，本代理未重复灌入) |

---

## 三、岗位决策证据（任务B，仅摘录原文与数据，不含本代理建议）

### 3.1 校招/市场：算法岗 vs 开发岗 供需与学历门槛

1. AI岗位爆发但集中在顶端 | "2026年1-2月新发AI岗位量占新经济整体岗位量的26.23%，而2025年同期仅为2.29%，同比增长约12倍；大模型算法以186招聘指数居热招榜首；企业HR搜索关键词TOP3：端到端算法(430)、模型算法(424)、infra(295)；AI领域整体人才供需比0.97接近平衡，多个细分方向仍有缺口" | https://blog.csdn.net/youmaob/article/details/160253029 | 公众号(CSDN转载) | 2026-04
2. AI infra 薪资反超纯算法 | "AI infra平均月薪73,702元、大模型算法71,534元、AI科学家/负责人137,153元；值得注意的是，AI infra的薪资已经超过了纯算法岗，说明当前市场上算力调度和训练效率的人才比'会调参'的人更抢手" | https://m.blog.csdn.net/2301_76168381/article/details/165312776 | 公众号(CSDN转载) | 2026-09
3. 高性能计算/AI infra 极端紧缺 | "高性能计算工程师人才供需比从2025年的0.99骤降至0.26——相当于从'1岗1人'变成'4岗抢1人'" | https://m.blog.csdn.net/2301_76168381/article/details/165312776 | 公众号(CSDN转载) | 2026-09
4. 顶端薪资≠校招整体 | "脉脉高聘《2025年度人才迁徙报告》高薪Top20中AI岗占绝大多数、平均月薪超6w；但大模型算法工程师平均月薪6.8万是社招顶端，'普通应届生拿到的，跟这有明显落差'；字节为清北算法博士实习生日薪5000元" | https://m.blog.csdn.net/m0_74942241/article/details/164340078 | 公众号(CSDN转载) | 2026-09
5. 算法岗学历门槛原文 | "现在市场这么内卷的情况下，没有211本硕以上的学历，基本上是无缘算法岗位的，因为这个算法岗位从里到外都不缺高学历人才""算法岗至少有一篇很好的顶会，并且论文方向要和面试岗位方向匹配""校招的话，算法岗真的吃天赋——它不是努力就够的赛道"（开发岗"本科基础够扎实，有项目有实习完全有机会进互联网/银行/车企/国企"） | https://page.sm.cn/blm/video-page-710/video?h=www.bilibili.com&id=26_2fbe8719558a633c3dd3858caa375e19 | B站(文字稿) | 2026-08
6. 算法岗JD实证(小红书 大模型算法专家) | "3年以上工作经验；在ICML、ICLR、NeurIPS、CVPR、ACL、KDD、SIGIR、RecSys等顶会论文发表者优先" | https://m.jobui.com/company/11743981/salary/j/damoxingsuanfazhuanjia/edu2/ | 其他(jobui) | 2026-01
7. 27届秋招实况(双九视角) | "今年比较明显的一个点就是传统互联网都在缩招，并且卡学历的程度要严重很多。测开岗的话基本也是要92或双非但有几段大厂经历才可能约到面试。这应该是有史以来最难的一届，但是也是往后几年最轻松的一届了""回头看算法八股，从暑期结束就再也没看过……秋招再重新准备不知何时能投递"(暑期实习转正式秋招断档的实录) | http://www.nowcoder.com/feed/main/detail/151fd5167a97454191e06af51a703e88 | 牛客(社区帖评论区) | 2026-09
8. 腾讯竞争量化数据 | "腾讯校招收简历数十万份；后台开发和算法岗的笔试通过率约30%~40%；100个人投，笔试阶段就过掉60-70个"；岗位表：后台开发(难度5星)、算法工程师(5星)、测试开发(3星) | https://www.cnblogs.com/autodriver/p/19818840 | 博客园 | 2026-03

### 3.2 细分方向冷热（搜广推/后训练/AI infra/中间件/驱动/多模态）

9. 三大用人高地 | "HR搜索关键词TOP3：端到端算法(自动驾驶/机器人)、模型算法(大模型工程化落地)、infra(AI基础设施)是当前三大用人高地" | https://m.blog.csdn.net/weixin_59191169/article/details/163273721 | 公众号(CSDN转载) | 2026-07
10. AI infra 岗位判断(在职者) | "AI Infra 是未来5–10年非常确定的岗位方向之一，而且相比纯算法岗，门槛更工程化、需求更大、年龄更友好" | http://www.nowcoder.com/profile/1030048016 (田楚·AI Infra专栏) | 牛客(个人专栏) | 2026-05
11. 算法岗内卷分层原文 | "算法岗面试会更内卷，尤其cv、nlp等偏研究性质且落地场景不多的岗位。目前推荐/广告算法还不算卷，主要原因是没有平台导致很少学校专门研究这两个方向"(开发岗是硬需求、数量不少、内卷比算法轻) | https://m.blog.csdn.net/Datawhale/article/details/142447479 (知乎"AI蜗牛车"回答转载) | 公众号/CSDN转载(源知乎) | 2025-04
12. 大模型算法岗分型冷热 | "偏开发的大模型算法岗论文要求弱一点、数量更多一点；偏基础的(训练/infra)需要对口paper且证明能做INFRA和推理加速开发，岗位相对少；Agent开发需求非常旺盛" | https://page.sm.cn/blm/video-page-710/video?h=www.bilibili.com&id=26_f098a555cb4de105266cd77cfc142d69 | B站(文字稿) | 2026-03
13. 搜广推考察面仍在扩大 | 小红书2026大模型算法岗面经出现 listwise/user level、DIN vs Transformer、OneRec/LLM4Rec、tokenmixer vs DCN 等题，推荐方向与LLM方向考点融合 | https://www.nowcoder.com/discuss/934238226980622336 | 牛客 | 2026-09
14. 岗位五大类划分(开发vs算法边界移动) | "大模型岗位划分为算法、开发、infra、评估、数据五类；以往算法岗基本只需提供模型或算法逻辑接口，现在调度算法的业务逻辑逐渐由算法岗主导，算法岗对工程能力的要求大概率持续提升" | https://m.blog.csdn.net/weixin_72959097/article/details/160563151 | 公众号(CSDN转载) | 2026-04

### 3.3 面试准备时间成本/考察形式对比

15. 学习周期对比原文 | "开发岗：编程语言、数据结构、算法、计网、操作系统+常用框架，坚持1-2年两段实习加一个垂直项目入行基本没问题；算法岗：高数线代概率论+机器学习深度学习+海量论文，每个方向路线不一样，摸到就业门槛至少1年半到3年，时间成本完全比开发要长" | https://page.sm.cn/blm/video-page-710/video?h=www.bilibili.com&id=26_2fbe8719558a633c3dd3858caa375e19 | B站(文字稿) | 2026-08
16. 算法转开发准备期 | "如果对自己的科研水平没有自信，提早考虑转开发。转的话至少准备半年，包括刷题、八股、项目，都得自己搞，同时还得应付老师的论文" | https://project-gutenberg.github.io/Pincong/post/11389dfb948250b8c666b0ede566a49b/ (知乎回答镜像，原文含"听说tp挂了双9简历 明年可怎么办哇""本硕双9，研二已后悔读研") | 知乎(镜像) | 2022-09
17. 八股量级差异公式 | "普通开发岗八股：计网、操作系统、数据库、Redis、消息队列、设计模式。AI开发岗八股 = 普通开发八股×0.7 + AI专项八股×0.3 + 场景题×0.5" | https://www.nowcoder.com/discuss/909128029111058432 (程序员小白条，公众号同文) | 牛客/公众号 | 2026-07
18. 考察逻辑差异 | "普通开发岗八股是记忆+复述(标准答案题)，面试官心态是验证工程基础达标；AI岗八股考'原理链条'不是'知识点'，层层递进问到说不清为止；AI岗简历上每个项目都要经得起连续追问；普通开发手撕多是LeetCode风格，AI岗还会手写attention/反向传播/beam search" | https://www.nowcoder.com/discuss/909128029111058432 | 牛客/公众号 | 2026-07
19. 轮次与风格 | 腾讯后台"一面3道算法压30分钟，二面开始全是场景题""题未必最偏但特别爱追问：会LRU就问LFU，懂TCP就往里追"；面试2-3轮重追问 | https://www.cnblogs.com/autodriver/p/19843226 、 https://www.cnblogs.com/autodriver/p/19818840 | 博客园 | 2026-03/04
20. 频次统计(手撕侧) | 后端校招Top50榜按面经投稿频次：无重复字符最长子串1211次、LRU 962次、反转链表758次、第K大606次、K个一组翻转537次；"腾讯LRU后台32次全岗第一、反转链表后台30/算法5/客户端3全岗通杀；字节K个一组翻转链表60次" | https://cloud.tencent.com/developer/article/2756554 、 https://www.cnblogs.com/autodriver/p/19818840 | 腾讯云开发者社区/博客园 | 2026-03~10
21. 频次统计(算法岗八股侧) | "基于八股精2025-2026约3908条AI算法与模型研发真实面试记录：Transformer与注意力机制在字节/百度/快手/腾讯/京东/Shopee六家全部上榜；PPO五次上榜；LoRA系四家命中；字节偏爱推理链路与幻觉治理" | https://blog.csdn.net/ocean2103/article/details/164456870 | CSDN(八股精统计) | 2026-09
22. AI部署/MLOps统计 | "355条真实面试记录：模型部署与量化压缩是绝对重心，vLLM/KV Cache/连续批处理构成大模型岗核心考区"(部署方向=算法工程化与开发的交界) | https://blog.csdn.net/ocean2103/article/details/164424384 | CSDN | 2026-09

### 3.4 转型与可迁移性、抗AI替代

23. 技术栈宽窄与迁移方向 | "开发技术栈相对宽泛，只要后端学得牛可以面很多核心部门；算法方向偏细分，拿好offer前提是方向match，总体面试较局限(相对开发)""岗位需求开发无疑更多，算法无疑更少，这两年早已没之前那么大泡沫" | https://m.blog.csdn.net/Datawhale/article/details/142447479 (知乎转载) | 公众号/知乎 | 2025-04
24. "立足开发、谋求算法"论述 | "我的建议是立足开发谋求算法；本科生基本拿不到算法岗，早期跟着平台从开发转算法是小概率事件；从开发转算法难度大，不仅学历门槛，还需系统学习训练、掌握研究方法、追前沿成果、完成复现" | https://baijiahao.baidu.com/s?id=1797181293698991094 | 公众号(百家号镜像) | 2024-04
25. 真实转型案例1(后端→大模型算法) | 小红书笔记作者阿东玩AI："年底刚转行大模型算法"并完成小红书大模型算法面经复盘(标签：后端转行大模型/转行大模型)，面试思路=基础能力→垂直场景→系统级设计 | https://page.sm.cn/blm/midpage-317/index?h=v1.mcn_note_produce.quark.cn&id=28_15a2637d738b8ce4047533cf53aa2581 | 小红书(镜像) | 2025-01
26. 真实转型案例2(大厂门槛实测) | "在大厂这个(Agent算法)岗位偏向算法岗，对学术要求更高，我毫无相关学术经验，投递的几个岗位都石沉大海；不过在初创门槛没有那么高，更偏向开发岗，所以拿到了不少面试，最后拿到初创公司大模型算法实习岗" | https://m.blog.csdn.net/Wufjsjjx/article/details/159316170 | CSDN(个人) | 2026-03
27. 开发岗抗替代的表述 | B站脉脉报告解读UP主(两年前Java后端转AI)："企业要的不是会跑demo的人，而是能真正解决实际问题的工程师"(被面试官问模型上线监控卡壳的实录) | https://page.sm.cn/blm/video-page-710/video?h=www.bilibili.com&id=26_4a662f5ccda817ea706056487026ac6f | B站(文字稿) | 2026-06
28. AI冲击下企业动作 | "企业正在做的不是简单减少技术岗位，而是减少部分传统岗位同时增加AI时代需要的新岗位；大模型基础不要求每个人都卷算法岗，但至少应理解LLM原理/Prompt/Token/Context/Embedding/向量数据库/RAG/Agent/Function Calling，因为未来你测试的系统很可能由这些东西组成；脉脉校招关键词里AI技术与框架经验、项目经验、开源/GitHub出现频率非常高" | http://www.mhpq.cn/news/418656 | 公众号转载(其他) | 2026-09

### 3.5 实习 vs 秋招路径差异

29. 暑期实习=提前锁定 | "2026届腾讯时间线：8-9月暑期实习生优先转正/内部预热→9月下旬正式网申→10-11月笔试"(实习转正是主要通道)；小红书后端实习timeline：5.7投递→5.13一面→5.16二面+OC→5.19 offer，9天走完 | https://www.cnblogs.com/autodriver/p/19818840 、 https://www.nowcoder.com/feed/main/detail/25e8d4a18bbf4bcba4521c24fc9efd13 | 博客园/牛客 | 2026-03/2025-05
30. 秋招断档风险 | "回头看算法八股，从暑期结束就再也没看过，加上暑期做的是py全栈跟前边简历完全不搭边，要是秋招再重新准备不知道要什么时候才能正式投递"(实习内容与简历方向不一致→秋招准备清零) | http://www.nowcoder.com/feed/main/detail/151fd5167a97454191e06af51a703e88 | 牛客 | 2026-09
31. 27届暑期实习手撕榜 | 腾讯27届暑期实习高频手撕统计：LRU 123次、第K大60次、手写快排85次、无重复子串76次（"LRU断层领先，要求手写双向链表+哈希表，不能用OrderedDict，写完追问淘汰逻辑和复杂度"） | https://onefly.top/zero2Leetcode/05_interview/coding/tencent-202604/ | 其他(个人站/zero2Leetcode) | 2026-09
32. 算法实习→转正时长建议 | "最好能有一段完整的实习，时长最好3~6个月，公司面试时非常看重你的稳定性，时长不能太短" | https://page.sm.cn/blm/video-page-710/video?h=www.bilibili.com&id=26_f098a555cb4de105266cd77cfc142d69 | B站(文字稿) | 2026-03

### 3.6 "开发算法都要背"的通用基础共识（原文摘录）

- "模型与前向基础（注意力、归一化、位置编码）：几乎所有面试的『默认开场』；训练系统（并行、显存、checkpoint）：中厂以上算法岗高频，**工程岗必考**" | https://github.com/bcefghj/learn-cs336/blob/main/interview/06-面经汇总.md | GitHub | 2026-04
- "反转链表(No.206)：后台30次/算法5次/客户端3次——**全岗通杀**；数组中第K大(No.215)：频次10，**全岗均出现**" | https://www.cnblogs.com/autodriver/p/19818840 | 博客园 | 2026-03
- "普通开发岗八股：计网、操作系统、数据库、Redis、消息队列、设计模式（AI开发岗仍要×0.7份）……AI岗手撕除了算法题，还可能让你手写attention、手写反向传播、实现简化版beam search" | https://www.nowcoder.com/discuss/909128029111058432 | 牛客/公众号 | 2026-07
- "2025届秋招我面的是**嵌入式软件开发工程师**，但不区分岗位的公司面试也没少问我大模型的知识点，不耽误我梳理经典面试拷打题"(Transformer结构/位置编码/PTQ QAT/AWQ/FlashAttention/PagedAttention清单) | https://www.nowcoder.com/feed/main/detail/e266efa3451e4f6f8e071950ce886f9c | 牛客 | 2026-08
- "别丢掉传统机器学习与推荐：字节的AUC、多家的推荐系统说明**大模型岗位依然会查排序基础与评估指标，属于低成本得分项**" | https://blog.csdn.net/ocean2103/article/details/164456870 | CSDN(八股精) | 2026-09
- 英文侧："技术面试分两大类：特定领域面试与**计算机科学基础面试**——后者不问你是谁、做过什么项目，只评估原始解题能力(DFS/BFS/贪心/滑窗/分治/DP)" | https://baijiahao.baidu.com/s?id=1586803744525573800 (英文原文转载) | StackOverflow/英文站 | 2017-12
- Google HR面试指南(不区分岗位)："Coding/算法(排序搜索分治DP贪心递归、Dijkstra、A*)/数据结构/数学(离散组合)/图/递归/设计和操作系统" | https://blog.csdn.net/coderising/article/details/105828578 | StackOverflow/英文站 | 2020-04

## 四、备注
- 脉脉、牛客、CSDN、博客园、GitHub、掘金、阿里云/腾讯云/华为云社区均为 WebFetch 直读正文；小红书/知乎/B站因登录墙或JS渲染，采用镜像文字稿与转载页，URL 均为实际访问地址。
- `answer` 字段凡带 `补:` 前缀者为面经只列题未给答案时本代理补写的要点。
- 频次标注 freq_signal=high 均依据来源明确标注(必考/高频/全岗通杀/统计次数)。
