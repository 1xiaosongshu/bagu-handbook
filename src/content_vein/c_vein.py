# -*- coding: utf-8 -*-
"""知识脉络数据（纵向维度：从抽象到具体）。

设计：每条脉络是一棵知识树。
  root      —— 最抽象的本质（一段话讲清"这个东西到底是什么"）
  branches  —— 中层机制（讲清"为什么这样设计"），short 用于总图卡片
  children  —— 叶子细节（公式/边界/演进），并挂到现有考点 id

前端在「知识脉络」视图里渲染；卡片上显示所属脉络面包屑，点击可跳转。
图：每条脉络一张总图（diag_vein.overview 自动生成），关键概念可另配 diagram。
"""

VEIN_INDEX = [
    {"id": "storage", "name": "计算与存储的层级", "tagline": "用分层换速度"},
    {"id": "concurrency", "name": "并发与并行", "tagline": "同时与协作的三种粒度"},
    {"id": "network", "name": "网络：一次请求的旅程", "tagline": "把数据可靠又快速地搬到对面"},
    {"id": "database", "name": "数据系统", "tagline": "数据结构 + 算法 + 工程"},
    {"id": "language", "name": "语言与运行时", "tagline": "从源码到机器码的抽象机器"},
    {"id": "mldl", "name": "机器学习与深度学习", "tagline": "用损失函数拟合数据"},
    {"id": "infer", "name": "大模型推理", "tagline": "把模型变成低延迟高吞吐的生成服务"},
    {"id": "llm_app", "name": "大模型训练与应用", "tagline": "对齐、检索、智能体与落地"},
]

