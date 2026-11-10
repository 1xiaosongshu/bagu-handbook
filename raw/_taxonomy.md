# 考点分类表 taxonomy v1（所有采集代理必须使用同一套 module + topic 归一化）

目的：让"哪些题最高频、哪些题开发与算法都考"变成**可机器统计的比对结果**，而不是主观判断。
因此每条记录必须打上 `module` + `topic`（尽量从下表选），并允许 `topic_new` 记录新考点。

## module 取值（固定枚举，不要自创）
- NET 计算机网络
- OS 操作系统
- LANG_CPP C++语言
- LANG_JAVA Java语言
- LANG_GO Go语言
- LANG_PY Python语言
- DB_MYSQL MySQL
- DB_REDIS Redis
- DB_OTHER 其他数据库(MongoDB/HBase/ES)
- MQ 消息队列(Kafka/RocketMQ/RabbitMQ)
- DSALGO 数据结构与算法(手撕代码)
- DESIGN 设计模式/设计原则
- LINUX Linux命令与工程实践
- DIST 分布式理论与系统设计
- SCENE 场景题/高并发实战
- MATH 数学基础(概率/线代/统计/优化)
- ML 机器学习(经典)
- DL 深度学习(通用)
- NLP_LLM NLP与大模型
- POSTTRAIN 后训练(预训练/SFT/RLHF/DPO/蒸馏)
- PRETRAIN 预训练与数据
- RL 强化学习
- RECSYS 搜索/广告/推荐
- CV 计算机视觉
- SPEECH 语音/多模态
- BIGDATA 大数据(Spark/Flink/Hive)
- PERF 推理部署与性能优化(工程化)
- DRIVER 驱动/内核/嵌入式/固件
- GAME_SERVER 游戏服务器/高性能网络编程
- SEC 安全基础
- AIENGINEER AI工程新考点(Agent/RAG/MCP/AICoding)
- HR 项目深挖/简历/HR面/科研论文
- QUIZ 智力题/开放题

## 各 module 高频 topic 参考名单（topic 字段请优先复用这些规范名）

### NET
TCP三次握手, TCP四次挥手, TIME_WAIT, TCP可靠传输, 拥塞控制, TCP与UDP区别, 粘包拆包, HTTP1.0/1.1/2.0/3.0, HTTPS与TLS握手, HTTP状态码, GET与POST, Cookie与Session, DNS解析过程, 从输入URL到页面, IP与子网划分, ARP, 路由与交换,  OSI七层与TCP/IP, Socket编程流程, 长连接短连接, 网络I/O模型, select/poll/epoll, epoll边缘触发水平触发, 零拷贝, 抓包排查, IPv6, CDN, WebSocket, 心跳保活

### OS
进程与线程区别, 协程与线程区别, 进程间通信IPC, 线程同步方式, 死锁四条件与预防, 内存管理分区, 虚拟内存, 页面置换算法, 缺页中断, 页表与TLB, 用户态与内核态, 系统调用, 中断, 调度算法, 实时系统, 内存泄漏与越界, 栈与堆区别, 缓存一致性与MESI, 原子操作与内存屏障, 自旋锁与互斥锁, 读写锁, 信号量与互斥量区别, 守护进程, 僵尸进程与孤儿进程, fork与vfork, wait系统调用, 大页内存, NUMA, CPU缓存与局部性, 中断下半部tasklet, Linux进程调度CFS, 容器与namespace/cgroup

### LANG_CPP
虚函数与多态实现, 纯虚函数与抽象类, 构造函数能否虚函数, this指针, 四种类型转换, 深浅拷贝, 三大函数, 析构函数虚必要性, 内存对齐, new与delete, malloc与free区别, 内存池, 智能指针shared_ptr, unique_ptr, weak_ptr, 循环引用, 右值与移动语义, std::move与forward, RVO与NRVO, 模板与特化, STL容器底层, vector扩容, map与unordered_map, list, 迭代器失效, 算法库, 异常处理, const与static用法, 宏与inline, 编译链接四阶段, 静态库动态库, 符号表, C与C++区别, volatile, static_assert, 设计模式在C++落地, 并发memory_order

