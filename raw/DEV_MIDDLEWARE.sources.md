# DEV_MIDDLEWARE 采集来源清单

输出主文件：`DEV_MIDDLEWARE.jsonl`，共 **210 条**记录，覆盖 **74 个不同 URL**、**9 个平台**（牛客/CSDN/掘金/GitHub/博客园/B站/面试网站(面灵)/文档书籍/其他），track 分布：dev=180、both=29、algo=1。

## 采集方式
- WebSearch 检索式 10 组（中间件八股、Kafka ISR/HW/LEO、Redis 穿透击穿雪崩、Nginx/限流、ZK/Nacos/etcd、Dubbo/gRPC、分布式事务/ID、HDFS、分库分表、SkyWalking/Sentinel、算法岗面经是否问中间件、2026 大模型推理网关/KV Cache 等）。
- WebFetch 深读 10 个正文页：CSDN·Kafka面试与生产事故实战、掘金·Kafka 12题、xiaolincoding.com/redis（含 cache_problem/aof/rdb/setnx/cluster 子页链接）、GitHub doocs/advanced-java mq-interview.md(raw)、面灵AI Redis面经汇总页(125条)、牛客·字节后端面经03、JavaGuide RPC 专题、博客园·大模型推理平台(KV Cache)、小林·缓存三问题正文。
- 其余来源以搜索结果中"题面即摘要"的原文条目入库（符合 spec 第4条豁免）。

## 主要来源（节选）
1. https://mj.mianlingai.com/tag/Redis/ （面灵面经，001-035 等）
2. https://blog.csdn.net/hhkrye/article/details/167377920 （Kafka Q1-Q10）
3. https://juejin.cn/post/7624444910118305832 （Kafka 12题）
4. https://github.com/doocs/advanced-java/blob/master/docs/high-concurrency/mq-interview.md
5. https://xiaolincoding.com/redis/ 及子页（072-081）
6. https://www.nowcoder.com/discuss/922661579517108224 （字节面经22条）
7. https://www.nowcoder.com/enterprise/715/interview （小红书校招含大模型算法岗面经，117/118）
8. https://javaguide.cn/distributed-system/rpc/ （149-152）
9. https://www.cnblogs.com/niumachen/p/21035470 （201-204 KV Cache/推理网关）
10. https://www.nowcoder.com/feed/main/detail/90c05c87e0414708976ab28b20a51d36 （小红书秒杀链路追问）
11. https://developer.aliyun.com/article/1766687 （epoll/io_uring/长连接，已按平台枚举归入"其他"）
其余 60+ URL 直接写在每条记录的 url 字段。

## 算法岗面经出现中间件/分布式题的直接证据
- 牛客·小红书大模型算法岗面经-02（2026-04）："redis集群环境下，你怎么保证…"：https://www.nowcoder.com/enterprise/715/interview （记录118，track=algo）
- 牛客·秋招第二挂 小红书（开发/算法混合拷问，含秒杀、Redis Lua、一致性）：https://www.nowcoder.com/feed/main/detail/90c05c87e0414708976ab28b20a51d36 （记录112-116，track=both）
- 面灵AI：百度·智能体算法一面问 Redis 持久化与分布式锁安全释放；蚂蚁·AI应用研发一面问 Redis bigkey/OOM/主从；字节·Agent开发一面问 Redis 单线程与持久化：https://mj.mianlingai.com/tag/Redis/ （记录002/003/011/029 等，track=both）
- 博客园·大模型推理平台一文：明确"传统后端工程师容易把 KV Cache 想当然当成 Redis 缓存"，推理网关/限流/Fallback 成后端与AI岗交叉考点（记录201-205）。

## 失败/未覆盖渠道
- 知乎、小红书、脉脉、力扣讨论区：未作定向抓取（搜索权重低/反爬）。
- ByteByteGo/System Design Interview 中文笔记站：搜索未出现可直达的独立站正文，未采集（相关题以国内 CSDN/牛客系统设计题替代）。
- xiaolincoding.com/mysql/：本次范围限定中间件，只取 Redis 部分；MySQL 主从/索引类题未收。
- 牛客部分 discuss 长帖仅能取首屏（如 924491135685234688 以搜索全文摘要入库，题面完整）。
- InfoQ、阿里云开发者社区、今日头条、腾讯云开发者社区的 article 正文通过搜索详情摘录入库，平台枚举统一归"其他"。

## 备注
- 所有 URL 均来自 WebSearch/WebFetch 实际结果，未编造；B站面经仅获得 page.sm.cn 的聚合页直达链接（058/108/109/189/192 引用）。
- freq_signal=high 表示来源明确标注必考/高频，或同一来源内多家公司重复出现同一考点。
