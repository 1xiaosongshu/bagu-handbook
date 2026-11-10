# CHANNEL_XHS 渠道补盲来源清单（小红书）

AGENT_ID = CHANNEL_XHS；输出文件：`raw/CHANNEL_XHS.jsonl`（140 条，全部 platform=小红书）。
本轮全部使用浏览器工具（navigate_page / evaluate_script / take_screenshot），没有用 WebFetch 抓小红书。

## 1. 浏览器里真实打开过的页面（11 个 URL）

### 小红书站内（www.xiaohongshu.com，未登录状态）
| # | URL | 结果 |
|---|-----|------|
| 1 | https://www.xiaohongshu.com/search_result?keyword=%E5%85%AB%E8%82%A1+%E9%9D%A2%E7%BB%8F | **登录墙**：页面只渲染“登录后查看搜索结果 / 可用小红书或微信扫码”，正文区无任何笔记标题、无任何数据（DOM 里也没有 note 列表）。 |
| 2 | https://www.xiaohongshu.com/search_result?keyword=算法岗 八股 面经（未编码版） | 首次导航超时/被其他会话抢占，改用编码版后同上：登录墙。 |
| 3 | https://www.xiaohongshu.com/explore | **可读**（游客态首页 feed）：能拿到约 30 条笔记卡片标题 + 带 `xsec_token` 的笔记链接，但内容是生活/娱乐向，无技术面经。 |
| 4 | https://www.xiaohongshu.com/explore?channel_id=homefeed.career_v3（“职场”频道） | **可读**（游客态）：能翻出职场类笔记卡片，实测 5 条为 CPA/投行/情绪类，无程序员八股条目，未采题。 |
| 5 | https://www.xiaohongshu.com/explore/6aaf49d60000000026038261?xsec_token=ABc3zD3f...&xsec_source=pc_feed | **关键结论：笔记详情页游客可读**。弹窗只挡“登录推荐”，`#noteContainer` 里标题、正文、发布时间、作者、评论全文都能取到；`meta description` 也含笔记正文。 |
| 6 | https://www.xiaohongshu.com/user/profile/5f310fd50000000001009df5 | **登录墙**：302 到 `https://www.xiaohongshu.com/login?redirectPath=...`，无法列某作者的全部笔记。 |

结论：**小红书站内“搜索/用户主页”需登录，但“笔记详情页只要带 xsec_token 就能匿名读全文”**。卡点在于无法在不登录的前提下拿到“面经/八股”相关笔记的 id+token（feed 里刷不到、搜索被挡、外部搜索引擎不收录 xiaohongshu.com：百度 `site:xiaohongshu.com` 0 结果、搜狗站内 0 结果、必应忽略 site: 过滤、小红书自身 `robots=noindex`）。

### 夸克镜像（page.sm.cn，小红书笔记正文镜像，可读）
| # | URL | 内容 |
|---|-----|------|
| 7 | .../midpage-317/index?h=v1.mcn_note_produce.quark.cn&id=28_15a2637d738b8ce4047533cf53aa2581 | 阿东玩AI《大厂逃亡计划之大模型算法面经》(2025-01-29) + 小屿的留学故事《大模型算法面经，这22个问题把我问懵了》(2026-09-06，22 题全文本)；DOM 里还能看到原站 note id `xiaohongshu_67991055000000001800b738` 与作者主页 id。 |
| 8 | ...&id=28_5ca69ad5dada9285ed5876d1f3ad6555 | 行业观测站《大模型算法面试，这5个方向才是考察重点》(2025-11-04，5 核心+5 进阶)。 |
| 9 | ...&id=28_27f5939013e3db2d55c113867042785d | 行业观测站《大模型岗面试高频题，这5个方向要记牢》(2025-12-12，34 题清单)。 |
| 10 | .../midpage-317/index?h=iknow.v5_1.quark.cn&id=28_e456be8b02bd75c6fb14ac8fa50bff85 | 软件测评解码舱《基座大模型后训练面经》(2026-04-15，含评论区答案) + 佛系学渣的成长路《米哈游大模型基座算法面经，聊聊DAPO、GSPO和Agentic》。 |
| 11 | https://m.sm.cn/s?q=大模型算法面经+小红书+八股（夸克移动搜索） | **可复用的发现路径**：结果卡片 div 的 `data-reco` 里带 `norm_url`，即 page.sm.cn 镜像链接（上面第 10 条就是这么挖到的）。 |