### LANG_JAVA
面向对象三大特性, 重载与重写, 接口与抽象类, 值传递, String不可变, final/finally/finalize, 基本类型与包装类缓存, 自动装箱, 四大力容器, HashMap底层JDK8, HashMap线程不安全, ConcurrentHashMap, 哈希冲突解决, ArrayList与LinkedList, TreeMap, HashSet, 泛型与类型擦除, 反射与注解, 动态代理JDK与CGLIB, SPI, 序列化, JVM内存区域, 类加载与双亲委派, JVM判断存活与回收算法, GC Roots, 垃圾收集器G1/CMS/ZGC, 三色标记, 内存溢出排查, JVM调优参数, 线程创建方式, 线程池7参数, 线程池执行流程, 线程状态, wait与sleep, synchronized底层, 锁升级过程, volatile原理, CAS与ABA, AQS原理, ReentrantLock, ThreadLocal与内存泄漏, 原子类, JMM happens-before, 死锁排查, 注解与AOP, Spring IOC, Spring Bean生命周期, Spring循环依赖三级缓存, Spring AOP, Spring事务传播与失效, SpringBoot自动装配, SpringMVC流程, MyBatis缓存与#{}$\u007b\u007d区别, Maven, Netty线程模型, Netty拆包, Netty零拷贝

### LANG_GO
GMP调度模型, goroutine与线程区别, channel底层与原理, 关闭channel panic, select机制, sync.WaitGroup与Mutex, sync.Map, context用法与传递, GC三色标记与写屏障, 内存逃逸分析, 垃圾回收触发时机, slice底层与扩容, map底层与并发安全, interface与类型断言, defer执行顺序, panic与recover, goroutine泄漏, JSON序列化标签, 值传参和指针传参, 泛型, init函数, Go内存分配器tcmalloc, atomic, errgroup

### LANG_PY
Python特点与GIL, 可变与不可变类型, list与tuple与dict与set, 深拷贝浅拷贝, 小整数缓存, is与==, 装饰器, 生成器与迭代器, yield原理, 闭包与作用域LEGB, 垃圾回收引用计数与分代, 内存管理, 多线程多进程协程, asyncio事件循环, 并发库选择, 元类, 魔术方法, 上下文管理器, Python内存优化, numpy/pandas高频操作, 类型注解, 虚拟环境管理, Python打包与依赖

### DB_MYSQL
三大范式与反范式, 数据类型选择, InnoDB与MyISAM, 聚簇索引与非聚簇索引, 索引B+树原理, 覆盖索引, 最左前缀, 索引失效场景, 回表, 主键自增vs UUID, EXPLAIN执行计划, 慢查询优化, 事务ACID实现, 隔离级别与脏读不可重复读幻读, MVCC ReadView, 当前读与快照读, 锁机制行锁间隙锁临键锁, 死锁排查, redo log, undo log, binlog, 两阶段提交, WAL, 缓冲池与刷脏, 分库分表与路由, 主从复制原理与延迟, 高可用MHA/MGR, 连接池, SQL优化案例, 大表DDL,  count优化, 唯一索引与空值

### DB_REDIS
Redis为什么快, 数据结构与底层编码, 单线程与6.0多线程, 持久化RDB与AOF, 混合持久化, 内存淘汰策略, 过期删除策略, 缓存穿透, 缓存击穿, 缓存雪崩, 缓存与数据库一致性(Cache Aside/延迟双删/订阅binlog), 分布式实现方式, 主从复制与哨兵, Cluster槽与迁移, 分布式锁SETNX与Redisson看门狗, Redlock争议, 事务MULTI与Lua, 发布订阅, Stream, 管道pipeline, 大key与热key, 布隆过滤器, 位图与HyperLogLog, GEO, Redis与Memcached, 线上问题排查, 限流实现

