---
tags:
  - FJSP
  - 参考资料
---

# FJSP 学习型方法与评测：近期原始证据

> 整理自 FJSP 学习工作区的本地资料。教学正文与算法初稿沿用原有待 review 状态。核算与绘图脚本的原路径见[本地资料索引](../../../资料库与面试/本地资料索引.md)。

核验日期：2026-10-15（Asia/Shanghai）。本文件只登记本轮检索到的原论文、作者实现和官方基准资料，供七篇算法正文引用；不构成穷尽式 SOTA 排名，也没有在本地重跑论文实验。下列结果均是来源报告值，须连同其问题变体、比较集合和预算表述。

## 1. Song 等：HGNN + DRL 联合派工

**书目与阅读范围。** Wen Song、Xinyang Chen、Qiqiang Li、Zhiguang Cao，*Flexible Job-Shop Scheduling via Graph Neural Network and Deep Reinforcement Learning*，IEEE Transactions on Industrial Informatics 19(2), 1600–1610。IEEE 记录的在线发布日期为 2022-07-11，卷期为 2023 年 2 月；正确 DOI 是 [10.1109/TII.2022.3189725](https://doi.org/10.1109/TII.2022.3189725)，不是候选号 `10.1109/TII.2022.3169821`。已读 IEEE 书目/摘要和作者版 11 页全文，重点核了方法、实验设置、表 II–V、式 (11) 与结论：[IEEE Xplore](https://ieeexplore.ieee.org/document/9826438/)、[作者版全文](https://datadriving.github.io/pdf/2022-TII-songwen.pdf)。

**问题、接口和可支持结果。** 标准静态 FJSP、最小化 $C_{\max}$。HGNN 表示工序与机器关系，策略每步把“就绪工序 + 可用机器”作为一个联合动作，学习优先派工规则；它接管的是逐步构造决策，并非完整排程上的邻域改进。合成实验每个测试规模抽 100 个实例，训练 1000 次迭代；OR-Tools 单实例限时 1800 秒。作者报告该策略在四个训练规模的测试集上优于所比较的 PDR，表 IV 给出神经策略约 0.3–15 秒的平均推理时间。公开测试含 `mk01–mk10` 及 LA 的 r/e/vdata；公开表的 gap 明确定义为相对 BKS 的 $(C_{\max}/C_{\max}^{BS}-1)\times100\%$，而 BKS **不保证最优**。限制：OR-Tools 只在 1800 秒内求解，训练成本不在推理时间内；作者也报告 OR-Tools 与 2SGA 在公开基准上通常更强。因此可说“在这些合成分布上优于所测 PDR”，不可说“击败精确算法/当前 FJSP SOTA”。

## 2. DANIEL：双注意力网络强化学习

**书目与阅读范围。** Runqing Wang、Gang Wang、Jian Sun、Fang Deng、Jie Chen，正式题名 *Flexible Job Shop Scheduling via Dual Attention Network-Based Reinforcement Learning*，IEEE Transactions on Neural Networks and Learning Systems 35(3), 3091–3102，2024 年 3 月卷期。[arXiv:2305.05119](https://arxiv.org/abs/2305.05119) 是其 2023 预印本（v2 日期 2023-06-17）；出版 DOI [10.1109/TNNLS.2023.3306421](https://doi.org/10.1109/TNNLS.2023.3306421)。团队读 arXiv v2 全文，重点为 II–IV 节、表 I–III、附录状态特征；主代理另核作者原文的表 III 与子集说明。具体早期在线日期未据 DOI 年份推断。[作者实现](https://github.com/wrqccc/FJSP-DRL) 是复现入口，未运行。

**问题、接口和可支持结果。** 标准静态、同步到达、单目标 FJSP。双注意力分别传递工序关系和机器竞争信息，actor-critic 每步直接从候选工序—机器对中选择并立即开工，联合接管工序选择与机器分配；PPO 训练。合成测试每种规模有 100 个测试实例，OR-Tools 限时 1800 秒；表 III 的公开测试涵盖 `mk01–mk10` 以及 LA r/e/vdata。论文报告 DANIEL 在多数公开项优于所测 PDR 和先前 DRL，但 OR-Tools 与 2SGA 通常更好。公开基准 gap 分母是论文收集的 BKS $C_{\max}^{BS}$，定义同 Song 式 (11)，并非下界或已证最优值。限制：MK 只测前 10 个实例；平均值与采样/贪心策略、训练分布及测试预算绑定，不能据此宣称普遍 SOTA。

## 3. DF-META：逐实例无导数元学习

**书目与阅读范围。** Hefang Qing、Miao Zhang、Yaoxin Wu、Weinan Huang、Jianhao Yang、Wen Song、Gang Wang，*Instance-wise Adaptive Scheduling via Derivative-Free Meta-Learning*，ICLR 2026 正式会议论文。原线索已核对，题名、作者和方法见[会议摘要页](https://proceedings.iclr.cc/paper_files/paper/2026/hash/b21fb19109734d351faf54b19ac8b3b7-Abstract-Conference.html)。已读[官方 16 页论文](https://proceedings.iclr.cc/paper_files/paper/2026/file/b21fb19109734d351faf54b19ac8b3b7-Paper-Conference.pdf)，重点为方法第 3–4 节、实验第 5 节、表 1–5、附录 A/E。

**问题、接口和可支持结果。** FJSP 部分复用 DANIEL 作为策略网络：MAML 式元训练学一个初始化，测试时对**每个实例**用进化策略作完整参数微调；它接管的是策略参数的实例级适应，不是新的独立 FJSP 解码器。测试包括合成 SD1/SD2 与 `mk01–mk10`、LA r/e/vdata；合成规模 30×10、40×10 留作未见尺寸。OR-Tools 限时 3600 秒；元训练为 200 epochs、种群 100、每 epoch 20 个实例、内环 3 步；测试适应固定 10 步，采样模式每次比较 100 个解。表 2 的 MK 组上，SD1 10×5 初始化的采样版报告平均 $C_{\max}=177.0$、相对 OR-Tools 参考 gap 2.25%、平均用时 0.95 分钟；EAS 为 179.3、3.15%、1.20 分钟。论文以 OR-Tools 解作 gap 参考，但未给出 gap 方程；不可将负 gap 解读为最优性证明。限制：结论主要是相对 DANIEL、AS/EAS 等学习基线的逐实例适应改进；没有覆盖全部强元启发式，也不能从这些实验推出统一冠军。

## 4. FJSPLib：官方实例库与求解器比较口径

**来源和阅读范围。** ScheduleOpt 的持续维护项目，无单一论文年份；本轮读取[官方 FJSPLib 页面/README](https://scheduleopt.github.io/benchmarks/fjsplib/)及其“实例分类”“求解器比较”“BKS JSON 格式”与 MK 表格。它汇集实例、参考求解器 600 秒实验和跨来源 BKS；不是同一来源、同一预算的一张竞赛榜。

**范围、指标和限制。** 官方清单区分 138 个通常 FJSP 实例、264 个机器无关加工时间的 Hurink/JSSP 改造实例、50 个 flexible-assembly 实例；跨类别聚合前应分开。标准求解器试验在 4 核 i7、32GB Windows 上跑 600 秒，列出 CPLEX 22.1.1.0、CPO 22.1.1.0、CP-SAT 9.15.6755、OptalCP 2026.4.0，并提示并行求解具有非确定性。其逐实例界差分母为 UB：$(UB-LB)/UB$。但页面把聚合 GAP 写成 `exp(Σ log(1+(UB−LB)/UB))−1`，没有除以实例数；这与“几何平均”名称不符。本轮只核了官方文档，没有检查聚合脚本，故正文应只用明确定义的逐实例量，或先另行核代码，不照搬该聚合公式当作平均 gap。

## 5. FJSPLib 官方 BKS JSON：MK 编号与状态语义

**来源和阅读范围。** [官方 `flexible-jobshop/solutions/bks.json`](https://github.com/ScheduleOpt/benchmarks/blob/main/flexible-jobshop/solutions/bks.json) 的 `main` 分支（可变快照；本轮日期 2026-10-15）与同项目 README 的状态定义。只查了 MK 记录和格式样例，没有下载完整实例/结果数据。

**核验结果与边界。** `mk10` 是 20 jobs × 15 machines，档案 LB 189、UB 193、`status=open`；LB 记录日期 2026-08-01、DOFP2026a，UB 为 2026-01-01 的 Quintiq。`mk15` 是 30×15，LB=UB=333、`status=closed`，OptalCP 的 `time` 字段为 120；本记录不将未确认单位的数值写成秒，网页另标 `<2h`。两边 `certificate` 均为 `no`。MK01–10 是子集，MK11–15 的补充来源见官方页面表下注。README 将 `open` 定义为无最优性证明，`closed` 是据称闭合并等待参考引擎复现的状态；复现后还可按时长标为 toy/easy/medium/hard。因此网页难度类与 JSON 的 closed 标签须按各自语义解释。本笔记没有独立检查相关排程与界证明。

## 可安全落入正文的结论

- 学习型 FJSP 论文的核心接口不同：Song 与 DANIEL 学习逐步的工序—机器联合选择；DF-META 在 DANIEL 之上增加测试时逐实例参数适应。方法类别与预算应随结论一起写。
- 已核验结果只支持各论文报告的具体实例集、策略模式、测试分布和求解时限；OR-Tools 的限时最好解并不自动等于全局最优，低于该参考也不构成证明。
- 正文若引用 MK，明确是 `mk01–mk10` 子集还是 FJSPLib 的 15 个实例；若引用公开 BKS 或 gap，标注快照日期和分母，并将 FJSPLib 的 BKS 记录与论文自己的 gap 口径分开。

**本轮未做：** 未下载全套基准文件，未运行任何求解器/作者代码，未审计 FJSPLib 聚合 GAP 的实现，也未对论文结果作独立可行性复算。七篇正文已依据所核验范围引用相关材料；本文件与主代理的来源台账共同记录证据边界。