镜像页取到的都是**文字型笔记**；另有若干笔记正文只写在图片里（如阿东玩AI那条 5 张图），**图片内容本轮读不到**：`take_screenshot` 报 `NATIVE_BROWSER_VIEWPORT_UNAVAILABLE`（应用内浏览器无可见 surface），因此图片型条目一律未采、未编造。

### GitHub 转载（小红书原发内容）
| # | URL | 内容 |
|---|-----|------|
| 12 | https://github.com/adongwanai/AgentGuide/blob/main/docs/04-interview/19-xiaohongshu-ai-algorithm-interview-bank.md | 文件名即 `19-xiaohongshu-...`，标题《1000篇小红书AI算法岗面经：难度递增整合版》，7648 行 / 806KB，含公司标签「字节/腾讯/百度…」与 L0–L4 难度分层；覆盖 编程与数据结构/ML/DL/LLM/RL与对齐/多模态CV/搜广推/AI系统训推工程/数据与评测/**系统设计与后端基础（OS、计网、MySQL、Redis、MQ、并发、分布式、系统设计、编程语言）**/数学统计/**项目论文与经历**/**业务场景与产品**/**行为面试与HR**。 |

`adongwanai/AgentGuide` 的作者即镜像里那位小红书博主「阿东玩AI」（其小红书笔记《大厂逃亡计划之大模型算法面经》见 URL 7），属任务指定的“小红书内容经 GitHub 转载”通道；这批记录的 source 字段均写明转载关系，verbatim 保留题库原文行（含「公司」标签）。

## 2. 失败/放弃的路径（诚实记录）
1. **小红书站内搜索**：一律登录墙（见 URL 1、2），无法枚举面经笔记。
2. **小红书用户主页**：登录墙（URL 6），无法顺着作者翻笔记。
3. **外部搜索引擎找 note id**：百度 `site:xiaohongshu.com 大模型 面经` → “未找到相关结果”；搜狗站内同查询 → “站内没有找到匹配内容”；必应 `site:xiaohongshu.com` 被忽略站点过滤，返回的全是通用八股站；WebSearch 查 `xiaohongshu.com/explore/... 面经` 只得到花瓣/zfrontier 等生活类笔记的分享链接（且带 token 的链接都是壁纸、键盘、旅拍，与求职无关）。
4. **图片型笔记**：截图工具不可用（见上），图片里的考点清单全部未采。
5. **夸克镜像簇内爬取**：镜像页 HTML 里只有同簇的 2 个 `id=28_...`，反复 reload 不刷新推荐集合，形成闭环，只能靠 m.sm.cn 搜索换簇。
6. **`m.sm.cn` 早期两次导航被同一浏览器里并行会话抢占**（返回的是别的 agent 打开的知乎页面），后改为“导航后先校验 `location.href` 再取正文”的方式规避；本轮共出现 4 次抢占，均未误采内容。
7. GitHub 上若干“小红书面经”仓库（`DerekLin924/interview-experience-collection`、`yxl-hub/xhs-mianjing`、`bcefghj/interview-experience-spider`、`cwbis/xiaohongshu_mianshi` 等）核查后发现是**“小红书公司面经”目录或爬虫工具**，不含小红书站内原发题单，未采用；`Dawanfe/fe-interview`（自称在小红书发前端面经）仓库为空树，不可用。

## 3. 数量与替代路径结论
- 通过**夸克镜像 + GitHub 转载**这两条替代路径，共拿到 **140 条**（其中站内/镜像文字型笔记 82 条，GitHub 转载题库 58 条）。
- track 分布：algo 66 / both 56 / dev 18；module 覆盖 26 个（NLP_LLM、POSTTRAIN、AIENGINEER、HR、DIST、DSALGO、DL、DB_REDIS、DB_MYSQL、MQ、LANG_JAVA/CPP/PY/GO、NET、OS、LINUX、SCENE、PERF、MATH、RECSYS、ML、PRETRAIN、RL、QUIZ 等），补上了本渠道此前缺的**开发侧八股**与**HR/岗位选择**记录。
- 岗位选择/备考共识类记录见 CHANNEL_XHS-106、107、108、109、110、114、139、140（含“非科班为什么选推荐不选大模型”“要不要继续做 Infra”“多 offer 意向排序”“搜广推转大模型”等）。