### MQ
Kafka架构与角色, Broker与分区副本, ISR与HW与LEO, Leader选举, 消息不丢失三阶段, 消息重复消费与幂等, 顺序消息, 高可用与ACK机制, 消息积压处理, Kafka高性能原因(顺序写/零拷贝/页缓存/批), 日志段与索引, 消费者组与Rebalance, 拉模式与推模式, 分区数设置, 与RocketMQ/RabbitMQ对比, 延迟消息, 事务消息, 死信队列, 消息可靠性投递, 削峰填谷, 广播与点对点, 元数据管理ZK/KRaft

### DSALGO
二分查找与边界, 排序(快排/归并/堆)手写, 排序稳定性与复杂度, 手写LRU/LFU, 链表反转与判环, 链表合并, 数组双指针, 滑动窗口, 前缀和与差分, 单调栈, 单调队列, 哈希表手写, 栈队列实现, 二叉树遍历递归与非递归, BST, 平衡树与红黑树思想, 堆与TopK, BFS与DFS, 回溯(排列组合子集), 剪枝, 动态规划(背包/子序列/区间/状态压缩), 贪心与DP区别, 并查集, 拓扑排序, 最短路径Dijkstra与Floyd, 最小生成树, Trie, 线段树与树状数组, 字符串匹配KMP, Manacher, 位运算技巧, 大数与字符串相加, 手写线程安全队列, 手写生产者消费者, 手写快速幂与大数取模, 复杂度分析, 手写json解析/深拷贝/防抖节流/观察者, 复杂度对比表

### DESIGN
六大设计原则, 单例(懒汉饿汉双检锁静态内部类), 工厂与抽象工厂, 建造者, 原型, 观察者, 策略, 责任链, 模板方法, 装饰器, 适配器, 门面, 状态, 手写单例线程安全, 依赖倒置, SOLID与阿里手册

### LINUX
常用命令, grep/sed/awk, ps与top排查, 查看端口lsof/netstat, 文件权限chmod, 软链接硬链接, 管道与重定向, shell脚本, 查日志定位问题, 系统负载load, 内存free理解, CPU steal, 磁盘IO iostat, 文件描述符限制, inotify, crontab, systemd服务, 内核参数调优, 性能排查工具perf/btrace, strace定位, SSH, tcpdump

### DIST
CAP与BASE, 一致性协议Paxos/Raft/ZAB, 分布式事务(2PC/TCC/本地消息表/ Saga), 分布式ID生成, 一致性哈希与虚拟节点, 负载均衡算法, 服务注册发现, 熔断限流降级, 幂等设计, 分布式缓存设计, 消息可靠性, 服务网格与网关, 单元化, 高可用设计, 秒杀系统设计, 短链系统, 排行榜, Feed流, IM消息系统, 附近的人, 分布式锁选型, 时间轮, 长尾延迟, 异地多活, 系统设计方法论(容量估算)

### SCENE
接口超时重试, 海量数据去重, 内存溢出线上排查, CPU 100%排查, 慢SQL排查, 服务宕机恢复, 全链路压测, 灰度发布, 缓存设计题, 日志系统设计, 订单状态机, 对账, 热点更新, 大文件上传下载, 实时统计, 数据倾斜

### MATH
概率基础与贝叶斯, 期望方差协方差相关, 常见分布, 大数定律与中心极限定理, 假设检验与p值, 置信区间, 极大似然估计, 矩阵与特征值SVD, 向量空间与秩, 梯度与方向导数, 凸优化与拉格朗日, KKT条件, 范数与正则化, 信息熵与KL散度, 交叉熵本质, 数值稳定性与溢出, 浮点数精度, 排列组合题

### ML
过拟合与欠拟合及解决, 偏差与方差, L1与L2正则区别, 逻辑回归推导, LR为什么用交叉熵, 线性回归与假设检验, 决策树ID3/C4.5/CART, 信息增益与基尼系数, 剪枝, 随机森林与GBDT区别, XGBoost原理与正则, LightGBM与XGB对比, Bagging与Boosting, SVM与核函数, 支持向量与对偶, KNN与K值选择, 朴素贝叶斯, 聚类K-Means与DBSCAN, 层次聚类, GMM与EM推导, PCA原理与推导, SVD与LDA降维, 特征工程与分箱, 缺失值与异常值处理, 类别不平衡(SMOTE/重采样/损失加权), 交叉验证, 评估指标(AUC/KS/F1/P R/精确率召回率), 混淆矩阵, 学习曲线, 模型选择与调参, 多分类与多标签, 时间序列基础, 因果推断/uplift, A/B测试样本量与显著性

