# DEV_DRIVER 来源清单（驱动/嵌入式方向采集）

输出文件：`C:\Users\13831\Desktop\八股\raw\DEV_DRIVER.jsonl`（209 条，UTF-8 JSONL，已通过 json.loads 逐行自检）

## track 口径说明（给主控统计用）
- `dev`：驱动/嵌入式岗位独占考点（内核、RTOS、总线、启动链等）。
- `both`：同一知识点在后端开发与算法工程化岗面试中也常见（OS/计网/C++语言/手撕/量化/HR 通用），按题目类型客观标注，不要求同一来源同时出现两类岗位。
- 无 `algo`：所有材料均为开发侧面试场景。

## 覆盖平台（5 个）
牛客、CSDN、面试网站(面灵AI)、公众号(EE Time 头条转载)、GitHub。

## 来源 URL（22 个去重 URL，均实际访问/读取过正文或含题面的搜索结果）
1. 牛客《嵌入式Linux驱动必考八股文清单》 http://www.nowcoder.com/discuss/864181196555677696?sourceSSR=home （25条）
2. 牛客《简历写了FreeRTOS…嵌入式必备20道八股整理》 http://www.nowcoder.com/discuss/926405762904002560?sourceSSR=home （20条）
3. 牛客《嵌入式C语言必备20道八股文》 https://www.nowcoder.com/discuss/910440666369392640?sourceSSR=home （20条）
4. 牛客《vivo 暑期实习面经｜嵌入式方向》 https://www.nowcoder.com/discuss/888836210213289984?sourceSSR=home （18条，公司vivo/实习）
5. 牛客《嵌入式大厂面经汇总包括百家大厂面经·高频题清单》 https://www.nowcoder.com/discuss/938471076881776640 （25条）
6. 牛客《面试凉经+1(SoC原厂驱动岗一二面复盘)》 https://www.nowcoder.com/discuss/938361765895602176?sourceSSR=home （9条）
7. 牛客《全志科技嵌入式软件开发二面面经》 https://www.nowcoder.com/discuss/873125907370672128?sourceSSR=home （5条，含答案）
8. CSDN《Linux驱动工程师春招笔试面试全攻略》 https://blog.csdn.net/xiaoyingxixi1989/article/details/148412005 （6条，含答案）
9. CSDN《嵌入式 Linux 字符设备驱动核心知识点汇总》 https://blog.csdn.net/2601_96618230/article/details/167224544 （7条）
10. CSDN《嵌入式面试官反复在抠的就那几个知识点》 https://www.nowcoder.com/discuss/912634402264387584?sourceSSR=home （3条）
11. CSDN论坛《2025—2026嵌入式开发面试高频考点：RTOS、设备树》 https://bbs.csdn.net/weixin_26843605/article/details/100310110 （16条，含答案）
12. 牛客《嵌入式大厂招聘到底要什么？别再用会点灯做过小车去投华为大疆》 https://www.nowcoder.com/discuss/923841950229241856?sourceSSR=home （5条）
13. 面灵AI·C语言真实面经汇总(佰维存储笔试/长安汽车一面/大疆一面) https://mj.mianlingai.com/tag/C%E8%AF%AD%E8%A8%80/ （7条）
14. GitHub xiaowenxia/embedded-notes (driver.md/uboot.md/cortex.md) https://github.com/xiaowenxia/embedded-notes/blob/master/driver.md （8条，经 jsDelivr/raw 实际下载正文）
15. 公众号(电子发烧友)《2026年了，还只会背八股文的嵌入式工程师》通用笔试高频题 https://www.toutiao.com/a7693532145151427082/ （6条，含答案）
16. 牛客《9月了还不开始啃嵌入式八股？》 https://www.nowcoder.com/discuss/920946547167072256?sourceSSR=home （3条）
17. 牛客《秋招八股清单,自己整理的踩坑大全》 http://www.nowcoder.com/discuss/919518180299534336?sourceSSR=home （4条）
18. 牛客《地平线 嵌入式软件开发 一面 拷打》 https://www.nowcoder.com/discuss/863728992384290816?sourceSSR=home （13条，公司地平线/实习）
19. CSDN《百度底层软硬件面经》 https://m.blog.csdn.net/m0_64110343/article/details/161143725 （3条，公司百度/社招）
20. 牛客《小米内推官嵌入式题单》 https://www.nowcoder.com/users/828704072 （4条）
21. 牛客《嵌入式Linux开发必考八股文》 https://www.nowcoder.com/discuss/865498340400627712 （正文JS渲染未抓到，题面见搜索摘要；未单独计条，作设备-驱动-总线/中断上下半部高频佐证）
22. 牛客《嵌入式经典必备八股文目录大纲》 http://www.nowcoder.com/discuss/904277365574881280?sourceSSR=home （作目录佐证，未单独计条）

## 公司覆盖
vivo、地平线、全志科技、大疆、华为、百度、小米、长安汽车、佰维存储、SoC原厂驱动岗等（汽车电子/智驾：地平线、长安；SoC原厂：全志、瑞芯微系；手机硬件类：vivo、小米）。

## 失败渠道（已尝试、正文不可达）
- 知乎专栏 https://zhuanlan.zhihu.com/p/2024079631851032905 → 403 Forbidden（多次）。
- eet-china 原文 https://www.eet-china.com/mp/a529211.html → fetch failed，改用同一文章的头条镜像（含题面与答案）。
- 腾讯云社区《linux驱动最新面试题(含答案)》 https://cloud.tencent.com/developer/article/2088049 → 404。
- GitHub 仓库 ZhongYi-LinuxDriverDev/EmbeddedSoftwareEngineerInterview：github.com 直连 fetch failed；jsDelivr 可达但 md 正文已被作者撤下(只留公众号引流页)，未采集其内容、未编造。
- 牛客部分页面正文为前端渲染，865498340400627712 只取到搜索结果中的题面片段；其余牛客页面经 sourceSSR=home 变体成功读到正文。
- 牛客《嵌入式秋招里最容易被问住的面试题》(911646694930931712)：内容与其他 C 语言八股源高度重复，未单独记录以避免灌水。

## 质量说明
- 仅记录在正文/搜索题面中真实出现的题目；来源无答案时 answer 以 "补:" 前缀补写要点。
- 同一题目跨来源重复出现是刻意保留的频次信号（spec 第3条允许，仅同源去重）。
- 2026 新考点覆盖：端侧量化 PTQ/QAT、异构(NPU/DSP)调度、dma-buf 零拷贝、AI 写驱动背景下八股门槛变化（见 150/151/152 与记录154的讨论语境）。
