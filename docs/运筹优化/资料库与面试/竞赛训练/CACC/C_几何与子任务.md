---
tags:
  - 竞赛训练
  - 组合优化
---

# C：几何空矩形与子任务拆分

> 整理自 CACC 专题训练的本地资料。

核对日期：2026-11-06。选题来自 LeetCode、Codeforces 官方题面；CF rating 取官方 problemset API。训练目标是第二届 CACC 区域赛 C「钉子板游戏」的能力迁移，不声称任何一题与原题完全同构。

> 这里的 C/D 是本计划的训练线编号，不是 CACC 各届固定题型。首届区域赛 C 是心算能力模拟/构造题，D 是智能组牌 Poker；跨年模拟仍要练读题和迁移。

## 原题模型与边界

第二届区域赛 C 给出矩形区域 [0,l] × [0,r] 内的钉子，n≤5000，坐标和每根补钉成本 w≤10^9。选择轴对齐矩形，矩形内部不能有已有钉子，边和顶点允许有钉子；四个角若没有旧钉子，可以补钉，每根花费 w，新钉也必须为整数坐标。目标最大化“面积 − 补钉费用”，答案可能为负，不能擅自与 0 取最大值。原题设置了 w=0、n≤500/5000、以及“某个最优解至多补 3 根钉子”的子任务。

LC 3380/3382 也找轴对齐空矩形，但要求四角都来自输入点，且其他点不能落在矩形内部或边界；CACC 允许补角、按角数扣费，而且原题只明确“内部无钉”。这组 LC 题可迁移空矩形判定、候选角结构和规模优化，不可直接当成 CACC 的完整解法。

## 建议顺序

先练扫描与坐标/面积边界，再练一维单调栈、矩阵空矩形，最后练离散点集上的空矩形。LC 304 的二维前缀和适合掌握矩形查询，但稀疏大坐标不要真的铺成坐标网格：压缩坐标只负责大小顺序，面积仍用原始坐标差。