### DL
神经网络反向传播推导, 梯度消失与爆炸及解决, 激活函数对比(ReLU/GELU/Sigmoid/Tanh), 初始化方法, BatchNorm原理与训练推理差异, LayerNorm与GroupNorm, BN与LN对比, 梯度下降与变体SGD/Momentum/Adam/AdamW, 学习率策略warmup与退火, 优化器选择, 过拟合抑制(dropout/正则/增广/早停), Dropout原理与缩放, CNN卷积与感受野, 池化作用, 残差连接作用, 常见骨干网络演进(LeNet/AlexNet/VGG/ResNet/MobileNet), RNN/LSTM/GRU与消失, seq2seq与注意力, 权值共享, 参数量与FLOPs计算, 损失函数设计, 类别不平衡损失Focal, 标签平滑, 知识蒸馏, 对比学习, 数据增广, 训练稳定性排查, 混合精度训练, 分布式训练数据并行DDP, 模型并行TP/PP, ZeRO, 梯度累积, 梯度裁剪, checkpoint与断点续训, 显存估算, 显存OOM排查, 多卡通信allreduce, 收敛不起来的排查思路, 可复现性, 大模型时代的DL基础是否仍问

### NLP_LLM
Transformer结构详解, 自注意力计算与复杂度, 多头注意力作用, QKV为何缩放, 位置编码(绝对/相对/RoPE/ALiBi), Encoder与Decoder差异, 因果掩码, LayerNorm位置Pre与Post, 参数量估算, BERT结构与预训练任务(MLM/NSP), GPT系列演进, BERT与GPT对比, word2vec与词向量, 分词与BPE/WordPiece, 上下文长度扩展, KV Cache原理与优化(Paged/MQA/GQA/MLA), 解码策略(greedy/beam/采样/nucleus/top-k), 幻觉成因与缓解, RAG流程与优化(切片/召回/重排/评测), 向量数据库与索引HNSW/IVF, 提示工程与CoT, Few-shot与In-context learning, 微调数据构造与质量, 长文本处理, MoE原理与负载均衡, 多模态(CLIP/LLaVA), Agent与函数调用, 规划与工具使用, 记忆模块, 多Agent协作, 大模型评测基准与自动评测, 推理框架(vLLM/TensorRT-LLM/SGLang), 量化(INT8/INT4/GPTQ/AWQ/FP8), 推理优化(批处理continuous batching/投机解码/并行化), 服务化部署与显存, 安全对齐与越狱, 数据配比与清洗

### POSTTRAIN
预训练流程与目标(next token), 预训练数据规模与配比, tokenizer训练, 训练稳定性spike处理, Scaling Law, SFT流程与数据构造, 指令数据集, 数据混合与去重, LoRA原理与超参(rank/alpha/target), QLoRA, Adapter与Prefix tuning, 全参微调vs LoRA选型, 微调显存与时间估算, 过拟合与灾难性遗忘, 多轮对话数据构造, RLHF三阶段流程, RM奖励模型训练, PPO原理与四个模型, PPO的KL约束与GAE, DPO原理与推导, DPO变体(IPO/KTO/SimPO/ORPO), GRPO原理与优势, 拒绝采样与Best-of-N, 对齐目标与安全性, 偏好数据标注标准, 蒸馏与ReST, 推理模型与CoT训练(s1/R1思路), RL训练奖励作弊reward hacking, 训练框架(DeepSpeed/Megatron/verl/OpenRLHF), SFT指标与评测, 人类评测流程, 后训练数据飞轮

