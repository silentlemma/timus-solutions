# 1878. 用最少的四分之一圈旋转对齐四层

[Timus 1878](https://acm.timus.ru/problem.aspx?space=1&num=1878) · 难度 219 · implementation

原题作者 Denis Mukhametianov，出自 2011 年乌拉尔地区团体程序设计竞赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

一个玩具由四层套在同一根轴上的透明 4 × 4 板组成。每层有四个彩色小方格，四种颜色各一个，位置使得该层转四分之一圈时每个方格都移到下一个象限。每层的四个方格构成该转动的一条轨道。所有层按顺时针方向的颜色循环顺序相同，允许整体旋转，如[原题的层示意图](https://acm.timus.ru/image/get.aspx/a394d0eb-f9d5-4bc2-846a-74ef972e9e4b)所示。从上方看，各层填满 4 × 4 网格。当每个 2 × 2 象限都是单一颜色时玩具复原。一步是把某一层向任一方向转 90°。给出俯视图，求复原所需的最少步数。

时间限制：0.5 秒。内存限制：64 MB。

## 输入

四行，每行四个整数1..4，表示物理谜题俯视图。不同数字表示不同颜色，不预设数字与某个颜色名称的对应。轨道及共享颜色循环由层示意图给出，任意16色标数组并非额外合法状态。

## 输出

最少步数。

## 评测方式

清单指定按词元比较。输出必须是与期望整数写法相同的单个词元。空白可以不同，多余词元或前导零会改变答案。

独立的单元测试从所有复原局面出发进行广度优先搜索。每条边对应将一个四格层向任一方向旋转 90°。测试核对已保存的答案，检查每个生成的局面是否可达，并将两个 Python 解法在全部 1536 个局面上的结果与最短距离比较。主测试程序使用 C++ 参考解法为生成的输入计算答案。

## 样例

### 样例 1

输入：

```
1 1 1 2
3 4 3 2
3 2 1 2
3 4 4 4
```

输出：

```
3
```

## 解法

所有层的颜色循环顺序相同，因此对齐颜色 1 的方格也会对齐其他颜色。每层恰好有一个颜色 1 的方格，它所在的象限就表示该层的朝向。按转动时方格经过的顺序给象限编号（左上、右上、右下、左下）。当四个颜色 1 的方格都在同一象限 t 时玩具复原。方格在象限 p 的层需要 min(d, 4 − d) 步，其中 d = (p − t) mod 4。枚举四个 t，取代价最小者。`O(1)`。

自制样例颜色1按行象限计数 a,b,c,d=(2,1,0,1)。选左上或右上目标均需3步，两个下方目标均需5步，因此最优3步，有两个并列复原朝向。

注意事项：

- 只对齐颜色 1 依赖于所有层共有的颜色循环顺序（如测试 01）；仅保证每层每种颜色各一个并不足够；
- 复原状态中颜色 1 可以在任意象限：整个玩具可能整体转了一下；
- 相差半圈的层无论往哪边转都要两步；
- 象限必须按环形编号而不是按行编号，否则距离会算错。

在全部 1536 个可复原的局面上（包括数字与颜色的所有对应关系），Python 解答与独立的逐层转动广度优先搜索结果一致。

另一份 Python 解法按行优先顺序用 a、b、c、d 表示四个象限中颜色 1 的格数。目标为 a 时费用是 b+c+2d = 4−a+d，对角目标则为 4−d+a。对两条对角线各选较好的一端，得到 4−max(|a−d|, |b−c|)。PyPy 上的公式解法比 CPython 上的直接枚举省内存但更慢。

## 优化解法

Java 使用对角线公式和字节输入输出。Go 与 Rust 保留四个目标的枚举并直接读写字节。

Java 利用每个合法标签恰有一个非零数字的性质。跳过前导零和分隔符，即使标签跨越输入块，也能保持正确的格子编号。最少操作次数不超过四次，输出一位数字即可。

## 语言说明

输入为 I 字节时耗时 O(I)，棋盘空间固定。三份实现均减少了实测时间和内存。

## 解答

### 简单版本

| 解法 | 语言 | 方法 | 复杂度 | 结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1878_implementation.cpp](1878_implementation.cpp) | G++ 13.2 x64 | implementation | O(I), fixed 16-cell work | AC | 0.015 s | 108 KB | 11309211 |
| [1878_implementation.go](1878_implementation.go) | Go 1.14 x64 | implementation | O(I), fixed 16-cell work | AC | 0.031 s | 1084 KB | 11291010 |
| [1878_implementation.java](1878_implementation.java) | Java 1.8 | implementation | O(I), fixed 16-cell work | AC | 0.140 s | 1668 KB | 11291012 |
| [1878_implementation.py](1878_implementation.py) | Python 3.12 x64 | implementation | O(I), fixed 16-cell work | AC | 0.093 s | 448 KB | 11341778 |
| [1878_implementation.rs](1878_implementation.rs) | Rust 1.75 x64 | implementation | O(I), fixed 16-cell work | AC | 0.046 s | 208 KB | 11309213 |
| [1878_math.py](1878_math.py) | PyPy 3.10 x64 | math | O(I), fixed 16-cell work | AC | 0.125 s | 292 KB | 11333970 |

### 优化版本

| 解法 | 语言 | 方法 | 复杂度 | 结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1878_math_optimized.java](1878_math_optimized.java) | Java 1.8 | math | O(I), fixed 16-cell work | AC | 0.093 s | 424 KB | 11341901 |
| [1878_implementation_optimized.rs](1878_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(I), fixed 16-cell work | AC | 0.031 s | 52 KB | 11341859 |
| [1878_implementation_optimized.go](1878_implementation_optimized.go) | Go 1.14 x64 | implementation | O(I), fixed 16-cell work | AC | 0.015 s | 292 KB | 11325658 |
