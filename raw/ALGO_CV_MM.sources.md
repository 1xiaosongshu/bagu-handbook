# ALGO_CV_MM 采集来源清单（第1轮）

- AGENT_ID: `ALGO_CV_MM`
- 输出：`C:\Users\13831\Desktop\八股\raw\ALGO_CV_MM.jsonl`
- 记录数：**343**（ID 连续 ALGO_CV_MM-001 ~ -343，无重复ID，逐行 JSON 可解析）
- track 分布：algo 212 / both 129 / dev 2
- sub 分布：CV 136、通用基础(算法侧) 45、多模态/语音 39、算法工程化/部署 36、强化学习 23、后训练/LLM 15、深度学习通用 12、机器学习/数据挖掘 11、C++后端 8、通用基础(开发侧) 6、NLP 3、AI工程/Agent开发 3、大数据算法 2、搜广推 2、科研/论文 1、驱动/嵌入式 1
- module 分布：CV 82、DL 47、NLP_LLM 23、PERF 23、DSALGO 22+、RL 22、ML 18、SPEECH 12、HR 11、POSTTRAIN 6+、MATH 4+，以及 NET/OS/LANG_CPP/LANG_PY/DB_MYSQL/LINUX/SCENE/PRETRAIN/RECSYS/AIENGINEER/QUIZ 若干（这些正是与开发岗重合的部分）
- 不同来源 URL：**35**；平台：**7**（CSDN / 牛客 / GitHub / 面试网站(面灵·职朋) / 掘金 / 知乎 / 其他(modb·知识星球)）

## 一、来源清单（按记录数降序）