### PRETRAIN
语料抓取与清洗, 质量过滤模型, 去重(MinHash/精确), 数据配比, tokenizer与词表, 课程学习, 训练目标与损失(NSP/CLM), 长上下文扩展训练, 训练并行策略, checkpoint与容错, loss spike, 算力与MFU估算, 多语言与中文语料

### RL
MDP五元组, 价值与策略, Bellman方程, 动态规划与蒙特卡洛, TD与时序差分, Q-learning与SARSA, DQN改进与trick, Policy Gradient推导, REINFORCE与baseline, Actor-Critic, A2C/A3C, PPO详解与clip, TRPO, GAE, DDPG/SAC/TD3, 连续控制, 探索与利用epsilon/UCB, 奖励设计与稀疏奖励, 模仿学习与行为克隆, 离线RL与CQL, 多智能体基础, 模型RL, RLHF与RL的关系, 环境模拟与并行采样, 收敛与调参

### RECSYS
推荐系统整体链路(召回/粗排/精排/重排), 多路召回, 协同过滤USER与ITEM, 矩阵分解, 内容召回与向量化召回(TWIN/DSSM), 双塔模型结构与负采样, 负样本构造与难度, 热门与冷启动, 用户序列建模(DIN/DIEN/SIM), 长序列建模, 精排模型演进(Wide&Deep/DeepFM/DCN/xDeepFM), 特征交叉方法, CTR预估校准, 多目标建模(MMOE/PLE/ESMM), 损失加权与样本空间不一致, 重排(规则/生成式/列表式DPP), 多样性与打散, 多兴趣召回MIND, 图召回与GNN, A/B实验与指标体系, 长期价值与留存, 归因与uplift, 广告竞价GSP/oCPX, 点击率与转化预估, 频控与反作弊, 特征平台与实时性, 数据泄漏问题, 线上服务与性能(打分量/延迟), Embedding服务, 召回索引与ANN, 样本构建与曝光偏差(IPS/position bias), 推荐大模型/生成式推荐, 工程链路(Flink实时特征), 评估指标GAUC/NDCG/Recall@K/AUC

### CV
图像预处理与归一化, 数据增广, 目标检测两阶段与一阶段(R-CNN系列/YOLO), Anchor与匹配, NMS与Soft-NMS, IoU变体, 损失函数CIoU/Focal, 检测评估mAP与AP各档, 分割(语义/实例/全景)与U-Net/Mask R-CNN, 关键点检测, 分类骨干与ViT, ViT结构patch与CLS, 卷积vs自注意力, 图像生成GAN/DDPM扩散模型原理, 稳定扩散与条件生成, CLIP与对比学习跨模态, 多模态大模型, 光流与视频理解, 3D点云基础, OCR与检测识别pipeline, 小目标检测, 类别不平衡与长尾, 蒸馏与量化在CV落地, 边缘部署TensorRT, 数据标注质量, 过拟合与增广, 显存与batch平衡, 工业质检场景, 医疗影像基础

### SPEECH
ASR流程与CTC, Whisper结构, TTS与声码器, 音频特征MFCC/梅尔谱, 语音大模型, 多模态对齐方式(Q-Former/Projector), 视频理解与时序建模, 音视频同步, 端侧部署, 评测指标(WER/CER/MOS)

### BIGDATA
HDFS架构与读写流程, MapReduce原理, YARN调度, Spark架构与RDD, Shuffle细节, 宽窄依赖, Spark倾斜与优化(广播join/加盐), Catalyst与Tungsten, 全量增量计算, Flink状态后端与Checkpoint, Watermark与乱序处理, 窗口类型, Exactly-once与两阶段提交, CEP, Hive数仓分层与SQL优化, 数据倾斜处理, 小文件问题, 拉链表, 实时数仓与湖仓(Iceberg/Hudi), 维度建模, 指标体系, 任务调度与依赖, 10亿数据去重/求TopK, 大文件分片统计

### PERF
服务性能优化思路, 火焰图与profiling, CPU/GPU利用率分析, 吞吐与时延与P99, 缓存优化, 批处理与合并请求, 异步化, 连接池与复用, 内存与GC调优, 数据库索引优化, 网络与序列化选型, 大模型推理吞吐优化, 显存优化, 量化与剪枝与稀疏, Kernel优化与CUDA基础, 编译优化O2与LTO, 压测与容量规划, 成本优化, 可观测性Trace/Log/Metrics