| 顺序 / 题目 | 优先级 / 迁移 | 限时 | 目标与掌握标准 | 常见坑 |
|---|---|---:|---|---|
| [LC 304 — Range Sum Query 2D - Immutable](https://leetcode.com/problems/range-sum-query-2d-immutable/description/) | 核心 / prerequisite | 45 分 | 写出二维前缀和与 O(1) 子矩形计数；能用包含排除验证边缘矩形。 | 行列坐标混淆；前缀数组少留一行一列哨兵；不要把稀疏点的原始坐标当成稠密矩阵下标。 |
| [LC 939 — Minimum Area Rectangle](https://leetcode.com/problems/minimum-area-rectangle/description/) | 核心 / prerequisite | 60 分 | 从点集中找到四角齐全的轴对齐矩形；说明哈希/排序如何做候选枚举，复杂度受 n≤500 约束。 | 返回最小而非最大面积；只检查三个角；乘法或坐标重复处理不严谨。 |
| [CF 1620B — Triangles on a Rectangle](https://codeforces.com/problemset/problem/1620/B) | 核心 / prerequisite | 40 分 | 练习按四条边扫描极端点，用边长乘最大跨度；能解释为什么不需枚举任意三点。 | 只取离原点最远的点；把 doubled area 忘了；水平边和竖直边交换。 |
| [LC 84 — Largest Rectangle in Histogram](https://leetcode.com/problems/largest-rectangle-in-histogram/description/) | 核心 / prerequisite | 55 分 | 用单调栈找到每个高度可扩展的左右边界；明确相等高度的弹栈规则。 | 相等高度处理导致漏解；哨兵边界错一位；面积用 32 位整数。 |
| [LC 85 — Maximal Rectangle](https://leetcode.com/problems/maximal-rectangle/description/) | 核心 / prerequisite | 70 分 | 将每一行转成柱高并复用 LC 84；说明 O(rows × cols) 时间和 O(cols) 额外空间。 | 遇到 0 没清空柱高；每行重复构造导致无谓开销；把“矩阵障碍”误当成“稀疏点集”原题。 |
| [LC 3025 — Find the Number of Ways to Place People I](https://leetcode.com/problems/find-the-number-of-ways-to-place-people-i/description/) | 核心 / direct | 60 分 | 枚举有序角点对，判断对应闭矩形内是否有别的点；用小数据练边界一致性。 | 题目允许退化线段；“边界上的其他点”也会使对无效；它计数合法角点对，不最大化矩形面积。 |
| [LC 3380 — Maximum Area Rectangle With Point Constraints I](https://leetcode.com/problems/maximum-area-rectangle-with-point-constraints-i/description/) | 核心 / direct | 60 分 | 对四角来自点集的空矩形最大化面积；用 n≤10 的约束建立清晰暴力基线和回归样例。 | 必须排除边界上的其他点；候选四角重复；不能把“有三个角”当成可免费补第四角。 |
| [LC 3027 — Find the Number of Ways to Place People II](https://leetcode.com/problems/find-the-number-of-ways-to-place-people-ii/description/) | 选修 / direct | 90 分 | 把 LC 3025 的点数提高到 1000，设计排序后的枚举/剪枝并解释边界检查。 | 直接 O(n³) 检查所有中间点；坐标可能为负且到 10^9；仍是计数题，不是空矩形最大面积题。 |
| [LC 3382 — Maximum Area Rectangle With Point Constraints II](https://leetcode.com/problems/maximum-area-rectangle-with-point-constraints-ii/description/) | 选修 / direct | 150 分 | 在 n≤2×10^5 下优化 LC 3380 同类空矩形；优先掌握候选压缩与数据结构不变量。 | 用 O(n²) 枚举四角；只检查内部而漏了边界点；压缩后的 rank 不能代替真实坐标算面积。 |
| [CF 1083E — The Fair Nut and Rectangles](https://codeforces.com/problemset/problem/1083/E) | 选修 / extension | 150 分 | 练习原点锚定矩形、排序、DP 与数据结构优化；把扫描式状态压缩迁移到 C 的候选搜索。 | 目标是若干矩形并集面积减费用，非空矩形；题目保证没有包含关系；官方 rating 2400，仅作进阶选做。 |

## CACC 子任务路线

1. **暴力基线（n 很小）**：枚举矩形边界候选，按原题的“内部空、角点旧钉或付费补钉”计算分数。用穷举结果校验后续优化；固定记录边界包含规则。
2. **零成本、n≤500**：先不管补钉费用。围绕点的 x/y 排序、固定一对边或一角、维护可延伸范围，练习把 O(n⁴) 缩成可接受的枚举。不要假设 LC 3380 的“四角都必须有点”。
3. **零成本、n≤5000**：把候选枚举和空区间判定压到 O(n² log n) 量级；预先离散 x/y 次序，使用扫描、前缀/计数或单调结构验证空区。离散化只保序，面积必须用真实坐标差。
4. **补角、至多补 3 根**：按缺失角数分情况；先把“4 个角都已有”“缺 1 个角”等更小子任务做稳，再扩到 2/3 个缺角。新增角的选择受空矩形和边界共同约束，不要把每个缺角独立贪心地补。
5. **n≤5000 实战**：给每阶段保留子任务版本；先保证输入、64 位面积和边界规则，再优化大数据枚举/查询。原题采用捆绑测试，必须通过一组内全部测试点才能拿到对应子任务分数，分组以 PDF 为准。这里的复杂度是训练目标，尚未提供经过原评测验证的完整算法。

### 一个月内的优先级

- **第 1 周**：LC 84、LC 85、LC 939、CF 1620B；目标是熟悉单调边界、点集枚举、面积计算。
- **第 2 周**：LC 304、LC 3025、LC 3380；实现矩形点数查询和小规模空矩形基线。
- **第 3 周**：对 CACC 原题只做 w=0,n≤500 子任务；写清 O(n²) 候选由来和空矩形判据。之后根据表现决定是否攻 n≤5000。
- **第 4 周**：限时做 w=0,n≤5000；若主线稳定，再做“至多补 3 钉”中的缺角分类。LC 3027/3382/CF 1083E 都是选修，不挤占 B 题和工程题时间。

完成标准：核心题尽量独立限时；未解时先用短提示定位到候选结构，再自己实现。每题留下复杂度、相等/边界处理规则，以及一个能击穿错误写法的小样例。CACC 原题必须单独区分“旧钉四角”“可补角”和“空区域”。

## 核验来源

- 第二届区域赛官方题面（本地原件 `01_官方资料/真题/第二届_2025-2026/第二届CACC区域赛标准算法题.pdf`）：CACC C 的题意、规模和子任务。
- [LeetCode 官方题目页](https://leetcode.com/problems/maximum-area-rectangle-with-point-constraints-ii/description/)等链接：确认编号、题名、难度和题意。
- [Codeforces 官方 problemset API](https://codeforces.com/api/problemset.problems)：核对 1620B=1000、1083E=2400；题意以各题官方 statement 为准。
