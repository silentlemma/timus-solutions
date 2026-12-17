# 1298. 用马步走遍所有格子

[Timus 1298](https://acm.timus.ru/problem.aspx?space=1&num=1298) · 难度 234 · backtracking

原题为民间流传的题目（由 Den Raskovalov 准备），出自 2004 年 3 月 13 日第九届中学生公开团体程序设计竞赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

在 N × N 的棋盘上（1 ≤ N ≤ 8）找一条马的周游路线：由马步组成、恰好经过每个格子一次的路径。按顺序
输出各格（列用字母，行用数字）；若不存在周游，输出 `IMPOSSIBLE`。

时间限制：1 秒。内存限制：64 MB。

## 输入

数 N。

## 输出

N² 个格子，每行一个，或 `IMPOSSIBLE`。

## 评测方式

参考答案标明无解的尺寸。否则检查器要求 N² 行，每行一个互异的合法坐标，并检查相邻两格是否为马步。测试覆盖 1 到 8 的全部尺寸。

## 样例

### 样例 1

输入：

```
2
```

输出：

```
IMPOSSIBLE
```

### 样例 2

输入：

```
6
```

输出：

```
a1
b3
a5
c6
e5
f3
e1
c2
a3
b1
d2
f1
e3
f5
d4
e6
f4
e2
c1
a2
b4
a6
c5
d3
f2
d1
b2
c4
d6
b5
c3
e4
f6
d5
b6
a4
```

## 解法

把每个格子看作顶点，合法马步看作边，令 `V=N²`。基础版从每个起点做
深度优先回溯：标记当前格子并加入路径，尝试所有未访问邻居；分支失败后撤销标记
并移出路径。包含 V 个顶点的路径即所求。所有起点的所有分支都失败才输出无解，
因此完备性与尝试顺序无关。

Warnsdorff 规则先尝试后续未访问邻居更少的格子，只改变顺序，不省略分支。
实践中常很快找到路径，但不保证多项式时间。粗略最坏上界为 `O(V·8^V)` 时间、
`O(V)` 空间：每格最多八个邻居，递归深度不超过 V。允许范围很小（`V≤64`），
下面逐一验证了全部 N 值。

N=1 的答案为 a1；N=2,3,4 的无解由普通完整枚举证明。N=5,6,7,8 的实际
输出提供了完整路径。不要求闭合，起点任意。不能把启发式的实测表现当成渐近证明。

## 优化解法

Java 和 Python 用位掩码表示未访问格与走法。反射和转置保持马步，每个对称类只需尝试一个起点。至少剩两格时，若未访问格诱导子图中存在孤立点，就无法续走。只剩一格时不能据此剪枝。保守时间上界 O(V²·8^V)，V ≤ 64 时占用 O(V) 个有界机器字。

## 各语言说明

Go 优化版跳过已穷举证明无解的 2 至 4 阶棋盘，其余依次尝试起点直至成功。固定走法数组、稳定插入排序和字节缓冲读写减少分配。Java 优化版增量更新度数和孤立格掩码，回溯时恢复，N = 8 时用到 long 的全部 64 位。Python 优化版使用整数掩码。实测 Go 节省内存，Java 缩短时间并节省内存，Python 以略多内存换取更短时间。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1298_backtracking.cpp](1298_backtracking.cpp) | G++ 13.2 x64 | backtracking | O(V·8^V) | AC | 0.015 s | 216 KB | 11284706 |
| [1298_backtracking.go](1298_backtracking.go) | Go 1.14 x64 | backtracking | O(V·8^V) | AC | 0.015 s | 4468 KB | 11284709 |
| [1298_backtracking.java](1298_backtracking.java) | Java 1.8 | backtracking | O(V·8^V) | AC | 0.156 s | 7116 KB | 11284720 |
| [1298_backtracking.py](1298_backtracking.py) | Python 3.12 x64 | backtracking | O(V·8^V) | AC | 0.171 s | 544 KB | 11284718 |
| [1298_backtracking.rs](1298_backtracking.rs) | Rust 1.75 x64 | backtracking | O(V·8^V) | AC | 0.015 s | 244 KB | 11284723 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1298_backtracking_optimized.py](1298_backtracking_optimized.py) | Python 3.12 x64 | backtracking | O(V²·8^V) | AC | 0.062 s | 636 KB | 11308531 |
| [1298_backtracking_optimized.java](1298_backtracking_optimized.java) | Java 1.8 | backtracking | O(V²·8^V) time; O(V) bounded words | AC | 0.078 s | 420 KB | 11341971 |
| [1298_backtracking_parsing_optimized.go](1298_backtracking_parsing_optimized.go) | Go 1.14 x64 | backtracking, parsing | O(V·8^V) | AC | 0.015 s | 804 KB | 11341970 |
