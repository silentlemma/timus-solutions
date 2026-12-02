# 1197. 一个孤立的马能攻击多少格

[Timus 1197](https://acm.timus.ru/problem.aspx?space=1&num=1197) · 难度 28 · implementation

原题为民间流传的题目，出自 2002 年 3 月 2 日第五届中学生团体程序设计锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

棋盘上只有一个马。对给出的 `N ≤ 64` 个格子中的每一个，求马在那里能攻击到棋盘
上的多少个格子。

时间限制：1 秒。内存限制：64 MB。

## 输入

首行为 N，1 ≤ N ≤ 64。接下来 N 行各给一个棋格：小写列字母 a–h 后接行数字 1–8。

## 输出

对每个格子，在单独一行输出被攻击的格子数。

## 评测方式

仓库测试精确比较答案词元，忽略空格与换行。题目仍要求每个查询结果单独一行；词元检查器本身不强制该排版。

## 样例

### 样例 1

输入：

```
4
b1
c2
h8
e5
```

输出：

```
3
6
2
8
```

## 解法

马有八种可能的跳法：朝一个方向走两格，再横向走一格。把八种都试一遍，统计落在
棋盘内的个数。`O(N)`。

注意事项：

- 在边上或角上只有一部分跳法留在棋盘内，所以每一跳的两个坐标都要检查；
- 字母是列、数字是行，不过棋盘是对称的，弄反了也不影响答案。

答案已在全部 64 个格子上与另一份独立解答比对。

## 优化解法

`1197_implementation_optimized.java`. Java 仍计数八种马步，但分解独立的坐标轴选择。oneX/twoX 分别为横向一格、两格的合法方向数，oneY/twoY 同理。答案为 `oneX * twoY + twoX * oneY`，两类步形不重叠。这样去掉步形循环与二维数组，不使用棋盘答案表。256 字节缓冲区直接读取坐标；答案均为一位数字，含换行的输出数组恰为 2*N 字节。时间 O(N)，答案存储 O(N)，其余状态固定。保留易读的枚举教学版。

精确源码 Java 1.8 Accepted #11327340 为 0.078 s / 192 KB；2026-11-20 保存比较为时间 82/745、内存 1/745。低于 1024 KB 按统一时间标准通过，无独立第一名规则或 Java 标记。较早 #11303722 是历史指标对 0.109 s / 296 KB，不是当前表格测量。

- `1197_implementation_optimized.java`: 0.078 s / 192 KB; 保留教学基础版 `1197_implementation.java`: 0.093 s / 1576 KB.

优化的 C++ 解法用 `getchar` 代替 `iostream` 读入，并且不用表来数跳法。
一次跳跃把一个坐标移动 1，另一个移动 2，方向各自任选，两个坐标的选择互相独立；
所以答案是 `ways(x, 1) · ways(y, 2) + ways(x, 2) · ways(y, 1)`，其中 `ways(p, s)`
表示 `p - s` 和 `p + s` 中有几个仍在棋盘上。内存为 84 KB，而不是 396 KB，
时间不变。

## 各语言说明

采用统一[排名标准](../../RATING_CRITERIA.md)。精确源码缓存中两份 C++、两份 Go、优化 Java、基础 Python、Rust 通过。基础 Java 未过数值门槛，仍教学保留且不标星；查表 PyPy 未过时间门槛，保留标记。低于 1024 KB 只计时间；1072 KB 的基础 Go 需两项。Go 对六个精确版本对手采用参照比较。Rust 无精确版本对手，回退全部 Rust 版本。低于 0.015 s 的对手排除；自身更小时间只在比较时取下限，保留表格原始值。无独立第一名或 30% 改进标准。

- 简单解法都把八种跳法放在表里循环处理。

把每个棋盘坐标读入两个字节的数组，并用字节缓冲区输出可行步数。通过的提交 11301829 用时 0.001 秒、占用 908 KB；简单版用时 0.015 秒、占用 1072 KB。

查找固定棋盘的步数表，由 1197_math_table.py 根据合法马步生成。直接读取输入字节，刷新答案后调用 os._exit(0)，跳过解释器清理。通过的提交 11324662 用时 0.093 秒、占用 200 KB；简单版用时 0.046 秒、占用 328 KB。记录的运行时间高于简单版。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1197_implementation.cpp](1197_implementation.cpp) | G++ 13.2 x64 | implementation | O(N) | AC | 0.001 s | 396 KB | 11283494 |
| [1197_implementation.go](1197_implementation.go) | Go 1.14 x64 | implementation | O(N) | AC | 0.015 s | 1072 KB | 11283496 |
| [1197_implementation.java](1197_implementation.java) | Java 1.8 | implementation | O(N) | AC | 0.093 s | 1576 KB | 11283500 |
| [1197_implementation.py](1197_implementation.py) | Python 3.12 x64 | implementation | O(N) | AC | 0.046 s | 328 KB | 11283499 |
| [1197_implementation.rs](1197_implementation.rs) | Rust 1.75 x64 | implementation | O(N) | AC | 0.015 s | 216 KB | 11283504 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1197_implementation_optimized.cpp](1197_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(N) | AC | 0.001 s | 84 KB | 11303578 |
| [1197_implementation_optimized.java](1197_implementation_optimized.java) | Java 1.8 | implementation | O(N) time; O(N) answer space | AC | 0.078 s | 192 KB | 11327340 |
| [1197_implementation_optimized.go](1197_implementation_optimized.go) | Go 1.14 x64 | implementation | O(N) | AC | 0.001 s | 908 KB | 11301829 |
| [1197_math.py](1197_math.py) \* | PyPy 3.10 x64 | math | O(N) | AC | 0.093 s | 200 KB | 11324662 |

\* 查表 PyPy 的 0.093 s 未过当前时间门槛；基础 CPython 的 0.046 s 通过。
