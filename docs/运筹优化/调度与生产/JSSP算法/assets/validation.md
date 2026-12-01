---
tags:
  - JSP
  - 实验规范
---

# 本轮检查记录

> 整理自 FJSP 学习工作区的本地资料。教学正文与算法初稿沿用原有待 review 状态。核算与绘图脚本的原路径见[本地资料索引](../../../资料库与面试/本地资料索引.md)。

日期：2026-10-13。覆盖范围：`jssp_algorithm_notes` 顶层 8 个 Markdown 文件。所有正文仍为待用户 review。

## 已完成

- 核对问题边界：标准静态、固定机器、不可抢占、makespan；将 FJSP、其他调度问题和动态场景分开说明。
- 原始来源核验：早期代表论文、现代经典与学习型工作；完整阅读范围与摘要范围分别记录在论文索引中。
- 交叉检查近期数字：HTSFP 的 TA49=1960 与比较预算；MP-ASIL 表 3 的平均 gap；NS4S 的 10 秒设置；2025 年 OR-Tools 报告与 Taillard 记录表的 TA33 差异。
- 核算正文中的 Big-M 松弛例子：两道时长 3 的同机工序、时间上界 6、顺序变量取 1/2 时，两条松弛不等式右侧均为 0；真实两道工序串行至少需 6。
- `check_notes.py` 已检查所有本地链接目标存在、公式分隔符配对、代码围栏配对、加粗能经 CommonMark 解析、review 状态存在，并生成 8 页 HTML。

## 预览与未覆盖范围

运行入口：

```text
python -X utf8 fjsp_learning/jssp_algorithm_notes/assets/check_notes.py
```

脚本依赖 `markdown-it-py`；HTML 写入系统临时目录下的 `jssp_algorithm_notes_preview`，数学与 Mermaid 渲染依赖 CDN。预览只是临时辅助产物，正文为 Markdown 文件。

本轮尝试通过浏览器打开预览，但工具返回没有可用浏览器。因此完成的是 Markdown 解析和源码结构检查，**没有完成实际浏览器或用户 IDE 中的视觉验收**。生成 HTML 不代表 MathJax、Mermaid 已在实际浏览器成功加载。

未运行算法基准、训练神经模型、验证全部公开排程文件或生成最优性证书。论文表中的数值均注明为原作者报告，不是本轮实测。
