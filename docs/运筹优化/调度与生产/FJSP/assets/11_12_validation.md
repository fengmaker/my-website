---
tags:
  - FJSP
  - 实验规范
---

# FJSP 第 11–12 节检查记录

> 整理自 FJSP 学习工作区的本地资料。教学正文与算法初稿沿用原有待 review 状态。核算与绘图脚本的原路径见[本地资料索引](../../../资料库与面试/本地资料索引.md)。

日期：2026-10-15。范围：第 11–12 节正文、4 组 PNG/SVG、下界/全队列枚举/精确模型核算，以及 README、大纲和第 10 节后续链接。第 01–12 节均为正文初稿，待用户 review；本轮继续写作不视为此前内容已获认可。

## 输入与实际阅读来源

统一使用 [02_toy.txt](02_toy.txt)。固定工序 ID 为零基，MS 保存实际机器 ID，未用候选选项下标代替机器。本轮没有公开基准、BKS 或规模性能实验。

本轮实际阅读范围：

- [OR-Tools Job Shop 教程](https://developers.google.com/optimization/scheduling/job_shop)：区间、工艺先后、NoOverlap、最大完工目标和导出存在可行解时才读变量的程序段。
- [OR-Tools v9.14 官方 FJSP 示例](https://github.com/google/or-tools/blob/v9.14/examples/python/flexible_job_shop_sat.py)：按最长选项求 horizon、主工序与局部可选区间、presence 条件同步、恰选一和机器资源集合。本文主线改为直接共享主开始/结束，不宣称逐行复现官方示例。
- [CP-SAT 状态说明](https://developers.google.com/optimization/cp/cp_solver#cp-sat_return_values)：整数建模、OPTIMAL/FEASIBLE/INFEASIBLE/UNKNOWN/MODEL_INVALID 及变量读取保护。
- [v9.14 SatParameters](https://github.com/google/or-tools/blob/v9.14/ortools/sat/sat_parameters.proto#L284-L303)：实际绝对/相对 gap 定义、gap 停止可返回 OPTIMAL 及参数默认值；本轮显式将两个 gap limit 设为零。
- [SciPy 1.13.1 `milp` 文档](https://docs.scipy.org/doc/scipy-1.13.1/reference/generated/scipy.optimize.milp.html)：线性约束、积分性、限时、相对 gap、状态和 dual bound 字段。只用该接口，不声称具备未实现的指示约束模型。

下界推导、小分支树、Big-M 开关与负例均在正文给出具体论证；不借用未经核验的性能或历史贡献结论。

## 隔离环境与复现命令

本轮使用 Python 3.12.4、Windows 11。求解依赖安装在临时虚拟环境 `C:\Users\86183\AppData\Local\Temp\fjsp_notes_exact_env`，没有修改全局 Python 包。实际版本为 NumPy 1.26.4、SciPy 1.13.1、OR-Tools 9.14.6206、`markdown-it-py` 3.0.0。Matplotlib 绘图继续使用项目原有 Python 环境。

从项目根目录在 PowerShell 复现：

```powershell
$fjspNotesEnv = Join-Path $env:TEMP 'fjsp_notes_exact_env'
python -m venv $fjspNotesEnv
$fjspNotesPython = Join-Path $fjspNotesEnv 'Scripts/python.exe'
& $fjspNotesPython -m pip install 'ortools==9.14.6206' 'scipy==1.13.1' 'numpy==1.26.4' 'markdown-it-py==3.0.0'
& $fjspNotesPython fjsp_notes/assets/11_12_check_notes.py --numerical-only
python fjsp_notes/assets/11_12_build_figures.py
& $fjspNotesPython fjsp_notes/assets/11_12_check_notes.py
```

只运行两个主模型可使用该环境的 Python 执行 12_exact_models.py（本地原件 `fjsp_notes/assets/12_exact_models.py`）。绘图命令需要基础环境中的 Matplotlib 和可用中文字体，与前面各节一致。

主模型各自 10 秒求解限时，时域 15；不将安装、解析、建模、绘图与校验耗时计入该求解限额，也未进行墙钟速度比较。CP-SAT 使用 1 个 worker、种子 0、绝对/相对 gap limit 0；SciPy 设置 `mip_rel_gap=0.0`，未通过其包装接口显式设置 HiGHS 线程数。额外诊断启动日志显示捆绑 HiGHS 1.2.0；该版本不由 SciPy `milp` 结果对象直接提供，JSON 如实说明这一接口限制。

## 下界、小树与完整微例核算

11_12_check_notes.py（本地原件 `fjsp_notes/assets/11_12_check_notes.py`） 复用第 07 节完整机器图与第 02 节独立排程校验器。部分节点松弛另计算最短剩余时长、工件链、容量、被迫机器负载和已定弧最长路。

- 全局最短时长为 3、2、2、3；工件最短链为 5、5，总最短工作量 10、两台机器容量界 5；基础合并界为 5，已有 B 提供上界 7。
- 固定 8 种分配的基础下界为 9、5、8、9、7、10、11、14；对每种分配单独与对应精确最优值比较，不提升为无条件全局界。
- 完整枚举各分配下每台机器的工序全序，共 60 组，26 无环、34 有环。每个无环图的最早排程都经独立校验，各分配最优值为 9、7、8、9、7、10、11、14，全局最优为 7。
- 四叶剪枝树的根/中间/叶节点界依次为 5、7、5、7、5、8、7。逐个与所有兼容无环完整队列比较，确认每个节点界对其补全有效，并确认四个关闭叶覆盖全部可行队列。
- 本例全局 7 由完整手算分支覆盖和可行 7 闭合；完整队列枚举作独立数值复核，没有依赖未经证明的 OS 解码覆盖性。
- 另核算最短总工作量 11、两台机器的整数容量界为 6；这是取整算术练习，没有假装新增实例或算法成绩。

## MILP 与 CP-SAT 实际结果

12_exact_models.py（本地原件 `fjsp_notes/assets/12_exact_models.py`） 建立完整选择、所选时长、工艺、资源、主时间与目标关系。MILP 有 25 个变量，其中 16 个二元变量，30 条线性约束；时间连续，主时域和 Big-M 均为 15。CP-SAT 用整数主时间、共享时间的可选区间、恰选一和各机 NoOverlap。

主运行：MILP 状态 0、原始目标 7.0、bound 7.0、gap 0.0；CP-SAT 状态 OPTIMAL、目标 7.0、bound 7.0、实际绝对/相对 gap 都为 0.0。前者返回 MS `0101` 的 B，后者返回 MS `1100` 的 ECT 形态；所有真实区间都独立校验为 7。两种同分排程不构成性能比较，未来版本或配置可返回其他最优解。

逐个固定 MS 的交叉核对：

| MS，零基实际 ID | 队列枚举最优 | MILP raw 目标 / bound | MILP 校验后的值 | CP-SAT 目标 / bound |
|---|---:|---|---:|---|
| `0100` | 9 | 9.0 / 9.0 | 9 | 9 / 9 |
| `0101` | 7 | 7.0 / 7.0 | 7 | 7 / 7 |
| `0110` | 8 | 8.0 / 8.0 | 8 | 8 / 8 |
| `0111` | 9 | 8.999999 / 8.999999 | 9 | 9 / 9 |
| `1100` | 7 | 7.0 / 7.0 | 7 | 7 / 7 |
| `1101` | 10 | 9.999999 / 9.999999 | 10 | 10 / 10 |
| `1110` | 11 | 11.0 / 11.0 | 11 | 11 / 11 |
| `1111` | 14 | 13.999999 / 13.999999 | 14 | 14 / 14 |

MILP 原始变量先检查所编码线性约束和域的残差，再检查选项积分性、恰选一，以及时间距整数不超过 $10^{-6}$；满足才转为近邻整数记录，由第 02 节再次检查原问题。保留 raw 时间和目标，不通过重新解码替换错误输出，也不对非近整数值盲目取整。上表为实际数值结果，不把浮点容差意义的“最优”替代第 11 节的独立数学证明。

## 错误模型与状态边界

单独运行并显式标注负例：

- 删除 CP-SAT NoOverlap：错误模型得到 5，导出主加工记录因机器重叠被拒绝。
- 采用局部选项时间但不与主时间连接：错误模型得到 5，原问题记录仍因重叠被拒绝。
- 删除恰选一：错误模型得到 0，导出首先因工序没有唯一所选机器被拒绝。
- 人为把主时间域限制为 6：两个模型均返回不可行；这是受限模型，原实例已知可行 7。
- 正确 CP-SAT 模型限时为 0：实际返回 UNKNOWN，不读取排程、不宣称无解。

另枚举选择变量、方向变量的全部 8 种组合，独立核对两道共机时恰有一个有效方向、未共机时两条要求都有至少一个时域长度的放松。所有固定分配解都检查输出机器与固定值一致。

本轮没有刻意触发 FEASIBLE、MODEL_INVALID 或 MILP 无界等所有状态；正文状态表依据官方定义，实际日志与未触发的说明分开。详细参数、原始时间、状态和数值见 [11_12_validation.json](11_12_validation.json)。

## 配图、格式与未覆盖项

11_12_build_figures.py（本地原件 `fjsp_notes/assets/11_12_build_figures.py`） 从核验 JSON 生成全局/固定分配范围图、小分支树、可选区间同步图和两份真实模型甘特图，共 4 组 PNG/SVG。已逐张查看 PNG，核对下标、分配、分数、覆盖路径、区间位置、未选项线型与条件连接；SVG 保留原生数学下标文本。

完整检查复用已有 CommonMark/MathJax 工具，检查数学分隔符、花括号、加粗、表格、本地图片/链接与大纲锚点，并生成临时 HTML。另作只读交叉审查，核对正文、答案、图、脚本及证明范围；审查不替代用户认可。

本轮 UI 查询没有可用应用或浏览器，因此未覆盖用户 IDE/浏览器的 Markdown 视觉验收；PNG 查看与源码/HTML 检查不等同于该项。未进行公开基准、多种子性能统计、大规模分支定界器实现、LP 松弛强化、指示约束实现或其他 FJSP 变体建模。
