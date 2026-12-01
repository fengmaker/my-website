---
tags:
  - 竞赛训练
  - 组合优化
---

# E｜工程优化与实验

> 整理自 CACC 专题训练的本地资料。

核验日期：2026-11-06。面向 2026-12-06 第三届区域赛，也兼顾运筹优化求职。你已有 VRPTW 尝试和精确算法背景，正在学 AHC；这些经验可用于约束维护、启发式比较与实验记录。CACC 工程题仍有自己的核心难点：事件回调、未来任务不可见、checkpoint 数量隐藏，以及抢占造成的进度损失。下列 LC/CF 题只练局部机制，**没有一题与 CACC 完整同构**。

## 原题规格与边界

第二届区域工程题是 AI 算力中心在线任务调度。题面见官方第二届区域工程题 PDF（本地原件 `01_官方资料/真题/第二届_2025-2026/第二届CACC区域赛工程优化题——AI算力中心任务调度问题.pdf`），官网入口见[CCF/CACC 竞赛资料](https://cacc.ccf.org.cn/#/jszl)。目标是最小化

\[
\sum_i \frac{W_i T_i}{t_i c_i},
\]

其中 (W_i) 是任务重要性，(T_i) 是任务从到达到完成的时间，(t_i) 是相邻 checkpoint 的间隔，(c_i) 是 checkpoint 数。需要同时满足进程数、GPU 总数、共享内存总量限制。`Init` 提供系统容量；`Event` 在 checkpoint、完成、新任务到达、预约调度事件发生时调用。checkpoint 总数及未来到达任务对策略不可见。抢占不花时间，但会丢弃上次 checkpoint 后的工作。调用 `Schedule` 必须保证任务、进程和资源状态合法；`Appoint` 的时间不得早于当前时间，违规得 0 分。

工程题有 20 个测试点、每点 15 分、共 300 分。PDF 给出的单点分为 `15 × min(0.95 × std_perf / your_perf, 1)`，C++ 每点 8 秒、1 GB，进程数不超过 1000，任务数约 500 至 10000；降低目标值才是改进。评分、接口与工作量都说明“先稳定合法，再谈启发式”更适合作为训练顺序。

**runner 获取边界：** PDF 说明官方下发包含 C++ `main.cpp` 交互工具、选手实现的 `solution.cpp` 和 10 组调试数据（5 组真实日志分布、5 组理想分布）。截至本次在工作区检索，尚未找到 `TaskSchedule_cpp` 包、runner 或这 10 组调试数据；已找到的 `Intro/main.cpp` 是另一道 AHC 练习代码。PDF 本身给了规则和接口，但不能据此宣称已具备完整可编译、可评分的训练环境。拿到官方包后再做端到端验收；没拿到时，可按下列规格练纯决策逻辑和离线实验记录，但结果只能标为自建练习。

## 里程碑

建议 C++17 写最终策略和关键状态逻辑；Python 可选，用于整理 runner 输出、分组汇总与画对比图。这里是建议，不预设你的语言熟练度，也不要求把整个仿真器重写一遍。

| 阶段 | 独立训练规格 | 验收目标 |
|---|---|---|
| 1. 合法事件处理 | 阅读接口后，用纸面事件轨迹或手工列出的 callback 快照练状态更新；实现纯函数级的资源可行性检查和动作合法性检查。至少覆盖任务已运行、进程号越界、GPU/内存不足、同一时刻多事件、预约时间早于当前时刻、资源释放后可启动等情况。先把这些小练习做对，有余力再扩展自建模拟器。 | 每个快照能解释先更新哪些状态、再考虑哪些动作；检查器拒绝所有非法动作。若 runner 尚未取得，此验收仅证明局部逻辑自洽，不代表通过官方环境。 |
| 2. 可复现 baseline | 在官方 `solution.cpp` 接口可用时实现无抢占 FCFS：只从已到达任务中选择，按到达顺序遍历可行任务，填充空闲进程；并列按任务号和进程号固定打破。若暂时无 runner，只在少量手工快照上演练同一选择规则，不造一个冒充官方的完整仿真器。 | 官方调试集上（取得包后）零非法动作、可重复得到相同结果；保存每点 objective、运行时间和内存。当前无 runner 时只记局部动作序列，不写“官方得分”。 |
| 3. 对照与消融 | 固定同一批实例，baseline 每次只改一个因素：重要性优先、单位资源需求/已知 checkpoint 间隔的优先级、资源碎片惩罚、或限制抢占。每次保存配置、提交版本、逐点结果；以实例为配对比较，不只看总分。 | 有 baseline 与至少 3 个单因素变体；报告平均/中位 objective、逐点胜负、非法调用数、资源利用率和抢占后重做的 checkpoint 进度。无法复现的提升不采纳。 |
| 4. 线上未知信息与抢占 | 策略只读已到达任务及当前事件状态，禁止使用未来请求或真实 checkpoint 总数。先比较“永不抢占”和“仅在估计收益超过丢失工作时抢占”；按 `per_checkpoint_time` 估算已损失进度，并记录估计误差。可另试预约事件，但先验证不会重复预约当前时刻造成无效循环。 | 以官方 debug sets 做训练/留出划分（包可用后）；新增策略需在留出组改善加权目标且无非法动作，避免只贴合训练组。没有 hidden judge 时明确记录“未知集泛化未验证”。 |
| 5. 比赛封版 | 只保留已复现的策略，检查所有事件类型和资源边界；记录编译选项、耗时、最后一次有效版本和回退版本。 | 官方 runner 上全调试集零非法动作，并在 8 秒/1 GB 限制内；若包仍未取得，则封版结论限于局部逻辑，不称为完成了官方环境验证。 |
| 6. MaxSAT 选修（赛后） | 先做 [Codeforces 776D The Door Problem](https://codeforces.com/problemset/problem/776/D) 理解 2-SAT 蕴含图和可行性，再读第二届总决赛 MaxSAT 工程题；在小型加权 CNF 上区分硬约束可行性与软子句目标，比较初始解、局部搜索和随机种子。776D 本身是 2-SAT 可行性题，**不是 MaxSAT**。 | 能说明 2-SAT 到带权软约束优化增加了什么，并对同一小实例记录硬约束是否满足、软权重得分、运行时间和种子波动；不把区域赛算力调度与总决赛 MaxSAT 混为同一题型。 |

## 题单：核心 6 题，选修 6 题

表中“迁移”只表示可借鉴的局部机制：`direct` 是操作结构较接近，`extension` 是需补上 CACC 的在线/多资源/抢占条件，`prerequisite` 是基础建模能力。详细题号、官方难度和 rating 在总题单（本地原件 `04_训练记录/题单总表.md`）中。

| 题目 | 优先级 | 局部练习点 | 与 CACC 的边界 |
|---|---|---|---|
| [LC 1834 Single-Threaded CPU](https://leetcode.com/problems/single-threaded-cpu/) | 核心 | 到达时间排序、就绪队列、优先队列、空闲时跳时 | 输入是完整已知批次，任务不可抢占；只迁移事件与 heap 操作。 |
| [LC 1882 Process Tasks Using Servers](https://leetcode.com/problems/process-tasks-using-servers/) | 核心 | 空闲/忙碌资源堆、完成时刻、同一时刻多资源释放 | 单一服务器权重、任务按 FIFO；没有 GPU/内存向量约束和抢占。 |
| [CF Gym 103185J Job Allocator](https://codeforces.com/gym/103185/problem/J) | 核心 | 动态事件、资源向量计数、机器连接/断开 | 只数有足够 CPU/GPU/SSD 资源的机器，不实际分配、不处理执行时长；练多资源可行性而非完整装箱。 |
| [LC 1986 Minimum Number of Work Sessions to Finish the Tasks](https://leetcode.com/problems/minimum-number-of-work-sessions-to-finish-the-tasks/) | 核心 | 小规模容量约束装箱、子集 DP、精确基准 | 最多 14 个任务、离线单容量；适合作为小样本精确对照，不可直接扩到 CACC 规模。 |
| [CF 1498B Box Fitting](https://codeforces.com/problemset/problem/1498/B) | 核心 | 按尺寸放置、容量剩余量维护、贪心装箱 | 一维资源容量且尺寸有特殊限制；GPU/内存是多维，策略未必保留。 |
| [LC 207 Course Schedule](https://leetcode.com/problems/course-schedule/) | 核心 | 有向图约束、环检测、拓扑可行性 | CACC 算力调度题没有课程式前置依赖；作为读写约束图的基础。 |
| [LC 2402 Meeting Rooms III](https://leetcode.com/problems/meeting-rooms-iii/) | 选修 | 两个优先队列、延迟事件、保持原始优先级 | 会议全量已知且不可抢占；不代表 CACC 在线策略。 |
| [LC 621 Task Scheduler](https://leetcode.com/problems/task-scheduler/) | 选修 | 冷却时间、频数界、理论最优区间数 | 主要是离线公式/贪心，不含 CACC 的未知 checkpoint 与任务重要性目标。 |
| [LC 146 LRU Cache](https://leetcode.com/problems/lru-cache/) | 选修 | 在线状态更新、最近使用次序、淘汰策略 | CACC 没有缓存命中；被抢占任务还有 checkpoint 后的重做代价，不能按 LRU 等同处理。 |
| [LC 2050 Parallel Courses III](https://leetcode.com/problems/parallel-courses-iii/) | 选修 | DAG 上多前置约束、关键路径、并行时长 | CACC 原题没有 DAG 依赖；练习资源受限调度中常见的图约束背景。 |
| [CF 2251A Edge–Cloud Collaborative Scheduling](https://codeforces.com/contest/2251/problem/A) | 选修 | 交互事件流、未知未来请求、跨本地/远端资源的任务安排 | 有多阶段任务和共享传输队列，但任务不可暂停、模型和计分目标不同；只做在线未知信息的进阶对照。 |
| [CF 776D The Door Problem](https://codeforces.com/problemset/problem/776/D) | 选修 | 2-SAT 与蕴含图 | 是硬约束可行性，不含 MaxSAT 的软子句加权目标；只作赛后先修。 |

题量与难度按你已有优化背景安排为核心 6、选修 6。若赛前时间紧，优先完成前 6 题和里程碑 1–3；不要为做完全部 LeetCode/Codeforces 题挤占官方 runner 上的策略对照时间。