| # | 平台 | 来源 | 记录数 | URL | 抓取方式 |
|---|---|---|---|---|---|
| 1 | 牛客 | 算法岗高质量面经（商汤/蚂蚁/百度/美团/字节/Zoom/携程/斑马/依行/货拉拉） | 36 | https://blog.nowcoder.net/n/066db5225c55452ab516b5ad2b8cfd72 | WebFetch 正文 |
| 2 | CSDN | 机器学习面试题目分享（作业帮视觉一面/小米/阿里大文娱/贝壳） | 29 | https://blog.csdn.net/qq_46187594/article/details/141895146 | WebFetch 正文 |
| 3 | CSDN | 【大模型面经】Diffusion及AIGC面试高频问题总结 | 26 | https://blog.csdn.net/2401_84033492/article/details/147162622 | WebFetch 正文（逐条题干） |
| 4 | CSDN | 视觉算法工程师面试真题80问（2023-2026真实面经，字节/快手/百度/微软/比亚迪/英伟达） | 21 | https://blog.csdn.net/weixin_43977163/article/details/163927924 | WebFetch（分批抓取题干） |
| 5 | 面试网站 | 面灵AI 计算机视觉工程师面试高频考点与项目深挖(2026) | 18 | https://www.mianlingai.com/blog/computer-vision-interview-ai-guide-2026 | WebFetch 正文 |
| 6 | 掘金 | 计算机视觉岗2019届暑期实习应聘总结（含C/C++/Python/计网/OS/工具清单） | 17 | https://juejin.cn/post/7173018039749705735 | WebFetch 正文 |
| 7 | GitHub | zonechen1994/CV_Interview 大厂面试原题·字节 | 14 | https://github.com/zonechen1994/CV_Interview/blob/main/大厂面试原题/字节/readme.md | raw.githubusercontent 直读 |
| 8 | CSDN | 百度、腾讯、阿里大模型面试全记录（一面到三面） | 17 | https://blog.csdn.net/python12345_/article/details/157210123 | WebFetch 正文 |
| 9 | 牛客 | 27宇树机器人软开面经（量化/推理引擎/实时性 18 问清单） | 16 | http://www.nowcoder.com/discuss/938361742734655488 | WebFetch 正文 |
| 10 | 知乎 | 202X校招计算机视觉算法岗面试考点长文 | 13 | https://zhuanlan.zhihu.com/p/539968353 | 正文 403，题面取自搜索摘要（均为题面原文） |
| 11 | CSDN | 智谱华章一面·大模型算法岗30+高频问题 | 13 | https://blog.csdn.net/m0_63171455/article/details/151645306 | WebFetch 正文 |
| 12 | 其他 | modb 人工智能领域面试常见问题超全（CV/OCR/压缩） | 13 | http://www.modb.pro/db/648181 | WebFetch 正文（逐条题干） |
| 13 | 牛客 | 具身智能面试常见题（DDPG/PPO/TD3/SAC、VLA、sim2real） | 11 | https://www.nowcoder.com/discuss/866386277443170304 | WebFetch 正文 |
| 14 | CSDN | 快手多模态算法工程师面试题精选10道 | 10 | https://blog.csdn.net/ZHHHHH15/article/details/160497336 | WebFetch 正文 |
| 15 | CSDN | Momenta算法工程师面试题精选10道（BEV/NMS/ICP/SLAM/规划控制） | 9 | https://blog.csdn.net/ZHHHHH15/article/details/160496807 | WebFetch 正文 |
| 16 | GitHub | amusi/AI-Job-Notes Q&A.md（算法岗vs开发岗、论文/竞赛/实习） | 7 | https://github.com/amusi/AI-Job-Notes/blob/master/Q%26A.md | raw.githubusercontent 直读 |
| 17 | 牛客 | 小红书校招面经企业页（多模态算法实习/后端/广告算法手撕+数学） | 12 | https://www.nowcoder.com/enterprise/715/interview | 搜索摘要（均为题面原文），企业页需登录 |
| 18 | 牛客 | 算法转开发，拿了3个offer（CV硕士转C++后端，美团两轮+HR面） | 7 | https://www.nowcoder.com/discuss/397436796127260672 | WebFetch 正文 |
| 19 | 牛客 | vivo人工智能语音算法岗一面（MFCC/DOA/DTW/HMM-Viterbi+C/C++） | 7 | https://www.nowcoder.com/discuss/353154446978916352 | WebFetch 正文 |
| 20 | 其他 | 知识星球AI算法和开发求职群·作业帮语音算法实习一面 | 4 | https://wx.zsxq.com/group/555225242544 | 内页需登录，摘录搜索到的题面原文 |
| 21 | CSDN | 大模型面经大汇总：覆盖国内20家公司（商汤多模态/OCR/工业/智驾追问） | 6 | https://blog.csdn.net/m0_74942241/article/details/149916228 | 搜索摘要（题面原文） |
| 22 | GitHub | CV_Interview 图像分割/图像分类/Transformer/落地(量化蒸馏) 章节索引 | 8 | https://github.com/zonechen1994/CV_Interview （各章节 readme） | raw.githubusercontent 直读 |
| 23 | 面试网站 | 职朋·阿里巴巴校园招聘面试问题（PPO/GAE/DQN/离线RL/数据质量） | 5 | https://www.job592.com/xyzhaopin/c1938421.html | 搜索摘要（题面原文） |
| 24 | 牛客 | 【感知算法面经十一】零一汽车感知算法面经（项目五连问） | 5 | https://www.nowcoder.com/discuss/684126489041727488 | WebFetch 正文 |
| 25 | 牛客 | 百度秋招自动驾驶感知算法一面实录（BEV选型/局限/部署追问） | 5 | http://www.nowcoder.com/discuss/916777986295095296 | 搜索摘要（含原话追问） |
| 26 | CSDN | 24届视觉算法岗(AIGC方向)秋招经验分享（刷题范围/实习/开源认可度） | 4 | https://blog.csdn.net/weixin_40920183/article/details/134544134 | WebFetch 正文 |
| 27 | CSDN | 淘天大模型三面面经·春招多模态高频考点 | 2 | https://blog.csdn.net/2301_76168381/article/details/157135775 | 搜索摘要（题面原文） |
| 28 | CSDN | 机器人算法岗深度强化学习核心算法与工程落地指南 | 3 | https://blog.csdn.net/weixin_28223453/article/details/164608633 | 搜索摘要（含面试原话） |
| 29 | CSDN | 边缘AI实战：从模型压缩到断网容错（PTQ校准集/转换链路坑） | 2 | https://blog.csdn.net/weixin_29045585/article/details/164578859 | 搜索摘要（含经验值原文） |
| 30 | CSDN | 强化学习面试精要：机器人控制实战解析（on/off-policy） | 1 | https://blog.csdn.net/weixin_29038345/article/details/158818261 | 搜索摘要 |
| 31 | CSDN | 端侧AI部署实战路线：从模型压缩到NPU适配 | 1 | https://blog.csdn.net/weixin_29034963/article/details/167121253 | 搜索摘要（含掉点经验值） |
| 32 | CSDN | AI-Edge边缘计算实战：从模型压缩到TensorRT部署 | 1 | https://blog.csdn.net/weixin_34204722/article/details/92339206 | 搜索摘要（蒸馏涨2-3点原话） |

