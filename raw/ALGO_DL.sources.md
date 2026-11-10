# ALGO_DL 采集来源清单（track=algo 为主：深度学习通用八股 + 训练调参实战 + 深度学习岗面经）

- 输出文件：`ALGO_DL.jsonl`（252 条，自检 `python -c "import json;[json.loads(l) for l in open(r'C:\Users\13831\Desktop\八股\raw\ALGO_DL.jsonl',encoding='utf-8') if l.strip()]"` 通过）
- 覆盖：module DL 177 / DSALGO 21 / ML 16 / PERF 16 / MATH 9 / HR 4 / LANG_PY 3 / RL 2 / QUIZ 2 / CV 1 / SCENE 1
- track：algo 162、both 90（both = 材料显示开发岗与算法岗共同考察）
- 平台（8 个）：CSDN 111、牛客 86、其他(简书/电子发烧友/腾讯云社区) 34、博客园 6、B站(视频文字稿) 5、面试网站(面灵AI) 4、知乎 4、掘金 2
- 不同 URL/来源：37 个（>=8 要求满足）

## 一、已深读并逐题拆条的来源

| # | 来源 | URL | 平台 | 说明 |
|---|---|---|---|---|
| 1 | 算法岗必知的50个PyTorch面试问题 | https://www.nowcoder.com/discuss/779838504879632384 | 牛客 | 50 题全量拆条（含 PyTorch API 坑、分布式、部署） |
| 2 | 2019春招算法面经汇总（美团/腾讯/阿里/百度/vivo…） | https://www.nowcoder.com/discuss/353147160780808192 | 牛客 | 真实面经逐题拆条，带公司 |
| 3 | 机器学习/算法工程师面试题目与答案-深度学习部分1 | https://blog.csdn.net/weixin_40962955/article/details/138162771 | CSDN | BN/梯度消失/RNN/GroupConv/VGG/DropConnect 等 18 题 |
| 4 | 算法工程师《面试八股文》——葵花宝典 | https://blog.csdn.net/Stuomasi_xiaoxin/article/details/147483294 | CSDN | 直连返回 404，题面取自搜索索引的**目录级题面清单**（LN和BN/交叉熵推导/手撕多头注意力/AUC/softmax/手撕NMS/BN可学习参数…），记录 16 条 |
| 5 | 深度学习面试问题汇总（基础理论15题/CNN进阶/场景题） | https://devpress.csdn.net/v1/article/detail/147471542 | CSDN | 重定向页 404，题面取自搜索索引的题面清单，记录 15 条（手推链式法则/重参数化/信息瓶颈/LSTM梯度流/RepVGG/推理提速5倍场景题） |
| 6 | 视觉算法工程师面试真题80问（2023-2026，标注英伟达/字节/百度/快手） | https://blog.csdn.net/weixin_43977163/article/details/163927924 | CSDN | 只取「深度学习基础八股」一节（CV 专项不取） |
| 7 | 一份NLP算法方向的社招面经（小红书/抖音/蚂蚁/寒武纪） | https://m.elecfans.com/article/1871391.html | 其他 | 22 条真实面经逐题拆条（LN与BN/手写LN/LSTM参数量/AUC证明/CE vs MSE/残差/DDP与DP/混合精度/蒸馏量化剪枝） |
| 8 | 面试题详解：分布式训练技术与显存优化全解析 | https://www.jianshu.com/p/d7464a5d6ed6 | 其他 | 9 条（DP/DDP/allreduce 分桶/PP/TP/3D/ZeRO/Offload/RingAllReduce/显存选型）；同名 51CTO 页面为 JS 混淆无法抓取 |
| 9 | 校招｜一个"普通人"的秋招算法岗上岸心得（旷视/腾讯/大华/网易等） | https://blog.csdn.net/Kaiyuan_sjtu/article/details/118214941 | CSDN | 11 条（BN+Dropout冲突/BN反传/Conv-BN融合/BN-LN-IN-GN/感受野/softmax溢出/pooling反传/可分离卷积参数量/提速一倍）；知乎原页 https://zhuanlan.zhihu.com/p/363048052 直连 403 |
| 10 | 网易算法实习面经（2019.3） | https://blog.csdn.net/wzt_gjt/article/details/88546710 | CSDN | 参数量/特征图尺寸/MobileNet/BN位置 |
| 11 | 突击宝典：pytorch面试高频考点精析 | https://blog.csdn.net/weixin_43859829/article/details/154435874 | CSDN | view与reshape、contiguous、detach与no_grad、梯度累加 |
| 12 | PyTorch使用中的10个常见坑及解决方案 | https://blog.csdn.net/weixin_35754676/article/details/156303643 | CSDN | detach 断图、num_workers 与 /dev/shm bus error |
| 13 | Debug记录（一） | https://blog.csdn.net/qq_43854103/article/details/142665969 | CSDN | view 非连续、DDP 下 BN in-place 报错、requires_grad 传染 |
| 14 | Pytorch 基础-tensor 数据结构 | https://juejin.cn/post/7173022754906570788 | 掘金 | as_tensor 零拷贝、requires_grad_/detach、reshape 副本 |
| 15 | FAQ_Of_LLM_Interview 面试题精讲：从梯度下降到反向传播全解析 | https://blog.csdn.net/gitblog_01101/article/details/151549655 | CSDN | SGD/Adam/AdamW 区别、梯度裁剪与工业界梯度累积、三行核心代码 |
| 16 | 神经网络优化：损失函数、优化器与梯度消失问题 | https://blog.csdn.net/root_123456_/article/details/163615961 | CSDN | AdaGrad→RMSProp→Adam→AdamW 演进与"Adam 权重衰减与L2不等价" |
| 17 | 算法面经常考题整理（2）深度学习 | https://blog.csdn.net/Zssss12/article/details/153699174 | CSDN | 梯度消失/爆炸成因、优化器家族、BN/LN、标签平滑、Grad-CAM、量化 |
| 18 | AI筑基录——损失函数篇 | https://blog.csdn.net/ShanYue_j_j/article/details/162974256 | CSDN | Focal Loss 推导动机、label_smoothing 一行实现 |
| 19 | 梯度下降法及其衍生（含 Muon/SPS） | https://blog.csdn.net/wmxname/article/details/167398820 | CSDN | 2026 新优化器 Muon、SPS（新考点） |
| 20 | 模型训练师进阶系列（训练排障/评测Baseline/多GPU选型） | https://blog.csdn.net/qq_17525509/ | CSDN | 分层排障、只看Loss等于白训、DDP vs FSDP/ZeRO 选型（博客列表页，含正文摘要） |
| 21 | 深度学习面试核心考点解析（Python深度学习常见面试题） | https://wenku.csdn.net/doc/mudsx4f7cc | CSDN | 梯度消失/反传/池化/LSTM-GRU/Attention |
| 22 | 十万字总结机器学习面试问题 | https://www.cnblogs.com/geeksongs/p/15523179.html | 博客园 | ICS/BN、激活函数、Dropout、偏差方差、交叉熵 |
| 23 | 标签平滑(label smoothing)的通俗理解 | https://www.cnblogs.com/whustczy/articles/12520239.html | 博客园 | 标签平滑为什么 work |
| 24 | 2025春招实习面经汇总（已接阿里offer） | https://www.nowcoder.com/discuss/736868736837173248 | 牛客 | **track=both 关键证据源**：寒武纪 PyTorch框架研发实习=「C++ 八股、操作系统八股、算法数据结构」；淘天深度学习引擎=「C++、矩阵乘法基本思路」；美团=「Attention逻辑+CUDA架构 GMEM/SMEM 时延」 |
| 25 | 拼多多 大模型算法 秋招二面 | http://www.nowcoder.com/discuss/930757810768343040 | 牛客 | OOM 排查/梯度累积与 batch 等价性/混合精度梯度溢出/√dk 缩放/显存四要素 |
| 26 | 互联网大厂算法岗深度学习八股文—高频考点系列（二） | https://www.nowcoder.com/discuss/782349785457094656 | 牛客 | 防止过拟合三件套（页面正文抓取被截断，仅取到 1 题完整内容） |
| 27 | 机器学习工程师面试AI辅助攻略 | https://www.mianlingai.com/blog/ml-engineer-interview-ai-guide | 面试网站(面灵) | 明确标注「深度学习（中大厂高频）：反向传播链式法则推导、BatchNorm（训练/推理差异经常考）、Adam vs SGD、自注意力」；并给出 ML 岗一面通过率低于后端前端 |
| 28 | B站：2026春招算法工程师·深度学习高频面试题（视频文字稿） | https://page.sm.cn/blm/video-page-710/video?h=www.bilibili.com&id=26_be003e56e65d3217f7d76304690af73b | B站 | BN 参数量/BN 位置/BN 优缺点与小batch与RNN/batch size 过小的影响 |
| 29 | B站：深度学习别再瞎调参了（三层框架，视频文字稿） | https://page.sm.cn/blm/video-page-710/video?h=www.bilibili.com&id=26_7f48a22aa460a5792d13a7aefe6a5aee | B站 | 五大核心参数（Loss/学习率/batch/优化器/正则）炼丹方法论 |
| 30 | 面试准备深度学习（graph nlp ts） | https://zhuanlan.zhihu.com/p/393432198 | 知乎 | 不收敛四步排查、学习率与不收敛、标签平滑为什么 work（直连 403，正文取自搜索索引，已标注） |
| 31 | 如何优化你的模型 | https://zhuanlan.zhihu.com/p/360647927 | 知乎 | focal loss/soft F1 在某比赛无效、label smoothing+emb mixup 提 0.5%（同上，搜索索引正文） |
| 32 | Tips and tricks for Neural Networks | https://blog.csdn.net/zhaohongfei_358/article/details/123741689 | CSDN | 课程学习、最重要超参是学习率、batch 取 2^n |
| 33 | 人工智能学习总结 | https://blog.csdn.net/qq_37481709/article/details/144451103 | CSDN | 常用损失函数清单、调参技巧 |
| 34 | 深度模型优化性能调参 | https://blog.csdn.net/qq_16234613/article/details/79596609 | CSDN | 测试集也做增强、多任务 loss 量级对齐 |
| 35 | 【CNN调参】图像分类算法优化技巧 | https://blog.csdn.net/just_sort/article/details/104984333 | CSDN | cosine vs step decay 学习率衰减 |
| 36 | 深度学习面试知识点汇总 | https://cloud.tencent.com/developer/article/2346590 | 其他 | batch size 为什么取 2 的次幂、ICS 详解 |
| 37 | 面经汇总（整理自牛客/小红书等平台）learn-cs336 | https://github.com/bcefghj/learn-cs336/blob/main/interview/06-%E9%9D%A2%E7%BB%8F%E6%B1%87%E6%80%BB.md | GitHub | 小红书一面：自注意力时间/空间复杂度、MHA 与单头差异（页面抓取仅返回部分内容） |
| 38 | 深度学习中神经网络与损失函数优化 | https://blog.csdn.net/wwwwwjjnsnns/article/details/151874302 | CSDN | 学习率衰减调度 StepLR/MultiStepLR 与优化器适用场景对照 |