### DRIVER
内核模块与字符设备驱动框架, 设备树, 中断处理上半部下半部, 中断上下文限制, 软中断与tasklet与workqueue, 并发与竞态, 自旋锁与互斥锁选择, 原子操作, RCU, 内存分配GFP与kmalloc与vmalloc与dma, 内存映射mmap, IO模型与阻塞非阻塞, 平台驱动与总线与设备模型, 总线协议I2C/SPI/UART/CAN, USB与网卡驱动, 网络设备与NAPI, DMA与一致性, 电源管理休眠唤醒, 实时性PREEMPT_RT, 调试printk与ftrace与oops与panic与crash分析, 启动流程U-boot与kernel与rootfs, 交叉编译与工具链, Bootloader, 文件系统与MTD与NAND坏块, 嵌入式系统分层, Linux内核内存管理伙伴系统与slab, 进程调度实时优先级, ARM异常等级与MMU, 寄存器与位操作, 看门狗, 驱动与设备树解耦, C与汇编交互, 硬实时与软实时, RTOS与FreeRTOS任务与队列, 常见笔试：位段/对齐/ volatile/中断能否sleep

### GAME_SERVER
游戏服务器架构(进程模型/单进程多线程/多进程), 帧同步与状态同步, 同步频率与带宽优化, AOI与九宫格与十字链表, 场景管理与寻路A*, 战斗校验与反外挂, 数据库设计(玩家数据存取), 存档与脏数据, 跨服与匹配, 网关与前后端通信协议设计(protobuf), 长连接管理与心跳, 断线重连, 状态机与行为树, 定时器与时间轮, 实体组件ECS, 高并发写入与异步落盘, 热更新方案, 分布式ID与全局唯一, 日志与埋点, 平滑扩缩容, Skynet框架与actor模型, 协程在游戏服务器应用, 内存池与对象池, 卡顿排查与profiler, 网络丢包与插值补偿

### SEC
SQL注入与防御, XSS与CSRF, 越权与鉴权, JWT与Token设计, 加密与哈希与编码区别, AES与RSA与混合加密, 数字签名与证书链, HTTPS细节, 哈希加盐与密码存储, 常见漏洞OWASP Top10, 中间人攻击, 重放攻击, 限流与风控, 反爬, 数据脱敏与合规, 内网安全, 供应链安全, 大模型安全提示注入

### AIENGINEER
Agent架构(ReAct/Plan-and-Execute), 工具调用与function calling, MCP协议与实现, Agent记忆(短期/长期/向量), 多Agent协作与冲突, RAG生产化(检索质量/评测), AI Coding工具与流程, Prompt管理与回归测试, 模型路由与降级, 成本与延迟优化, 上下文工程, 评测与灰度, 幻觉治理, 数据闭环, Agent系统设计题(万级并发/在线考试系统), 大模型在传统业务落地经验

### HR
自我介绍, 项目最难问题与解决, 项目量化收益, 技术选型理由, 实习产出与协作, 冲突处理, 职业规划, 为什么选我们公司, 反问环节, 论文讲解与贡献, 科研与工程取舍, 代码量与学习习惯, 缺点与挫折, offer对比与议价, 期望城市, 抗压与加班, 为什么从算法转开发/开发转算法, AI对岗位冲击的看法, 实验室项目迁移能力, 手撕不会怎么办, 场景题无思路怎么办

### QUIZ
经典智力题(烧绳子/赛马/ weighing), 概率游戏题, 拼写与字符串类开放题, 估算题(城市有多少加油站), 逻辑推理, 海盗分金, 100人问题, 二进制与位计数题, 数组找重复缺失, 水壶问题, 时钟夹角

## topic_new 规则
若表中没有对应规范名，填 `topic: "OTHER"`，并同时填 `topic_new: "规范名（尽量短、和上表风格一致）"`。禁止把整道题原文当 topic。