其余零散：GitHub CV_Interview README（1 条工程化落地章节记录）。

## 二、检索式（WebSearch，共 9 组）
1. `计算机视觉算法岗 面经 八股 牛客 目标检测 ViT ResNet`
2. `github 计算机视觉面试 cv_interview 仓库 目标检测 分割 面题`
3. `多模态大模型 面经 算法岗 CLIP Q-Former LLaVA 幻觉 面试问题`
4. `语音算法岗面经 ASR CTC Whisper MFCC WER 面试 牛客`
5. `扩散模型 面试题 DDPM CFG Latent Diffusion ControlNet 面经 算法岗`
6. `自动驾驶 感知算法岗 面经 BEV Occupancy 端到端 面试问题 牛客`
7. `强化学习算法岗 面经 PPO SAC 离线强化学习 MDP 面试问题`
8. `模型部署 面经 TensorRT ONNX 量化 PTQ QAT 剪枝 蒸馏 面试问题 算法工程化`
9. `OCR 文档理解 工业质检 医疗影像 算法岗 面经 CRNN DBNet` / `牛客 视觉算法 转开发 还是算法岗 选择` / `小红书 视觉算法岗 面经`（含 allowed_domains=github.com、mianlingai.com 两次定向检索）

## 三、失败/受限渠道（已如实记录，未编造链接）
- **知乎正文**：`zhuanlan.zhihu.com/p/539968353` WebFetch 返回 403；该来源 13 条题面取自搜索返回的原文摘要（摘要本身即题面清单），URL 为真实访问入口。
- **小红书 App 站内笔记**：无可公开直达的笔记 URL（搜索仅返回牛客企业页/CSDN 转载）；已改用 `nowcoder.com/enterprise/715/interview` 的小红书面经内容替代，小红书站内笔记标注为抓取失败。
- **B站专栏**：`bilibili.com/read/mobile?id=24014170`（猿辅导CV一面）返回验证码页，无法读取正文，未采集。
- **微信公众号/腾讯新闻转载**（大疆卓驭感知算法面经）：跳转 `mp.weixin.qq.com` 后返回「环境异常」安全校验页，正文抓取失败（其 C++ 智能指针考点改由宇树/牛客面经佐证，标注在 ALGO_CV_MM-326）。
- **GitHub REST API**：`api.github.com` 返回 403（IP 限流）；改用网页 HTML + `raw.githubusercontent.com` 直读仓库文件，成功。
- **gitee panda_lzj/interview、面灵AI公司聚合页（mj.mianlingai.com）**：仅得到索引/标题级信息，未深读正文，未据此记题。
- **知识星球**：内页需登录，仅采用搜索返回的题面原文，URL 记录为星球群页。

## 四、给主控的比对提示
- `track="both"` 共 129 条，是「开发岗与算法岗重合高频考点」的候选池；其中 PERF（量化/推理引擎/算子融合/零拷贝，36 条 sub=算法工程化/部署）、DSALGO（22 条手撕）、LANG_CPP/LANG_PY/NET/OS/LINUX/DB_MYSQL（约 20 条）构成 CV 算法岗里的"开发八股"主体。
- 直接说明"两类岗位都问"的证据写在 `why_common` 字段（如 ALGO_CV_MM-195「模型部署、推理延时分析、量化精度损失已不再是算法部署工程师的分内事，感知算法岗同样会考察」、-334「后端开发岗面经直接问 Transformer 与残差」、-101/-102 掘金原文把 C++/Python 八股列入 CV 岗准备清单、-172「语音算法岗问 C/C++」）。
