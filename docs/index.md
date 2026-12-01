---
title: 首页
description: cjs 的运筹优化作品集，收录车辆路径、机器重分配与多商品网络设计的实现和实验。
hide:
  - navigation
  - toc
---

<div class="portfolio-home" markdown="1">

<section class="portfolio-hero" aria-labelledby="portfolio-title" markdown="1">
<div class="portfolio-intro" markdown="1">

# 把运筹模型写成可验证的求解器 { #portfolio-title }

我是 cjs，关注车辆路径与资源分配。我实现求解器，用独立的校验程序检查输出，再以固定预算和基线对照评估解质量。

<div class="portfolio-actions" markdown="1">
[看 VRPTW 项目](运筹优化/项目与实验复现/VRPTW-Solver.md){ .md-button .md-button--primary }
[浏览作品集](运筹优化/项目与实验复现/index.md){ .portfolio-text-link }
</div>

</div>
<figure class="portfolio-route" markdown="1">

![Solomon RC108 实例的 12 条配送路线，以中心方形为仓库，覆盖 100 个客户](assets/projects/vrptw/RC108-routes.png){ width=1200 height=1050 }

<figcaption markdown="1">
我的 VRPTW 求解器输出 · Solomon RC108 · 0.5 秒预算
</figcaption>
</figure>
</section>

## 代表项目 { #selected-work }

<div class="portfolio-projects" markdown="1">

<article class="portfolio-project" markdown="1">
<div markdown="1">
### [VRPTW Solver](运筹优化/项目与实验复现/VRPTW-Solver.md)

带时间窗的车辆路径
</div>
<div markdown="1">
自研可行 ILS，将局部搜索热点迁移到 C++。在 0.5 秒和 5 秒两档预算下，自研求解器均在 56 个 Solomon 实例上返回完整可行解。

[四求解器对照 · 448 条运行记录](assets/projects/vrptw/four-solver-runs.csv)
</div>
</article>

<article class="portfolio-project" markdown="1">
<div markdown="1">
### [GMRP-ALNS](运筹优化/项目与实验复现/GMRP-ALNS.md)

机器重分配
</div>
<div markdown="1">
实现增量移动评估、全量校验与受限 CP-SAT 修复。在一秒请求预算的归档实验中，Relocate 和 VND 的平均成本改善率均高于自适应 ALNS。

[六种主方法与消融 · 660 条观察记录](assets/projects/gmrp/m7-observations.csv)
</div>
</article>

<article class="portfolio-project" markdown="1">
<div markdown="1">
### [E05 多商品网络设计](运筹优化/项目与实验复现/E05-NDSR/index.md)

定量分析课程复现
</div>
<div markdown="1">
对照弧流、全路径和分支定价三种精确方法。36 个合成实例均经独立验解，三种方法逐例得到相同的最优目标。

[三种方法 · 108 条运行记录](运筹优化/项目与实验复现/E05-NDSR/assets/results.csv)
</div>
</article>

</div>

## 学习笔记 { #notes }

<ul class="portfolio-notes" markdown="1">
<li markdown="1">[运筹优化知识库](index/or_index.md) 按建模、方法、问题和工程实现阅读。</li>
<li markdown="1">[问题—算法索引](运筹优化/学习地图/问题算法索引.md) 从路径、调度、网络流等问题反查模型与方法。</li>
<li markdown="1">[算法笔记](index/algorithm_introduction.md) 查动态规划、图论、回溯和数据结构的题型与例子。</li>
</ul>

</div>
