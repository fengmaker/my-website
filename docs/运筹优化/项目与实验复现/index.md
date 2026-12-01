---
tags:
  - 作品集
  - 实验结果
  - 实验规范
search:
  boost: 2
description: cjs 的运筹优化项目，涵盖车辆路径求解器、机器重分配与多商品网络设计课程复现。
---

# 运筹优化作品集

我做过车辆路径与机器重分配两个求解器项目，也在课程中对照过多商品网络设计的三种精确方法。每个案例都有可查看的实现说明、验证过程与逐次实验记录。

## 代表项目

### [VRPTW Solver · 带时间窗的车辆路径](VRPTW-Solver.md)

从可行初解、限预算减车到迭代局部搜索，独立校验每个解的客户覆盖、容量与时间窗，并将局部搜索热点迁移到 C++。在 0.5 秒与 5 秒两档预算下，自研均在 56 个 Solomon 实例上返回完整可行解。[源码](https://github.com/fengmaker/vrptw_slover) · [448 条运行记录](../../assets/projects/vrptw/four-solver-runs.csv)

### [GMRP-ALNS · 机器重分配](GMRP-ALNS.md)

实现支持回滚的增量状态、独立全量校验和受限 CP-SAT 修复。在一秒请求预算的 20 实例、5 种子实验中，Relocate 和 VND 的平均成本改善率均高于自适应 ALNS。归档保留了 208 次超容差记录。[源码](https://github.com/fengmaker/GMRP-ALNS) · [660 条观察记录](../../assets/projects/gmrp/m7-observations.csv)

### [E05 · 带服务要求的多商品网络设计](E05-NDSR/index.md)

课程复现。把同一个问题分别写成弧流模型、全路径模型与分支定价。在 36 个合成实例中，三种方法逐例得到相同的最优目标，独立校验通过。[实验报告](E05-NDSR/实验报告.md) · [108 条运行记录](E05-NDSR/assets/results.csv)

## 从项目核对技术能力

<div class="portfolio-evidence" markdown="1">

建模与算法选择
:   车辆数优先、距离次优的目标直接影响搜索与报告。多商品网络设计则要比较全路径枚举与按需定价的开销。[VRPTW 模型](../路径规划/VRPTW/模型建立.md) · [E05 三种方法](E05-NDSR/index.md)

工程实现与校验
:   VRPTW 由独立程序重算覆盖、载重和时间窗，GMRP 以全量校验与官方 checker 复核增量搜索结果。[VRPTW 工程实现](VRPTW-Solver.md) · [GMRP 增量状态与校验](GMRP-ALNS.md)

对照实验与结果解释
:   VRPTW 只在车数相同时比较距离。GMRP 同时记录成本改善和完整调用耗时，保留简单基线更有效的结果。[VRPTW 四方对照](../../assets/projects/vrptw/four-solver-summary.csv) · [GMRP 方法汇总](../../assets/projects/gmrp/m7-methods.csv)

</div>

## 复现材料

项目结果来自固定版本的归档实验。原始协议、依赖和运行命令见各案例，文件版本及哈希见[来源清单](../../assets/projects/provenance.json)。如果想从实现前的设计开始读，可查看 [VRPTW 早期开发方案](../路径规划/VRPTW/研究方案.md)、[实验规范](../求解器与工程实现/实验规范.md)与[记录模板](专题与实验记录模板.md)。