VEINS = [
    # ============================================================ 1 存储
    {
        "id": "storage", "name": "计算与存储的层级", "tagline": "用分层换速度",
        "root": (
            "计算机的本质是用分层存储换速度：越快的存储越贵、越小、离 CPU 越近；越慢的越便宜、越大、离得越远。"
            "寄存器 → L1/L2/L3 → 内存 → SSD → 磁盘 → 网络，每往下一层，容量涨一个数量级、延迟也涨一个数量级。"
            "所有性能问题，本质上都是「数据放错了层」或「层与层之间搬太多」。理解这条金字塔，就理解了缓存、"
            "虚拟内存、零拷贝、对象存储这一串考点。"
        ),
        "diagram": "vein_storage",
        "branches": [
            {"id": "storage_pyramid", "name": "① 存储金字塔与局部性", "short": "存储层级",
             "text": "访问局部性（时间局部性 + 空间局部性）是缓存有效的根本原因；多核下还有缓存一致性问题。",
             "children": [
                 {"name": "CPU 缓存与局部性", "text": "时间局部性（刚访问的还会访问）+ 空间局部性（相邻的会一起访问）；缓存行 64B。", "topics": ["q0464"]},
                 {"name": "缓存一致性与 MESI", "text": "多核各自有 L1，改数据要通知别人失效；MESI 用 Modified/Exclusive/Shared/Invalid 四态。", "topics": ["q0481"]},
                 {"name": "缺页中断", "text": "访问的页不在内存，CPU 陷入内核从磁盘调入，再重新执行指令。", "topics": ["q0482"]},
             ]},
            {"id": "storage_virtual", "name": "② 虚拟内存：每个进程都以为自己独占内存", "short": "虚拟内存",
             "text": "用页表把进程的虚拟地址映射到物理页，带来隔离、共享和换入换出；代价是地址转换的开销。",
             "children": [
                 {"name": "虚拟内存", "diagram": "mem_layout", "text": "进程看到的是虚拟地址空间，MMU+页表负责翻译；好处是隔离、简化分配、支持超额分配。", "topics": ["q0484"]},
                 {"name": "页表与 TLB", "text": "页表多级压缩空间；TLB 是页表的缓存，命中才不用查多级页表。", "topics": ["q0489"]},
                 {"name": "页面置换算法", "text": "内存满了挑一页换出：FIFO/LRU/Clock；缺页率是衡量标准。", "topics": ["q0490"]},
                 {"name": "内存管理分区", "text": "代码/全局/堆/栈/映射区；栈向下增长、堆向上增长。", "topics": ["q0470"]},
             ]},
            {"id": "storage_alloc", "name": "③ 内存分配：谁来管堆", "short": "内存分配",
             "text": "栈由编译器自动管理、快但小；堆由分配器管理、大但有碎片和开销。对齐影响访问效率。",
             "children": [
                 {"name": "栈与堆区别", "text": "栈自动分配释放、大小受限、快；堆手动/ GC 管理、大但慢、可能碎片。", "topics": ["q0475"]},
                 {"name": "内存对齐", "text": "按类型大小对齐，CPU 才能一次读出；不对齐可能降级成多次访问。", "topics": ["q0252"]},
                 {"name": "malloc 与 free / new 与 delete", "text": "malloc 分配原始内存，new 还调用构造；free/delete 配对释放。", "topics": ["q0241", "q0243"]},
                 {"name": "内存泄漏与越界", "text": "泄漏是分配后丢失指针；越界是写到不属于你的区域，可能踩坏堆元数据。", "topics": ["q0469"]},
             ]},
            {"id": "storage_io", "name": "④ 零拷贝与 IO：少一次拷贝就快一步", "short": "零拷贝IO",
             "text": "传统读文件要「磁盘→内核页缓存→用户态→socket→网卡」多次拷贝；零拷贝让数据在内核内直达。",
             "children": [
                 {"name": "零拷贝", "text": "sendfile/mmap+write 把数据留在内核态，省掉用户态往返的拷贝和上下文切换。", "topics": ["q0430"]},
                 {"name": "内存映射 mmap", "text": "把文件映射进进程地址空间，读文件像读数组，减少一次内核到用户的拷贝。", "topics": ["q0468"]},
                 {"name": "大文件上传下载", "text": "分片、断点续传、秒传（哈希去重）；避免一次性读入内存。", "topics": ["q0626"]},
             ]},
            {"id": "storage_scale", "name": "⑤ 海量存储：当单机放不下", "short": "海量存储",
             "text": "数据大到一台机器装不下，就要分布式存储：分片、副本、一致性；HDFS/对象存储/数仓是三种典型形态。",
             "children": [
                 {"name": "HDFS 架构与读写流程", "text": "NameNode 管元数据、DataNode 存块；写流水线、读就近；块默认 128M。", "topics": ["q0033"]},
                 {"name": "对象存储 MinIO", "text": "以对象为单位、扁平命名空间、HTTP API；适合图片/视频/备份等非结构化数据。", "topics": ["q0084"]},
                 {"name": "Hive 数仓分层", "text": "ODS→DWD→DWS→ADS 逐层加工；SQL 转 MR/Spark 任务。", "topics": ["q0034"]},
                 {"name": "实时数仓与湖仓", "text": "Iceberg/Hudi 让批流一体、支持增量更新，弥补 Hive 只能离线批量的问题。", "topics": ["q0039"]},
             ]},
        ],
    },
    # ============================================================ 2 并发
    {
        "id": "concurrency", "name": "并发与并行", "tagline": "同时与协作的三种粒度",
        "root": (
            "「同时」有三种粒度：进程（资源隔离的单位）、线程（CPU 调度的单位）、协程（用户态的轻量调度单位）；"
            "并行则是多核真正同时执行。粒度越细，切换越便宜，但隔离越弱。多个执行流要共享数据，就产生锁；"
            "锁用不好就死锁。当机器变多，并发问题升级为分布式问题：一致性、幂等、分布式锁。"
        ),
        "diagram": "vein_concurrency",
        "branches": [
            {"id": "conc_process", "name": "① 进程与线程：隔离与调度", "short": "进程线程",
             "text": "进程是资源分配的单位，线程是 CPU 调度的单位；线程共享进程地址空间，所以快但需要同步。",
             "children": [
                 {"name": "进程与线程区别", "diagram": "process_state", "text": "进程有独立地址空间、切换贵；线程共享地址空间、切换便宜，但一个崩全崩。", "topics": ["q0487"]},
                 {"name": "进程间通信 IPC", "diagram": "ipc", "text": "管道/消息队列/共享内存/信号量/信号/socket；共享内存最快但要自己加锁。", "topics": ["q0488"]},
                 {"name": "Linux 进程调度 CFS", "text": "按虚拟运行时间挑最「亏」的进程跑，红黑树组织，目标是公平。", "topics": ["q0465"]},
                 {"name": "调度算法", "text": "先来先服务/短作业优先/时间片轮转/多级反馈队列；各有吞吐与响应的取舍。", "topics": ["q0486"]},
             ]},
            {"id": "conc_coroutine", "name": "② 协程：用户态的轻量调度", "short": "协程",
             "text": "协程把切换从内核态搬到用户态，栈 KB 级、切换 ns 级，一个线程可承载几十万个协程。",
             "children": [
                 {"name": "协程与线程区别", "diagram": "coroutine", "text": "协程用户态切换不陷入内核，栈小；线程内核态切换、栈 MB 级。", "topics": ["q0471"]},
                 {"name": "GMP 调度模型", "diagram": "gmp", "text": "G 是协程、M 是线程、P 是逻辑处理器；P 本地队列 + 全局队列 + 偷取。", "topics": ["q0276"]},
                 {"name": "C++ 协程", "text": "无栈协程，编译器把函数变成状态机，promise 控制挂起/恢复。", "topics": ["q0256"]},
             ]},
            {"id": "conc_lock", "name": "③ 锁与同步：共享数据的代价", "short": "锁同步",
             "text": "并发读写同一份数据会出问题；互斥锁/读写锁/自旋锁/原子操作是不同场景下的原语。",
             "children": [
                 {"name": "死锁四条件与预防", "text": "互斥、持有并等待、不可剥夺、循环等待；破坏任一即可预防。", "topics": ["q0476"]},
                 {"name": "线程同步方式", "text": "互斥锁、读写锁、条件变量、信号量；按读多写少/写多读少选。", "topics": ["q0479"]},
                 {"name": "自旋锁与互斥锁", "text": "自旋锁忙等，适合临界区极短；互斥锁会睡眠，适合稍长。", "topics": ["q0483"]},
                 {"name": "读写锁", "text": "读读不互斥、读写/写写互斥，读多写少场景大幅提升并发。", "topics": ["q0485"]},
                 {"name": "原子操作与内存屏障", "text": "CAS 实现无锁；内存屏障防止编译器和 CPU 重排。", "topics": ["q0472"]},
             ]},
            {"id": "conc_dist", "name": "④ 分布式并发：从一台到一群", "short": "分布式并发",
             "text": "多台机器同时改一份数据，单机锁失效；要靠共识协议、分布式事务、幂等和分布式锁。",
             "children": [
                 {"name": "分布式锁选型", "diagram": "distributed_lock", "text": "Redis SETNX+看门狗、ZK 临时顺序节点、Etcd；各有性能与可靠性取舍。", "topics": ["q0126"]},
                 {"name": "分布式事务", "text": "2PC 强一致但阻塞；TCC/本地消息表/Saga 是最终一致的工程折中。", "topics": ["q0124"]},
                 {"name": "幂等设计", "text": "唯一键/去重表/状态机/Token，保证重复请求不产生副作用。", "topics": ["q0127"]},
                 {"name": "一致性协议 Paxos/Raft/ZAB", "text": "多数派投票选主、日志复制；Raft 用 leader + term + log index 讲清楚。", "topics": ["q0120"]},
             ]},
            {"id": "conc_io", "name": "⑤ 网络 IO 模型：一个线程如何扛住很多连接", "short": "IO模型",
             "text": "阻塞/非阻塞/IO 多路复用/信号驱动/异步；select/poll/epoll 是多路复用的演进。",
             "children": [
                 {"name": "select/poll/epoll", "text": "select 有 fd 上限、每次全量扫描；epoll 用红黑树+就绪链表，只返回就绪的。", "topics": ["q0423"]},
                 {"name": "epoll 边缘触发与水平触发", "text": "LT 只要没读完就一直通知；ET 只通知一次，必须一次读完（配非阻塞）。", "topics": ["q0422"]},
                 {"name": "网络 IO 模型", "text": "同步阻塞/非阻塞/多路复用/信号驱动/异步 IO；前四种都是同步，只有最后一种是真异步。", "topics": ["q0428"]},
                 {"name": "IO 模型与阻塞非阻塞", "text": "阻塞与否看数据没准备好时是否挂起；非阻塞要自己轮询。", "topics": ["q0181"]},
             ]},
        ],
    },
    # ============================================================ 3 网络
    {
        "id": "network", "name": "网络：一次请求的旅程", "tagline": "把数据可靠又快速地搬到对面",
        "root": (
            "网络的本质是「把数据从 A 搬到 B」，难点在可靠与快速不可兼得。分层是为了让每层只解决一个问题："
            "物理层传比特、链路层传帧、网络层（IP）负责寻址转发、传输层（TCP/UDP）负责端到端、应用层（HTTP/DNS）面向业务。"
            "理解一次请求怎么从 URL 变成页面，就串起了整条链路。"
        ),
        "diagram": "vein_network",
        "branches": [
            {"id": "net_layer", "name": "① 分层与一次请求的全貌", "short": "分层体系",
             "text": "OSI 七层是理论模型，TCP/IP 四层是工程实现；每层加头部封装，对端逐层解封装。",
             "children": [
                 {"name": "OSI 七层与 TCP/IP", "diagram": "net_layers", "text": "物理/链路/网络/传输/会话/表示/应用 vs 网际接口/网际/传输/应用。", "topics": ["q0413"]},
                 {"name": "从输入 URL 到页面", "text": "DNS→TCP→TLS→HTTP→服务端处理→渲染；每一跳都是独立考点。", "topics": ["q0424"]},
                 {"name": "DNS 解析过程", "text": "浏览器缓存→系统缓存→hosts→本地 DNS→根→顶级域→权威，递归/迭代结合。", "topics": ["q0407"]},
             ]},
            {"id": "net_tcp", "name": "② 传输层：TCP 为什么可靠", "short": "传输层",
             "text": "TCP 用序号、确认、重传、滑动窗口、拥塞控制把不可靠的 IP 变成可靠字节流；UDP 只发不管。",
             "children": [
                 {"name": "TCP 三次握手", "diagram": "tcp_handshake", "text": "SYN→SYN+ACK→ACK，确认双方收发能力都正常，顺带同步初始序号。", "topics": ["q0415"]},
                 {"name": "TCP 四次挥手", "text": "主动方 FIN→ACK→FIN→ACK；多一次是因为被动方可能还有数据要发。", "topics": ["q0418"]},
                 {"name": "TCP 可靠传输", "text": "序号+确认+超时重传+快速重传+滑动窗口，保证不丢不重不乱序。", "topics": ["q0417"]},
                 {"name": "TCP 与 UDP 区别", "text": "TCP 面向连接、可靠、有序、慢；UDP 无连接、不可靠、快，适合实时场景。", "topics": ["q0416"]},
                 {"name": "TIME_WAIT", "diagram": "time_wait", "text": "主动关闭方等待 2MSL，保证最后的 ACK 能到达、旧连接报文消散。", "topics": ["q0420"]},
                 {"name": "拥塞控制", "text": "慢启动→拥塞避免→快重传→快恢复；根据丢包/时延调整发送速率。", "topics": ["q0426"]},
                 {"name": "粘包拆包", "text": "TCP 是字节流没有消息边界，应用层要自己用定长/分隔符/长度字段拆。", "topics": ["q0427"]},
             ]},
            {"id": "net_http", "name": "③ 应用层：HTTP 与 HTTPS", "short": "应用层",
             "text": "HTTP 是无状态请求-响应协议；HTTPS 在中间加 TLS，用对称+非对称+证书解决窃听/篡改/冒充。",
             "children": [
                 {"name": "HTTP 1.0/1.1/2.0/3.0", "text": "1.0 每次新建连接；1.1 长连接+管道；2.0 多路复用+头部压缩；3.0 基于 QUIC。", "topics": ["q0409"]},
                 {"name": "HTTPS 与 TLS 握手", "diagram": "tls_handshake", "text": "非对称加密换对称密钥，证书验证身份；1-RTT / 0-RTT 是性能优化。", "topics": ["q0410"]},
                 {"name": "HTTP 状态码", "text": "1xx 信息、2xx 成功、3xx 重定向、4xx 客户端错、5xx 服务端错。", "topics": ["q0411"]},
                 {"name": "GET 与 POST", "text": "语义不同：GET 获取、POST 提交；参数位置、缓存、幂等性都有差异。", "topics": ["q0408"]},
                 {"name": "Cookie 与 Session", "text": "Cookie 存在客户端、Session 存在服务端；一个有状态一个无状态，配合使用。", "topics": ["q0406"]},
                 {"name": "WebSocket", "text": "HTTP 升级成全双工长连接，服务端可主动推；适合实时通信。", "topics": ["q0421"]},
             ]},
            {"id": "net_prog", "name": "④ 网络编程与性能", "short": "网络编程",
             "text": "socket 是网络编程的抽象入口；性能优化围绕减少拷贝、减少系统调用、复用连接。",
             "children": [
                 {"name": "Socket 编程流程", "text": "服务端 socket→bind→listen→accept；客户端 socket→connect→read/write。", "topics": ["q0414"]},
                 {"name": "TCP 性能优化", "text": "长连接复用、Nagle/延迟 ACK、滑动窗口调优、减少 RTT。", "topics": ["q0419"]},
                 {"name": "长连接与短连接", "text": "长连接省握手但占资源；短连接简单但慢；连接池是折中。", "topics": ["q0429"]},
                 {"name": "ICMP 与 ping", "text": "ping 用 ICMP 回显请求/应答测连通与 RTT；traceroute 用 TTL 过期。", "topics": ["q0412"]},
                 {"name": "抓包排查", "text": "tcpdump/wireshark 看三次握手、序列号、窗口、重传，定位网络问题。", "topics": ["q0425"]},
             ]},
        ],
    },
    # ============================================================ 4 数据库
    {
        "id": "database", "name": "数据系统", "tagline": "数据结构 + 算法 + 工程",
        "root": (
            "数据库的本质是在「查得快」和「写得对、存得省」之间取舍。底层是数据结构（B+ 树索引）、"
            "算法（事务、锁、日志）、工程（复制、分片、缓存）。MySQL 解决关系型事务，Redis 解决高性能缓存，"
            "消息队列解决异步解耦，它们共同构成数据系统的骨架。"
        ),
        "diagram": "vein_database",
        "branches": [
            {"id": "db_index", "name": "① 存储引擎与索引：B+ 树", "short": "索引",
             "text": "索引的本质是「用额外的有序结构换查询速度」；B+ 树矮胖、叶子链表相连，适合范围查询。",
             "children": [
                 {"name": "索引 B+ 树原理", "diagram": "bplus_tree", "text": "非叶子存键、叶子存数据并用链表相连；3~4 层就能支撑亿级数据。", "topics": ["q0077"]},
                 {"name": "InnoDB 与 MyISAM", "text": "InnoDB 聚簇索引、支持事务；MyISAM 非聚簇、表锁、不支持事务。", "topics": ["q0063"]},
                 {"name": "聚簇索引与非聚簇索引", "text": "聚簇叶子存整行，非聚簇叶子存主键、要回表。", "topics": ["q0079"]},
                 {"name": "覆盖索引", "text": "查询列都在索引里，不用回表，EXPLAIN 显示 Using index。", "topics": ["q0080"]},
                 {"name": "最左前缀", "text": "联合索引按最左列匹配，范围查询后的列用不上索引。", "topics": ["q0076"]},
                 {"name": "EXPLAIN 执行计划", "text": "看 type、key、rows、Extra；全表扫描、索引失效是慢查询常见原因。", "topics": ["q0062"]},
             ]},
            {"id": "db_tx", "name": "② 事务与锁：ACID 怎么落地", "short": "事务锁",
             "text": "事务靠 redo/undo/MVCC 实现 ACID；锁解决并发写冲突，隔离级别是一致性与性能的折中。",
             "children": [
                 {"name": "事务 ACID 实现", "text": "原子性靠 undo、持久性靠 redo、隔离性靠锁+MVCC、一致性是目标。", "topics": ["q0072"]},
                 {"name": "MVCC ReadView", "text": "每行有版本链，ReadView 决定能看到哪个版本，实现快照读。", "topics": ["q0064"]},
                 {"name": "隔离级别", "text": "读未提交/读已提交/可重复读/串行化；分别解决脏读/不可重复读/幻读。", "topics": ["q0082"]},
                 {"name": "锁机制：行锁/间隙锁/临键锁", "text": "InnoDB 行锁 + 间隙锁防幻读；临键锁=行锁+间隙锁。", "topics": ["q0081"]},
                 {"name": "redo log", "text": "WAL：先写日志再写数据页，崩溃后重放恢复已提交事务。", "topics": ["q0068"]},
             ]},
            {"id": "db_redis", "name": "③ Redis：内存数据库为什么快", "short": "Redis",
             "text": "快因为内存 + 单线程无锁 + IO 多路复用 + 高效数据结构；持久化与集群是可用性的代价。",
             "children": [
                 {"name": "Redis 为什么快", "text": "纯内存、单线程避免锁与上下文切换、epoll、跳表/哈希等结构。", "topics": ["q0087"]},
                 {"name": "数据结构与底层编码", "text": "String/Hash/List/Set/ZSet；小数据用 ziplist/listpack，大才转跳表/哈希。", "topics": ["q0097"]},
                 {"name": "持久化 RDB 与 AOF", "text": "RDB 是快照、恢复快但可能丢数据；AOF 记命令、更全但文件大。", "topics": ["q0096"]},
                 {"name": "主从复制与哨兵", "text": "主从异步复制；哨兵监控+自动故障转移，实现高可用。", "topics": ["q0089"]},
                 {"name": "Cluster 槽与迁移", "text": "16384 个槽分片，按需迁移；客户端按槽路由。", "topics": ["q0086"]},
                 {"name": "内存淘汰策略", "text": "内存满了按 LRU/LFU/随机等淘汰；noeviction 直接报错。", "topics": ["q0092"]},
             ]},
            {"id": "db_cache", "name": "④ 缓存与数据库的一致性", "short": "缓存一致",
             "text": "缓存是「空间换时间」，但和数据库两份数据会不一致；要先明确一致性要求再选策略。",
             "children": [
                 {"name": "缓存与数据库一致性", "text": "Cache Aside 最常用：读先缓存、写先库后删缓存；延迟双删/订阅 binlog 兜底。", "topics": ["q0099"]},
                 {"name": "缓存穿透", "text": "查不存在的数据直达 DB；用布隆过滤器或空值缓存挡掉。", "topics": ["q0100"]},
                 {"name": "缓存雪崩", "text": "大量 key 同时失效或 Redis 挂了；过期时间加随机、多级缓存、高可用。", "topics": ["q0101"]},
                 {"name": "布隆过滤器", "text": "位数组 + 多个哈希，判断「一定不存在 / 可能存在」，省内存。", "topics": ["q0095"]},
                 {"name": "分布式锁 SETNX 与看门狗", "diagram": "distributed_lock", "text": "SETNX 抢锁、过期时间防死锁；Redisson 看门狗续期。", "topics": ["q0093"]},
             ]},
            {"id": "db_mq", "name": "⑤ 消息队列：异步与解耦", "short": "消息队列",
             "text": "MQ 把「调用」变成「投递」，带来解耦、削峰、异步；代价是最终一致性和复杂度。",
             "children": [
                 {"name": "Kafka 架构与角色", "text": "Broker/Topic/Partition/Replica；消费者组各自维护 offset。", "topics": ["q0390"]},
                 {"name": "Kafka 高性能原因", "text": "顺序写、页缓存、零拷贝、批量压缩；分区并行。", "topics": ["q0391"]},
                 {"name": "消息不丢失三阶段", "text": "生产端确认、Broker 副本、消费端手动提交 offset，三段都要配。", "topics": ["q0398"]},
                 {"name": "消费者组与 Rebalance", "text": "组内分区分配；扩缩容触发 rebalance，期间会短暂停顿。", "topics": ["q0403"]},
                 {"name": "消息积压处理", "text": "扩容消费者/加分区、批量消费、降级非核心逻辑。", "topics": ["q0401"]},
                 {"name": "削峰填谷", "text": "把瞬时流量写进 MQ，消费端按自己的节奏处理。", "topics": ["q0396"]},
             ]},
            {"id": "db_scale", "name": "⑥ 扩展与分布式数据", "short": "扩展",
             "text": "单机到极限后，用复制换读、分片换写；一致性哈希让扩容只迁移少量数据。",
             "children": [
                 {"name": "主从复制原理与延迟", "text": "binlog→IO 线程→relay log→SQL 线程；延迟来自并行度不足。", "topics": ["q0071"]},
                 {"name": "分库分表与路由", "text": "水平拆分按 key 路由；带来跨库 join、分布式事务、全局 ID 问题。", "topics": ["q0073"]},
                 {"name": "一致性哈希与虚拟节点", "text": "环上找最近节点；虚拟节点解决数据倾斜，扩容只迁移一小段。", "topics": ["q0121"]},
                 {"name": "ES 倒排索引", "text": "词→文档列表，天然适合全文检索；与 B+ 树适用场景不同。", "topics": ["q0083"]},
             ]},
        ],
    },
    # ============================================================ 5 语言
    {
        "id": "language", "name": "语言与运行时", "tagline": "从源码到机器码的抽象机器",
        "root": (
            "一门语言 = 语法 + 对象模型 + 内存模型 + 并发模型 + 运行时。源码经编译/解释变成机器码，"
            "运行时负责内存分配、垃圾回收、线程调度。理解一门语言，就是理解它在这几件事上做了什么取舍："
            "C++ 把控制权交给程序员，Java/Go 用 GC 和调度器换安全与简单。"
        ),
        "diagram": "vein_language",
        "branches": [
            {"id": "lang_compile", "name": "① 编译与链接：源码如何变成可执行文件", "short": "编译链接",
             "text": "预处理→编译→汇编→链接；静态库打进可执行文件，动态库运行时加载。",
             "children": [
                 {"name": "编译链接四阶段", "text": "预处理/编译/汇编/链接；链接解决符号解析与重定位。", "topics": ["q0273"]},
                 {"name": "静态库与动态库", "text": "静态库体积大、独立；动态库共享、可热更新，但要处理依赖。", "topics": ["q0343"]},
                 {"name": "Makefile 与编译优化", "text": "make 按依赖增量编译；-O2/-O3、内联、LTO 是常见优化。", "topics": ["q0331"]},
                 {"name": "cmake 与 git 工程工具", "text": "cmake 生成构建脚本；git 管版本、分支、协作。", "topics": ["q0332"]},
             ]},
            {"id": "lang_mem", "name": "② 内存与对象：C++ 的硬核部分", "short": "内存对象",
             "text": "对象在栈还是堆、谁负责释放、怎么避免悬垂——C++ 用 RAII 和智能指针把生命周期绑到作用域。",
             "children": [
                 {"name": "内存管理分区", "text": "代码/全局/堆/栈；栈自动、堆手动，C++ 里 new 在堆。", "topics": ["q0254"]},
                 {"name": "栈与堆区别", "text": "栈快但小、自动；堆大、手动/智能指针管理。", "topics": ["q0270"]},
                 {"name": "智能指针 shared_ptr", "diagram": "smart_ptr", "text": "引用计数管理生命周期；循环引用要用 weak_ptr 打破。", "topics": ["q0267"]},
                 {"name": "右值与移动语义", "text": "移动构造/移动赋值把资源「偷」过来，避免深拷贝；std::move 只是转换。", "topics": ["q0258"]},
                 {"name": "内存对齐", "text": "按最大成员对齐，减少 CPU 访问次数。", "topics": ["q0252"]},
             ]},
            {"id": "lang_oop", "name": "③ 面向对象与多态", "short": "面向对象",
             "text": "多态靠虚函数表实现：每个对象带一个 vptr，指向类的虚表，调用时间接跳转。",
             "children": [
                 {"name": "虚函数与多态实现", "text": "编译器为每个多态类生成虚表，对象内嵌 vptr；运行时按 vptr 找函数。", "topics": ["q0274"]},
                 {"name": "析构函数虚必要性", "text": "基类指针删派生对象时，析构不虚会导致派生部分泄漏。", "topics": ["q0269"]},
                 {"name": "纯虚函数与抽象类", "text": "纯虚函数让类不能实例化，强制子类实现接口。", "topics": ["q0272"]},
                 {"name": "接口与抽象类", "text": "接口只定义契约，抽象类可带实现；用于解耦与多态。", "topics": ["q0312"]},
                 {"name": "构造函数能否虚函数", "text": "不能：构造时对象还没成型，vptr 未就绪。", "topics": ["q0268"]},
             ]},
            {"id": "lang_container", "name": "④ 容器与 STL", "short": "容器STL",
             "text": "容器是数据结构的工程封装：vector 连续快随机访问、list 快插入、哈希表 O(1) 查。",
             "children": [
                 {"name": "STL 容器底层", "diagram": "stl", "text": "序列容器 vector/list/deque，关联容器 map/set，无序容器哈希。", "topics": ["q0239"]},
                 {"name": "map 与 unordered_map", "text": "红黑树有序、O(log n)；哈希表无序、O(1) 但可能退化。", "topics": ["q0242"]},
                 {"name": "vector 扩容", "text": "容量不够时翻倍扩容、搬移元素、旧迭代器失效。", "topics": ["q0247"]},
                 {"name": "数组双指针", "text": "对撞指针/快慢指针，把 O(n²) 降到 O(n)。", "topics": ["q0266"]},
             ]},
            {"id": "lang_conc", "name": "⑤ 并发原语：各语言怎么封装锁", "short": "并发原语",
             "text": "语言在 OS 原语之上封装：synchronized/ReentrantLock（Java）、channel（Go）、mutex（C++）。",
             "children": [
                 {"name": "GMP 调度模型", "diagram": "gmp", "text": "G 协程、M 线程、P 处理器；P 本地队列减少锁竞争。", "topics": ["q0276"]},
                 {"name": "channel 底层与原理", "text": "有缓冲/无缓冲 channel 底层是环形队列 + 发送等待队列。", "topics": ["q0277"]},
                 {"name": "AQS 原理", "text": "抽象队列同步器：state + CLH 队列，ReentrantLock/Semaphore 都基于它。", "topics": ["q0288"]},
                 {"name": "synchronized 底层", "text": "MonitorEnter/MonitorExit，锁升级：无锁→偏向→轻量→重量。", "topics": ["q0306"]},
                 {"name": "volatile 原理", "text": "保证可见性与有序性（内存屏障），不保证原子性。", "topics": ["q0307"]},
                 {"name": "JMM happens-before", "text": "定义多线程间的可见性规则，是判断并发bug的理论依据。", "topics": ["q0294"]},
             ]},
            {"id": "lang_gc", "name": "⑥ 垃圾回收", "short": "GC",
             "text": "GC 用可达性分析找垃圾：标记-清除/复制/整理；分代假说让大部分对象朝生夕死。",
             "children": [
                 {"name": "垃圾收集器 G1/CMS/ZGC", "text": "CMS 重并发标记清除；G1 分区可预测停顿；ZGC 着色指针低延迟。", "topics": ["q0310"]},
                 {"name": "GC 三色标记与写屏障", "text": "白/灰/黑标记可达对象；写屏障保证并发标记不漏标。", "topics": ["q0275"]},
                 {"name": "Python 垃圾回收", "text": "引用计数为主、分代回收处理循环引用。", "topics": ["q0323"]},
             ]},
            {"id": "lang_frame", "name": "⑦ 框架：Spring 与线程池", "short": "框架",
             "text": "框架把设计模式和运行时能力封装成可复用骨架；IOC/AOP/事务是 Spring 的核心。",
             "children": [
                 {"name": "Spring IOC", "text": "把对象创建与依赖交给容器，解耦组件。", "topics": ["q0301"]},
                 {"name": "SpringBoot 自动装配", "text": "约定优于配置，按 classpath 自动装配 Bean。", "topics": ["q0302"]},
                 {"name": "Spring 事务传播与失效", "text": "REQUIRED/REQUIRES_NEW 等传播行为；自调用、非 public 会失效。", "topics": ["q0303"]},
                 {"name": "动态代理 JDK 与 CGLIB", "text": "JDK 代理接口、CGLIB 代理类；AOP 的底层。", "topics": ["q0309"]},
                 {"name": "线程池 7 参数与执行流程", "text": "核心数/最大数/队列/拒绝策略；先核心、再队列、再扩容、最后拒绝。", "topics": ["q0313", "q0314"]},
             ]},
        ],
    },
    # ============================================================ 6 ML/DL
    {
        "id": "mldl", "name": "机器学习与深度学习", "tagline": "用损失函数拟合数据",
        "root": (
            "机器学习的本质是「用损失函数衡量预测与真实的差距，再用优化器把差距缩小」。"
            "深度学习是它的层次化版本：多层非线性变换 + 反向传播 + 大规模数据/算力。"
            "训练 = 前向算 loss + 反向求梯度 + 优化器更新；推理 = 只前向。所有模型、正则、优化器都是围绕这条链。"
        ),
        "diagram": "vein_mldl",
        "branches": [
            {"id": "ml_math", "name": "① 数学基础：梯度、概率与矩阵", "short": "数学",
             "text": "优化靠梯度，建模靠概率，表示靠矩阵；数值稳定性决定训练会不会崩。",
             "children": [
                 {"name": "概率基础与贝叶斯", "diagram": "bayes", "text": "条件概率、全概率、贝叶斯定理；后验 = 似然 × 先验。", "topics": ["q0357"]},
                 {"name": "信息熵与 KL 散度", "text": "熵度量不确定性；KL 度量两个分布的差异，交叉熵是它的特例。", "topics": ["q0346"]},
                 {"name": "期望方差协方差", "text": "期望是均值、方差是离散度、协方差是相关程度。", "topics": ["q0354"]},
                 {"name": "梯度与方向导数", "text": "梯度指向上升最快方向，优化沿负梯度走。", "topics": ["q0356"]},
                 {"name": "范数与正则化", "text": "L1 稀疏、L2 平滑；范数是「长度」，正则约束模型复杂度。", "topics": ["q0360"]},
                 {"name": "矩阵与特征值 SVD", "text": "特征值反映变换的主方向；SVD 可分解任意矩阵，用于降维。", "topics": ["q0359"]},
             ]},
            {"id": "ml_opt", "name": "② 损失与优化：训练的主引擎", "short": "损失优化",
             "text": "优化器决定怎么走：SGD 最朴素，Momentum 加速，Adam 自适应学习率；学习率决定步子大小。",
             "children": [
                 {"name": "损失函数设计", "diagram": "loss", "text": "回归用 MSE、分类用交叉熵；损失要可微且与目标一致。", "topics": ["q0158"]},
                 {"name": "梯度下降与变体", "diagram": "optim", "text": "SGD→Momentum→Adam→AdamW；自适应学习率 + 权重衰减解耦。", "topics": ["q0163"]},
                 {"name": "学习率策略", "text": "warmup 防早期震荡，退火让后期收敛更细。", "topics": ["q0153"]},
                 {"name": "梯度消失与爆炸及解决", "diagram": "grad", "text": "链式相乘导致梯度指数级变化；用残差/归一化/裁剪/门控缓解。", "topics": ["q0164"]},
                 {"name": "梯度裁剪与累积", "text": "裁剪防爆炸；累积用小 batch 模拟大 batch。", "topics": ["q0166", "q0165"]},
             ]},
            {"id": "ml_classic", "name": "③ 经典机器学习", "short": "经典ML",
             "text": "树模型、线性模型、聚类是深度学习之前的的主力；评估指标和偏差方差是通用语言。",
             "children": [
                 {"name": "评估指标", "text": "AUC 看排序、F1 看精确召回平衡、P/R 曲线看阈值取舍。", "topics": ["q0385"]},
                 {"name": "XGBoost 原理与正则", "text": "二阶展开 + 正则项 + 列采样，梯度提升树。", "topics": ["q0369"]},
                 {"name": "随机森林与 GBDT 区别", "text": "Bagging 并行降方差、Boosting 串行降偏差。", "topics": ["q0388"]},
                 {"name": "L1 与 L2 正则", "text": "L1 产生稀疏、L2 让权重平滑；几何上是菱形 vs 圆形约束。", "topics": ["q0364"]},
                 {"name": "偏差与方差", "text": "欠拟合=高偏差、过拟合=高方差；模型复杂度是跷跷板。", "topics": ["q0371"]},
                 {"name": "特征工程与分箱", "text": "特征决定上限、模型逼近上限；分箱把连续特征离散化。", "topics": ["q0381"]},
             ]},
            {"id": "dl_base", "name": "④ 深度网络基础", "short": "网络基础",
             "text": "反向传播是链式法则；归一化、Dropout、残差是让深网络能训起来的三件套。",
             "children": [
                 {"name": "反向传播推导", "text": "从 loss 出发沿计算图反向传梯度，链式法则逐层相乘。", "topics": ["q0173"]},
                 {"name": "BatchNorm 原理与训练推理差异", "text": "训练按 batch 统计、推理用滑动均值方差；缩放平移保留表达力。", "topics": ["q0139"]},
                 {"name": "LayerNorm 与 GroupNorm", "text": "按样本归一化，不受 batch 影响，Transformer 用它。", "topics": ["q0143"]},
                 {"name": "Dropout 原理与缩放", "text": "训练随机失活防过拟合，推理要乘保留概率（或反向 Dropout）。", "topics": ["q0142"]},
                 {"name": "残差连接作用", "text": "让梯度有「高速公路」，使百层网络可训练。", "topics": ["q0168"]},
                 {"name": "激活函数对比", "text": "Sigmoid 易饱和、ReLU 简单但有死区、GELU/Swish 更平滑。", "topics": ["q0171"]},
             ]},
            {"id": "dl_struct", "name": "⑤ 典型结构：从 CNN 到 ViT", "short": "典型结构",
             "text": "结构决定归纳偏置：CNN 假设局部相关、RNN 假设时序、ViT 把图像切块当序列。",
             "children": [
                 {"name": "CNN 卷积与感受野", "text": "卷积核共享权重、局部连接；层数越深感受野越大。", "topics": ["q0140"]},
                 {"name": "RNN/LSTM/GRU 与消失", "text": "门控机制控制信息留存，缓解长程依赖中的梯度消失。", "topics": ["q0146"]},
                 {"name": "常见骨干网络演进", "text": "LeNet→AlexNet→VGG→ResNet→MobileNet，深度/残差/轻量三条线。", "topics": ["q0155"]},
                 {"name": "ViT 结构 patch 与 CLS", "text": "图像切成 patch 当 token，CLS 汇聚全局信息，位置编码保留空间。", "topics": ["q0048"]},
                 {"name": "目标检测两阶段与一阶段", "text": "R-CNN 系列先提候选再分类，YOLO 一次出结果，精度 vs 速度。", "topics": ["q0058"]},
                 {"name": "分割与 U-Net/Mask R-CNN", "text": "语义分割逐像素分类，实例分割再区分个体；U 型结构融合多尺度。", "topics": ["q0050"]},
             ]},
            {"id": "dl_eng", "name": "⑥ 训练工程：大模型怎么训得动", "short": "训练工程",
             "text": "数据并行复制模型、模型并行拆分模型、混合精度省显存、ZeRO 分片优化器状态。",
             "children": [
                 {"name": "分布式训练数据并行 DDP", "diagram": "ddp", "text": "每卡一份完整模型、不同数据，反向后 AllReduce 同步梯度。", "topics": ["q0149"]},
                 {"name": "模型并行 TP/PP", "diagram": "tp_pp", "text": "TP 机内切层通信大、PP 机间切层有气泡；常叠加使用。", "topics": ["q0167"]},
                 {"name": "混合精度训练", "text": "FP16 计算、FP32 累加，配 loss scaling 防下溢。", "topics": ["q0170"]},
                 {"name": "ZeRO", "text": "把优化器状态/梯度/参数分片到多卡，省显存换通信。", "topics": ["q0147"]},
                 {"name": "显存估算", "text": "权重 + 梯度 + 优化器状态 + 激活，训练显存远大于推理。", "topics": ["q0162"]},
                 {"name": "训练稳定性排查", "text": "看 loss 曲线、梯度范数、学习率、数据质量，定位是发散还是震荡。", "topics": ["q0176"]},
             ]},
        ],
    },
    # ============================================================ 7 推理（样板）
    {
        "id": "infer",
        "name": "大模型推理",
        "tagline": "把训练好的模型，变成低延迟、高吞吐的生成服务",
        "root": (
            "大模型推理的本质，是在「带宽 / 算力 / 显存」的三角约束下，把 Transformer 的逐 token "
            "自回归生成做得又快又省。每吐一个 token，就要做一次完整前向；快不快、省不省，被三个物理量卡死："
            "显存带宽（读权重和 KV 的速度）、算力（MatMul 的 FLOPs）、显存容量（能同时装下多少请求的 KV）。"
            "理解推理只需抓三件事：推理在算什么（注意力与自回归）、为什么贵（KV Cache 与显存）、"
            "怎么省（系统层 / 数值层 / 算子层三层优化）。"
        ),
        "diagram": "vein_infer",
        "branches": [
            {
                "id": "infer_compute",
                "name": "① 推理在算什么：从 Transformer 到自回归",
                "short": "推理本质",
                "text": (
                    "Decoder-only 模型逐 token 自回归：生成第 t 个 token 时，新 token 的 Q 要和前面 "
                    "1~t-1 所有 token 的 K/V 做注意力。所以推理不是一次性算完，而是「前向一次 → 追加一个 "
                    "token → 再前向」的循环。抓住这个循环，就抓住了后面所有优化在优化什么。"
                ),
                "children": [
                    {"name": "Transformer 结构", "diagram": "transformer", "text": (
                        "Embedding + 位置编码 → N × [LN→注意力→残差 → LN→FFN→残差] → LN → LM Head。"
                        "注意力负责 token 间混合，FFN 存知识。"
                    ), "topics": ["q0443"]},
                    {"name": "自注意力计算与复杂度", "diagram": "attention", "text": (
                        "QKᵀ/√d → softmax → ×V；序列长度 n 的注意力是 O(n²)，是长上下文的主要成本。"
                        "每个新 token 都要和全部历史 K/V 算一次。"
                    ), "topics": ["q0459", "q0174"]},
                    {"name": "解码策略", "diagram": "decode", "text": (
                        "greedy / beam / 采样 / top-k / nucleus：决定生成质量与多样性，也影响重复与长尾。"
                    ), "topics": ["q0461"]},
                ],
            },
            {
                "id": "infer_phase",
                "name": "② 两阶段：prefill 与 decode 的瓶颈不同",
                "short": "两阶段",
                "text": (
                    "prefill 一次处理整个 prompt，MatMul 规模大、算术强度高（FLOPs/Bytes 高）→ 算力受限"
                    "（compute-bound）；decode 一次只算一个新 token，却要把它和「权重 + 全部历史 KV」做运算，"
                    "搬得多、算得少 → 带宽受限（memory-bound）。同一个模型两个阶段瓶颈完全不同，"
                    "所以优化手段要分开：prefill 提算力利用率，decode 提带宽利用率和并发。"
                ),
                "children": [
                    {"name": "Kernel 优化与 CUDA 基础", "text": (
                        "Grid→Block→Thread；合并访存、shared memory 复用、算子融合、CUDA Graph。"
                        "decode 是带宽受限，所以访存优化比算力优化更关键。"
                    ), "topics": ["q0493"]},
                    {"name": "推理吞吐优化总览", "diagram": "inference_opt", "text": (
                        "四层：算子层（FlashAttention/融合/CUDA Graph）、结构层（GQA/MLA/MoE/滑窗）、"
                        "系统层（KV 分页/连续批/prefix 缓存/PD 分离/投机解码）、数值层（量化）。"
                    ), "topics": ["q0501"]},
                    {"name": "吞吐与时延与 P99", "text": (
                        "吞吐看 tokens/s，时延看分布（P50 体感、P99 长尾）；报数字必须成对。"
                        "扩容救不了 P99 长尾，要定位具体原因。"
                    ), "topics": ["q0499"]},
                ],
            },
            {
                "id": "infer_kv",
                "name": "③ KV Cache：把「重算前缀」变成「追加」",
                "short": "KV Cache",
                "text": (
                    "自回归每生成一个 token，都要用到前面所有 token 的 K 和 V。若不做缓存，第 t 步要把前 "
                    "t-1 个 token 重新投影一遍，总计算量 O(n²)。KV Cache 把每层每 token 的 K/V 存下来，"
                    "第 t 步只算新 token 的 K/V 再追加，解码变成 O(n)。代价是显存："
                    "KV Cache 大小 = 2 × 层数 × KV 头数 × head_dim × 序列长度 × batch。"
                    "长上下文时它比权重还大，是长文本推理的第一瓶颈。"
                ),
                "diagram": "vein_kv",
                "children": [
                    {"name": "为什么缓存 K/V 而不是 Q", "text": (
                        "Q 是当前 token 的，算完这一步就扔；K/V 会被未来所有 token 反复使用，"
                        "所以缓存 K/V 才能把「重算前缀」变成「追加」。"
                    ), "topics": ["q0441"]},
                    {"name": "KV Cache 原理与优化", "text": (
                        "缓存历史 K/V；PagedAttention 按块分页消除显存碎片（浪费从 60%+ 降到 4% 内）；"
                        "prefix/Radix 缓存让多请求共享相同前缀的 KV 块；KV 量化（FP8/INT8）压低占用。"
                    ), "topics": ["q0439", "q0492"]},
                    {"name": "省 KV 头：MHA → MQA → GQA → MLA", "diagram": "vein_gqa", "text": (
                        "MHA：每个 Q 头配一组 K/V，KV 头数 = Q 头数，最费显存。"
                        "MQA：所有 Q 头共享一组 K/V，最省但质量掉。"
                        "GQA：把 Q 头分成 g 组、每组共享一组 K/V，省显存与质量的折中，LLaMA/Qwen 主流。"
                        "MLA：把 KV 压成低秩隐向量再解压，更省但实现复杂（DeepSeek）。"
                    ), "topics": ["q0452", "q0439"]},
                    {"name": "显存估算", "text": (
                        "显存 = 权重 + KV Cache + 激活。例：70B（80 层、GQA 8 个 KV 头、head_dim 128）"
                        "在 32K 上下文、bs=1 时 KV Cache 约 10.7GB。"
                    ), "topics": ["q0509", "q0162"]},
                    {"name": "FlashAttention 与 PagedAttention", "text": (
                        "FlashAttention：分块 + online softmax，不物化 n×n 矩阵，省显存提吞吐（不减参数）。"
                        "PagedAttention：把 KV Cache 按块分页管理，像操作系统虚拟内存一样消除碎片。"
                    ), "topics": ["q0437", "q0436"]},
                ],
            },
            {
                "id": "infer_sys",
                "name": "④ 系统层：让 GPU 不空转",
                "short": "系统层",
                "text": (
                    "decode 带宽受限，单请求再快也填不满 GPU。提高吞吐的核心是提高并发：连续批处理让请求"
                    "完成即出队、新请求随时插入；投机解码用小模型草稿一次验证多个 token；TP/PP/DP 把模型"
                    "拆到多卡；PD 分离让 prefill 和 decode 各用合适的实例池。"
                ),
                "children": [
                    {"name": "连续批处理 continuous batching", "text": (
                        "请求完成即出队、新请求随时插入批，把 GPU 空泡填满，吞吐可提升数倍；"
                        "代价是延迟抖动与调度复杂度。"
                    ), "topics": ["q0519", "q0505"]},
                    {"name": "投机解码", "text": (
                        "小模型/草稿树生成候选，大模型一次前向并行验证；加速比取决于接受率，"
                        "适合低延迟单请求，高并发时收益下降。"
                    ), "topics": ["q0505"]},
                    {"name": "并行化 TP / PP / DP", "text": (
                        "TP 机内切层（通信大）、PP 机间切层（有气泡）、DP 复制（扩吞吐）；"
                        "实践是 3D 并行：机内 TP + 机间 PP + 叠加 DP。"
                    ), "topics": ["q0167", "q0500", "q0152"]},
                    {"name": "推理框架选型", "text": (
                        "vLLM（PagedAttention 生态）、TensorRT-LLM（NVIDIA 极致性能）、"
                        "SGLang（结构化生成/RadixAttention）；选型看卡型、模型、并发与生态。"
                    ), "topics": ["q0506", "q0457"]},
                ],
            },
            {
                "id": "infer_num",
                "name": "⑤ 数值层：量化与算子",
                "short": "数值层",
                "text": (
                    "带宽受限的场景，把数据变窄就能直接提速。量化把权重/激活/KV 从 FP16 压到 "
                    "INT8/INT4/FP8，读得更快、显存更省，代价是精度损失（GPTQ/AWQ 做权重补偿）。"
                    "算子层把多个小 kernel 融合、用 CUDA Graph 减少 launch 开销。"
                ),
                "children": [
                    {"name": "量化", "diagram": "quant", "text": (
                        "权重量化 W4/W8、激活 W8A8、KV 量化、FP8；GPTQ/AWQ 用校准/补偿减轻掉点。"
                        "decode 带宽受限，量化对吞吐的提升最直接。"
                    ), "topics": ["q0520", "q0462", "q0521"]},
                    {"name": "算子融合与 CUDA Graph", "text": (
                        "减少中间张量写回 HBM 与 kernel launch 开销；CUDA Graph 把一段 kernel 录制成图一次提交。"
                    ), "topics": ["q0493"]},
                    {"name": "混合精度", "text": (
                        "FP16 / BF16 / FP8 的数值范围与精度权衡；训练用 BF16 更稳，推理可下探 FP8。"
                    ), "topics": ["q0170", "q0434"]},
                ],
            },
            {
                "id": "infer_eng",
                "name": "⑥ 工程与观测：先定位再优化",
                "short": "工程观测",
                "text": (
                    "优化前先量化：是 CPU 还是 GPU 瓶颈？是算力受限还是带宽受限？P99 长尾来自哪？"
                    "用 Nsight / 火焰图找到热点，一次只改一处，留对照组。没有度量的优化是猜测。"
                ),
                "children": [
                    {"name": "CPU/GPU 利用率分析", "text": (
                        "us/sy/wa、load、SM 占用率、DRAM/L2 吞吐；区分是卡在 CPU 调度还是 GPU 算力/带宽。"
                    ), "topics": ["q0491"]},
                    {"name": "火焰图与 profiling", "text": (
                        "Nsight Compute 看 occupancy、DRAM 吞吐、shared memory bank conflict、寄存器压力。"
                    ), "topics": ["q0514"]},
                    {"name": "算力与 MFU 估算", "text": (
                        "MFU = 实际 FLOPs / 硬件峰值 FLOPs，衡量算力利用率；大模型推理 MFU 常见只有 30%~50%。"
                    ), "topics": ["q0515"]},
                    {"name": "服务性能优化思路", "diagram": "perf_opt", "text": (
                        "先看全局还是局部、确认变更点，再查资源层、运行时、依赖、代码；一次只改一处，留对照组。"
                    ), "topics": ["q0511"]},
                ],
            },
        ],
    },
    # ============================================================ 8 大模型应用
    {
        "id": "llm_app", "name": "大模型训练与应用", "tagline": "对齐、检索、智能体与落地",
        "root": (
            "大模型的能力 = 预训练（学知识与语言）+ 对齐（学人类偏好）。预训练用海量语料做 next-token 预测，"
            "对齐用 SFT/RLHF/DPO 把「能说」变成「说得好」。应用层则给模型接上外部知识（RAG）和工具（Agent），"
            "并解决评测、成本、落地等问题。搜广推是推荐/广告场景的模型化延伸。"
        ),
        "diagram": "vein_llm_app",
        "branches": [
            {"id": "llm_pre", "name": "① Transformer 与预训练", "short": "预训练",
             "text": "预训练的本质是自监督：遮住下一个词让模型预测。数据、tokenizer、并行策略决定上限。",
             "children": [
                 {"name": "Transformer 结构详解", "text": "Embedding+位置编码 → N×[LN→注意力→残差→LN→FFN→残差] → LN → LM Head。", "topics": ["q0443"]},
                 {"name": "GPT 系列演进", "text": "GPT-1/2/3→ChatGPT：规模 + 数据 + RLHF 三条线一起涨。", "topics": ["q0438"]},
                 {"name": "BERT 与 GPT 对比", "text": "BERT 双向 Encoder 做理解，GPT 单向 Decoder 做生成。", "topics": ["q0432", "q0433"]},
                 {"name": "位置编码", "text": "绝对/相对/RoPE/ALiBi；RoPE 通过旋转把相对位置编进注意力。", "topics": ["q0447"]},
                 {"name": "分词与 BPE", "text": "BPE/WordPiece 在词与字符之间取平衡，词表大小影响 embedding 与序列长度。", "topics": ["q0448", "q0547"]},
                 {"name": "预训练流程与目标", "text": "语料清洗→tokenizer→next-token 预测；Scaling Law 描述 loss 与规模的关系。", "topics": ["q0562", "q0543", "q0551"]},
             ]},
            {"id": "llm_align", "name": "② 训练与对齐：把「能说」变成「说得好」", "short": "训练对齐",
             "text": "SFT 学格式、RLHF/DPO 学偏好；微调用 LoRA 省显存，蒸馏把小模型学大模型。",
             "children": [
                 {"name": "SFT 流程与数据构造", "text": "指令-回答对，重在质量与多样性，而非数量。", "topics": ["q0533"]},
                 {"name": "RLHF 三阶段流程", "text": "SFT→训练奖励模型→PPO 强化，让模型输出符合人类偏好。", "topics": ["q0529"]},
                 {"name": "PPO 原理与四个模型", "text": "策略/价值/奖励/参考四个模型；clip + KL 约束防跑偏。", "topics": ["q0527"]},
                 {"name": "DPO 原理与推导", "text": "把 RLHF 化成一个分类损失，跳过奖励模型和采样，更稳定。", "topics": ["q0523"]},
                 {"name": "LoRA 原理与超参", "text": "冻结原权重，旁路低秩矩阵 A×B；rank/alpha/target 决定效果与成本。", "topics": ["q0526"]},
                 {"name": "全参微调 vs LoRA 选型", "text": "全参效果好但贵；LoRA 便宜、可插拔，适合资源有限。", "topics": ["q0535"]},
                 {"name": "蒸馏与 ReST", "text": "用大模型输出训练小模型，兼顾质量与成本。", "topics": ["q0540", "q0460"]},
             ]},
            {"id": "llm_rag", "name": "③ RAG：让模型用上外部知识", "short": "RAG",
             "text": "检索增强生成：离线切片向量化，在线检索+重排+生成并引用；解决知识更新与溯源。",
             "children": [
                 {"name": "RAG 流程与优化", "diagram": "rag_flow", "text": "解析→切片→向量化→检索→重排→生成；切片策略与重排决定上限。", "topics": ["q0442"]},
                 {"name": "向量数据库与索引", "text": "HNSW/IVF 做近似最近邻；召回率与延迟的权衡。", "topics": ["q0451"]},
                 {"name": "双塔与交叉编码器选型", "text": "双塔离线算向量、快但粗；交叉编码器在线精排、准但慢。", "topics": ["q0450"]},
                 {"name": "上下文长度扩展", "text": "位置插值、RoPE 缩放、长文本训练，让模型看得更长。", "topics": ["q0445", "q0561"]},
                 {"name": "长文本处理", "text": "长文档摘要、分块、MapReduce，绕开上下文限制。", "topics": ["q0463"]},
             ]},
            {"id": "llm_agent", "name": "④ Agent：让模型使用工具与记忆", "short": "Agent",
             "text": "Agent = 模型 + 规划 + 工具 + 记忆；ReAct 把推理和行动交替，MCP 统一工具接入。",
             "children": [
                 {"name": "Agent 架构", "diagram": "agent", "text": "ReAct（推理+行动交替）/Plan-and-Execute（先规划再执行）。", "topics": ["q0005"]},
                 {"name": "Agent 记忆", "diagram": "agent_memory", "text": "短期记忆靠上下文，长期记忆靠向量库与摘要。", "topics": ["q0008"]},
                 {"name": "工具调用与 function calling", "diagram": "function_call", "text": "模型输出结构化调用，系统执行后回填结果。", "topics": ["q0025"]},
                 {"name": "多 Agent 协作与冲突", "diagram": "multi_agent", "text": "角色分工、消息传递、冲突仲裁；复杂度随 agent 数上升。", "topics": ["q0021"]},
                 {"name": "MCP 协议与实现", "diagram": "mcp", "text": "标准化工具/资源的接入协议，让模型即插即用外部能力。", "topics": ["q0010"]},
                 {"name": "上下文工程", "diagram": "context_eng", "text": "把有限上下文分配给最相关的信息，是 Agent 效果的关键。", "topics": ["q0018"]},
             ]},
            {"id": "llm_eval", "name": "⑤ 评测与落地", "short": "评测落地",
             "text": "评测决定迭代方向；落地要平衡成本、延迟与稳定性，路由和降级是常用手段。",
             "children": [
                 {"name": "大模型评测基准与自动评测", "diagram": "eval_gray", "text": "MMLU/HumanEval 等基准 + LLM-as-judge；要防数据泄漏。", "topics": ["q0454"]},
                 {"name": "幻觉成因与缓解", "diagram": "hallucination", "text": "知识缺失/概率采样/对齐过度；用 RAG、引用、拒答缓解。", "topics": ["q0455"]},
                 {"name": "解码策略", "diagram": "decode", "text": "greedy/beam/采样/top-k/nucleus，影响质量、多样性与长尾。", "topics": ["q0461"]},
                 {"name": "提示工程与 CoT", "text": "Few-shot、思维链、角色设定，低成本提升效果。", "topics": ["q0458"]},
                 {"name": "成本与延迟优化", "text": "模型路由、缓存、批处理、量化，压低单位成本。", "topics": ["q0027"]},
                 {"name": "模型路由与降级", "diagram": "model_route", "text": "按任务难度分流到不同模型；主模型不可用时降级备用。", "topics": ["q0030"]},
             ]},
            {"id": "llm_rec", "name": "⑥ 搜广推：推荐与广告", "short": "搜广推",
             "text": "推荐链路 = 召回→粗排→精排→重排；核心是「从海量候选里排序出用户想要的」。",
             "children": [
                 {"name": "推荐系统整体链路", "text": "召回（多路）→粗排→精排→重排，逐层缩小候选、提升精度。", "topics": ["q0583"]},
                 {"name": "召回索引与 ANN", "text": "双塔向量化 + 近似最近邻，从百万候选里快速捞几千。", "topics": ["q0576", "q0574"]},
                 {"name": "双塔模型结构与负采样", "text": "用户塔/物品塔独立编码；负采样决定对比学习质量。", "topics": ["q0575"]},
                 {"name": "多目标建模", "text": "MMOE/PLE/ESMM 同时优化点击、转化等多个目标。", "topics": ["q0578"]},
                 {"name": "精排模型演进", "text": "Wide&Deep→DeepFM→DCN→xDeepFM，核心是自动特征交叉。", "topics": ["q0592"]},
                 {"name": "用户序列建模", "text": "DIN/DIEN/SIM 用注意力从行为序列里抓兴趣。", "topics": ["q0590"]},
                 {"name": "重排", "text": "在精排之上考虑多样性、新鲜度、业务规则，做列表级优化。", "topics": ["q0597"]},
                 {"name": "评估指标 GAUC/NDCG", "text": "GAUC 按用户聚合 AUC，NDCG 看排序质量，Recall@K 看召回。", "topics": ["q0595"]},
                 {"name": "广告竞价 GSP/oCPX", "text": "GSP 按下一名出价扣费；oCPX 按转化目标智能出价。", "topics": ["q0581"]},
             ]},
        ],
    },
]