## 二、失败/受限渠道（如实记录）

1. **小红书 站内搜索/笔记页**：`https://www.xiaohongshu.com/search_result?keyword=算法岗面经` 需登录 + JS 渲染，WebFetch 只拿到重定向提示，无法取正文。已改由「面经聚合站/牛客/电子发烧友」间接抓取小红书公司面经（记录中 asker_company=小红书，platform 记实际抓取站点）。
2. **力扣讨论区「深度学习」话题**：`https://leetcode.cn/discuss/topic/shen-du-xue-xi/` 前端渲染，返回内容为配置与翻译文本，无帖子正文 → 0 条。
3. **知乎专栏**：`zhuanlan.zhihu.com/p/363048052`、`p/620320517`、`p/1900931783559743270` 直连 403（反爬）。363048052 的题面已通过其 CSDN 转载版(#9)完整取到；393432198/360647927 使用搜索索引正文并在表中标注。
4. **GitHub**：`adongwanai/AgentGuide` 的 `docs/04-interview/18-algorithm-ai-coding-question-bank.md`（含阿里/字节/腾讯/MiniMax 手撕 Adam、手写知识蒸馏、手动反向传播等 L3/L4 题）返回 404（路径变更），未取到原文；`amusi/AI-Job-Notes` 与 `wdndev/llm_interview_note` 抓取仅返回概述性内容，未拆条入库（其「算法岗重模型/项目，开发岗重工程」结论已在回报中作定性参考）。
5. **51CTO / CSDN DevPress 重定向页**：`https://blog.51cto.com/u_15428632/14602478` 返回 JS 混淆文本；`datacanvas.csdn.net/69d8caeb72111d255bf88b62.html` 404 → 改用同文简书版本(#8)。
6. **牛客 8 股系列（#26）**：正文抓取被截断，只取到 1 题完整题面+答案。

## 三、与主控统计相关的提示

- `topic` 已按 `_taxonomy.md` 归一，DL 通用底座的核心 topic（BatchNorm原理与训练推理差异 / 梯度消失与爆炸及解决 / 神经网络反向传播推导 / 激活函数对比 / 梯度下降与变体SGD-Momentum-Adam-AdamW / BN与LN对比 / 分布式训练数据并行DDP / 混合精度训练 / 显存OOM排查 / 参数量与FLOPs计算 / PyTorch常见API坑 / 收敛不起来的排查思路）均可直接 join 其他代理的文件做频次比对。
- `track="both"` 的 90 条即"开发岗与算法岗重合"候选，其中 `why_common` 字段带原文证据的有：ALGO_DL-194（寒武纪 PyTorch 框架研发：C++ 八股+操作系统八股+DL）、ALGO_DL-193（美团：Attention + CUDA 存储层级）、ALGO_DL-195（阿里控股：C++/Linux + 服务器调优）、ALGO_DL-196（百度：CUDA 手撕 All-Reduce + 矩阵乘法）、ALGO_DL-171/252/155/157/214（Conv-BN 融合、量化、混合精度、推理提速场景）、ALGO_DL-114（Python 装饰器）、ALGO_DL-134~140/234/235（PyTorch API 坑）、ALGO_DL-138（num_workers 与 /dev/shm）、ALGO_DL-086（阿里"both算法上和模型选择上"深挖项目）、ALGO_DL-169/177（BN 训练/推理差异 + PyTorch 实现）。
