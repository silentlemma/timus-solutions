# 1355. 最长的逐项倍数链

[Timus 1355](https://acm.timus.ru/problem.aspx?space=1&num=1355) · 难度 212 · number_theory

原题作者 Aleksandr Bikbaev，出自 2005 年 3 月中学生锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

酒馆用正整数编号，从酒馆 n 只能走到编号为 n 的倍数的酒馆。路线从酒馆 a 出发，必须到达酒馆 b，途中每个酒馆
（包括 a 和 b）都喝一杯麦酒。对 T ≤ 20 组 1 ≤ a, b ≤ 10⁹，输出最多能喝几杯，若到不了 b 则输出 0。

时间限制：1 秒。内存限制：64 MB。

## 输入

第一行是整数 T（0 ≤ T ≤ 20）。接下来 T 行每行有两个整数 a 和 b（1 ≤ a, b ≤ 10⁹）。

## 输出

T 行答案。

## 评测方式

检查器按顺序比较答案词元，忽略空白分隔符的差异。

## 样例

### 样例 1

输入：

```
5
8 26
5 40
7 567
6 6
9 18
```

输出：

```
0
4
5
1
2
```

## 解法

路线上每个数都整除下一个数，所以只有 a 整除 b 时才能到达 b。此时每一步都把编号乘上一个大于 1 的因子，所有因子
的乘积为 q = b / a。要经过尽量多的酒馆，每个因子都应是素数，于是步数为 Ω(q)，即 q 按重数计的素因子个数。答案
是 1 + Ω(q)，把酒馆 a 本身也算上。

用试除法试到 √q ≤ 31 623 即可求出 Ω(q)。`O(T · √Q)`。

注意事项：

- a = b 时喝一杯，而不是零杯（样例）；
- b 小于 a 或不是 a 的倍数时答案为 0（测试 04）；
- T 可以为 0，此时不输出答案（测试 02）；
- q = 2²⁹ 和 q = 3·2²⁸ 均可达到最多的 29 步，共 30 杯（测试 03）。若要走 30 步，则必须有 q ≥ 2³⁰ > 10⁹。

## 优化解法

Python 先求 q 与不超过 1000 的所有质数之积的最大公约数，其中每个小质因子只出现一次。分解该公约数，并从 q 中除尽每个因子。由于 1000³ 已达到上界，余数最多还有两个质因子。余数为 1 时无需增加计数，在 2 到 10⁶ 之间则为质数。更大的合数必有 1001 到 31622 之间的质因子，用第二个质数乘积求最大公约数即可区分一个或两个因子。

## 各语言说明

令 Q 为最大的整数比，没有则取 1。试除耗时 O(T√Q)。同目录的 Python 筛法生成器给出固定乘积，分解无平方因子的最大公约数只需试到 P = 1000。每对计算重数需 O(log Q)。Python 用更多内存换取较短时间。Rust 保留试除，使用常量工作空间的逐字节输入输出，同样用时下内存更少。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1355_number_theory.cpp](1355_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(T·√Q) | AC | 0.015 s | 132 KB | 11285268 |
| [1355_number_theory.go](1355_number_theory.go) | Go 1.14 x64 | number_theory | O(T·√Q) | AC | 0.015 s | 1100 KB | 11285270 |
| [1355_number_theory.java](1355_number_theory.java) | Java 1.8 | number_theory | O(T·√Q) | AC | 0.078 s | 448 KB | 11285272 |
| [1355_number_theory.py](1355_number_theory.py) | Python 3.12 x64 | number_theory | O(T·√Q) | AC | 0.109 s | 392 KB | 11285271 |
| [1355_number_theory.rs](1355_number_theory.rs) | Rust 1.75 x64 | number_theory | O(T·√Q) | AC | 0.015 s | 212 KB | 11285273 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1355_number_theory_math_optimized.py](1355_number_theory_math_optimized.py) | Python 3.12 x64 | number_theory, math | O(T*(P+log Q)) bounded arithmetic, P=1000 | AC | 0.078 s | 576 KB | 11341772 |
| [1355_number_theory_optimized.rs](1355_number_theory_optimized.rs) | Rust 1.75 x64 | number_theory | O(T·√Q) time, O(1) space | AC | 0.015 s | 44 KB | 11325504 |
