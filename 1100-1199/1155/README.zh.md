# 1155. 成对清除立方体各顶点上的粒子

[Timus 1155](https://acm.timus.ru/problem.aspx?space=1&num=1155) · 难度 171 · constructive

原题出自 2001 年 4 月在彼尔姆举行的乌拉尔团体程序设计锦标赛英语轮。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

**当前源码验证。** 下方当前解法表已将修改后的文件与源码验证通过的Accepted提交关联。此前关于待提交或历史表项的审查记录描述重新提交前的阶段；其中等待Accepted的说明已由本次验证取代。每行的时间和内存均来自该行列出的同一次提交。独立简单版本为便于理解而保留，不作为优化目标。

## 任务

八个舱室 `A` 到 `H` 位于立方体的顶点上（`A B C D` 围成一个面，`E F G H` 按
同样顺序在它们上方），每个舱室有 0 到 100 个粒子。一次操作在两个相邻舱室中
各产生或各湮灭一个粒子。输出至多 1000 次操作使所有舱室变空，或者输出
`IMPOSSIBLE`。

时间限制：0.5 秒。内存限制：64 MB。

## 输入

一行包含八个 0 到 100 的整数，依次对应 `A` 到 `H`。

## 输出

每行一次操作：两个舱室和 `+` 或 `-`；或者 `IMPOSSIBLE`。

## 评测方式

任何合法的操作序列都被接受。检查程序重放这些操作：每次操作必须连接相邻
舱室，任何舱室都不能变成负数，操作不超过 1000 次，最后所有舱室为空。当且
仅当下文所说的两侧总数不同时，才应输出 `IMPOSSIBLE`。

## 样例

### 样例 1

输入：

```
1 0 1 0 3 1 0 0
```

输出：

```
EF-
AE-
BA+
CB-
AE-
```

### 样例 2

输入：

```
0 1 0 1 2 3 2 2
```

输出：

```
IMPOSSIBLE
```

## 解法

像棋盘一样给顶点染色：`A C F H` 在一侧，`B D E G` 在另一侧。每条棱都连接
两侧，所以每次操作让两侧总数改变同样的量，它们的差永远不变。若差不为零，
答案是 `IMPOSSIBLE`。

否则，先把十二条棱各处理一遍，在每条棱上湮灭两端都允许的最多对数。数量
只减不增，所以之后每条棱都有一端为空。仍有粒子的顶点，它的三个邻居都为空，
而它的对顶点——另一侧唯一与它不相邻的顶点——拥有那一侧的全部粒子。由于
两侧总数相等，剩下的是两个对顶点 `u` 和 `w` 中各 `k` 个粒子。它们相隔三条棱
`u x y w`，三步操作“在 `x y` 产生、在 `u x` 湮灭、在 `y w` 湮灭”可以各去掉
一个。第一遍最多 400 次操作，剩余部分最多 `3·100` 次，所以不会超过 1000。

设 T 为八个舱室初始粒子总数，0<=T<=800，R 为输出操作数。
立方体规模固定，计数/邻接占 O(1) 字。直接消除消耗两粒原始
粒子，残余三步消耗一对相对粒子，故 R=O(T)，时间 O(T+1)，
含全零/不可能情况。简单 C++/Java/Rust/Python 保存答案，另需
O(R+1) 字符/列表项；简单 Go 本来就经有界 writer 输出。优化
C++/Rust 流式输出操作，Java 仍建 StringBuilder，Python 保留
字节块及连接结果，输出空间 O(R+1)。优化 Go 和 Rust/Python
读取器还保留 I 字节输入。常数立方体状态不代表完整输入输出
空间为常数。

注意事项：

- 只有两个舱室都有粒子时才能湮灭一对，所以每组三步中先做产生；
- 输入全为零时不需要任何操作（测试 03）；
- 八个数必须在同一行；分成多行不符合输入格式，Python 只读取第一行；
- 是否 `IMPOSSIBLE` 只取决于两侧总数，与粒子的分布无关。

答案已用检查程序在全部 13 个固定和生成测试上验证。独立判定程序和操作重放
检查还通过了 3000 个小规模随机输入和 374 个边界用例，最多需要 500 次操作。

## 优化解法

优化的 C++ 解法输出同样的操作，但把每个顶点的粒子数和三个邻居存在以顶点字母为下
标的小型固定数组中，而不是 `std::map`，用 `scanf` 代替 `iostream` 读入，并用
`printf` 立即输出每个操作，而不是把全部输出先拼成字符串：
{1155_constructive_optimized.cpp}。

优化的 Java 解法输出同样的操作，但把每个顶点的粒子数和三个邻居存在以顶点字母为下
标的固定数组中，而不是装箱字符的映射和由 lambda 建立的列表，并按 4 KB 分块逐字节
读入八个数，而不是用 `Scanner`：{1155_constructive_optimized.java}。

优化的 Rust 解法输出同样的操作，但把每个顶点的粒子数和三个邻居存在以顶点字母为下
标的固定数组中，而不是哈希表，并把每个操作直接写入 `BufWriter`，而不是把全部输出
先拼成字符串：{1155_constructive_optimized.rs}。

优化版 Python 使用固定的立方体棱表和对角顶点之间的路径表，并以预先构建的字节序列批量输出操作。

### 实测改进

优化备选均有 Accepted，但改善 30% 不是独立准入规则。优化
C++ 虽省内存仍未过时间，合格简单版保留。其他四个优化版在
低于 1 MiB 时通过适用当前时间标准。下面配对收益仍是测量。

当前准入使用统一[排名标准](../../RATING_CRITERIA.md)：普通前十/前
15%，或适用时精确编译器小样本参考；低于 1 MiB 只比时间。改善
30% 或单独语言第一名不构成准入条件。保留有意义的教学版本，
不添加优化目标星号。

- `1155_constructive_optimized.cpp`: 时间降低 -106.67%; 内存降低 +75.25%; 基础版本: `1155_constructive.cpp`.

- `1155_constructive_optimized.java`: 时间降低 +40.38%; 内存降低 +88.26%; 基础版本: `1155_constructive.java`.

- `1155_constructive_optimized.rs`: 时间降低 +0.00%; 内存降低 +50.46%; 基础版本: `1155_constructive.rs`.
- `1155_constructive_optimized.py` 用时 0.078 秒，占用 580 KB；基础版本为 0.078 秒和 612 KB。在现行 Python/PyPy 解释器的排名中，时间在 131 个结果中排第 18，内存在 131 个结果中排第 18，基础版本分别排第 18 和第 24。

### 新的已通过版本

以下版本使用统一的[排名标准](../../RATING_CRITERIA.md)，并具有精确源码的 Accepted 证据。此前的性能讨论记录历史提交及快照，不构成另一套现行准入规则。有意义的简单版本及此前不同的实现均保留。

`1155_constructive_optimized.go` 保留映射、边顺序和构造。
fastScan 一次读取全部输入字节并转换 token，替代 fmt.Scan；
fastPrint 仅替代 IMPOSSIBLE 分支的 fmt.Println。两份 Go 源码
仍以相同 bufio.Writer 和四字节切片闭包输出操作。fastPrint
可复用缓冲并未替代操作输出；保留 I 字节输入换取解析开销减少。

Accepted #11328508 (Go 1.14 x64): **0.015 s / 984 KB**. 历史对照: `1155_constructive.go` (Go 1.14 x64) — 0.031 s / 1116 KB (#11281106).

当前 Go 修订仅命名 strconv 整数/浮点转换助手原有的 64 位
宽度。Accepted #11328508（0.015 s / 984 KB）及其名次评价属于
此前字节；本次常量命名仍需新的精确源码 Accepted。操作输出、
构造、基础源码及实质注释保留。

## 各语言说明

- 各版使用二分不变量及沿边消除，但操作序列未必相同。令
  B=H=1、其他为零，简单 Python 选 H-G-F-B，优化 Python 选
  H-D-C-B。两个三步策略均合法；检查器重放验证，不比较输出字节。

## 解答

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1155_constructive.cpp](1155_constructive.cpp) | G++ 13.2 x64 | constructive | O(T+1) | AC | 0.015 s | 404 KB | 11281010 |
| [1155_constructive.go](1155_constructive.go) | Go 1.14 x64 | constructive | O(T+1) | AC | 0.031 s | 1116 KB | 11281106 |
| [1155_constructive.java](1155_constructive.java) | Java 1.8 | constructive | O(T+1) | AC | 0.156 s | 3884 KB | 11281181 |
| [1155_constructive.py](1155_constructive.py) | Python 3.12 x64 | constructive | O(T+1) | AC | 0.078 s | 612 KB | 11281128 |
| [1155_constructive.rs](1155_constructive.rs) | Rust 1.75 x64 | constructive | O(T+1) | AC | 0.015 s | 436 KB | 11281207 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1155_constructive_optimized.cpp](1155_constructive_optimized.cpp) \* | G++ 13.2 x64 | constructive | O(T+1) | AC | 0.031 s | 100 KB | 11307258 |
| [1155_constructive_optimized.java](1155_constructive_optimized.java) | Java 1.8 | constructive | O(T+1) | AC | 0.093 s | 456 KB | 11307261 |
| [1155_constructive_optimized.rs](1155_constructive_optimized.rs) | Rust 1.75 x64 | constructive | O(T+1) | AC | 0.015 s | 216 KB | 11307262 |
| [1155_constructive_optimized.py](1155_constructive_optimized.py) | Python 3.12 x64 | constructive | O(T+1) | AC | 0.078 s | 580 KB | 11323578 |
| [1155_constructive_optimized.go](1155_constructive_optimized.go) | Go 1.14 x64 | constructive | O(T+1) | AC | 0.015 s | 948 KB | 11331195 |

\* Accepted；尚未达到 [RATING_CRITERIA.md](../../RATING_CRITERIA.md) 中的排名目标，可继续优化。
