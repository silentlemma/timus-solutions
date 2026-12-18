# 1295. 用模幂计算末尾十进制零

[Timus 1295](https://acm.timus.ru/problem.aspx?space=1&num=1295) · 难度 151 · number_theory

原题作者 Den Raskovalov，出自 2004 年 3 月 13 日第九届中学生公开团体程序设计竞赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

当 1 ≤ n ≤ 300 000 时，十进制数 1ⁿ + 2ⁿ + 3ⁿ + 4ⁿ 末尾有几个零？

时间限制：0.5 秒。内存限制：64 MB。

## 输入

一个整数 n，`1 ≤ n ≤ 300000`。

## 输出

末尾零的个数。

## 评测方式

仓库测试精确比较输出记号，记号之间的空白分隔不影响结果。

## 样例

### 样例 1

输入：

```
8
```

输出：

```
0
```

### 样例 2

输入：

```
7
```

输出：

```
2
```

## 解法

n 最大时这个和超过 180 000 位，但末尾零的个数受其中 2 的幂次限制。设 S = 1ⁿ + 2ⁿ + 3ⁿ + 4ⁿ。

- n = 1：S = 10，一个零。
- n 为偶数：1ⁿ + 3ⁿ ≡ 1 + 1 = 2 (mod 4)，而 2ⁿ、4ⁿ 是 4 的倍数，所以 S 能被 2 整除但不能被 4
  整除。
- n 为奇数且 n ≥ 3：3ⁿ ≡ 3 (mod 8)，所以 1ⁿ + 3ⁿ ≡ 4 (mod 8)，而 2ⁿ 和 4ⁿ 是 8 的倍数；S 能被
  4 整除但不能被 8 整除。

因此 S 末尾不会有三个零，一切由 S mod 100 决定：为 0 时两个零，末位为 0 时一个零，否则没有。
四个幂模 100 的值用快速幂求出。`O(log n)`。

实际上答案只取决于 n mod 20：n 被 4 整除时为 0，n 模 4 余 3 或模 20 余 5 时为 2，其余为 1。
解法直接计算，而不依赖这张表。

注意事项：

- n 模 4 余 1 时通常只有一个零，但 n = 5、25、… 有两个（测试 05 和 06）；
- 完整的和可以用高精度构造，但完全没有必要：只有最后两位重要。

对 3000 以内的每个 n，结果都与高精度精确和比较过。

直接公式中，和模 5 非零当且仅当 n 被 4 整除，此时无末尾零。偶数 n 不被 4 整除时恰含一个因子二，因此一个零。奇数 n≥3 时，以 4=(5−1)、3=(5−2) 展开模 25 得 S≡5n(1+2^(n−1))。n≡3 mod4 时括号模 5 为零；n≡1 mod4 时为二，须 n≡0 mod5，即 n≡5 mod20。结合模 8 的上界，恰这些奇数情况有两个零。n=1 单独得一个。由此证明闭式，无需嵌入答案序列。

## 优化解法

Java 用已证同余公式替代模幂：n mod4=0 得零，n mod4=3 或 n mod20=5 得二，否则一。直接十进制读入、固定答案字节避免 Scanner 与通用格式化。算术、标量状态 O(1)，另有 O(I) 输入扫描。旧的缓冲模幂适配器连注释私下归档，易读 Scanner 模幂保留。

Python 保持模 100 证明，直接计算三个内置模幂而非对底数生成器迭代，直接退出前刷新输出。仍为 O(log n) 有界模运算、O(1) 数值状态另计输入；不构造巨大幂，也不改善渐近算法。选定 CPython 比基础版时间少但内存多，两者都低于内存豁免阈值。Go 保留模幂，以十进制转换和可复用输出缓冲替代 fmt，保留完整小输入。其配对时间相同、内存更少。测量属于所列环境中的完整程序。

## 各语言说明

数值审计认可基础 C++、Rust 和保留优化 Java、Go、CPython。基础 Go、Java、Python 为易读性保留，无需自身快速排名。当前实现行包含精确源码 Accepted 配对，不混入历史环境。准入采用[统一标准](../../RATING_CRITERIA.md)，时间与内存成对属于各自源码和运行环境。候选内存严格小于 1024 KB 时只计时间。基础版为正确性和易读性保留；已达标基础版可覆盖语言而无需复制。不同环境及一个时钟刻度并不证明因果性的算法加速。

## 解答

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1295_number_theory.cpp](1295_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(log n) | AC | 0.015 s | 128 KB | 11284634 |
| [1295_number_theory.go](1295_number_theory.go) | Go 1.14 x64 | number_theory | O(log n) | AC | 0.031 s | 1080 KB | 11284638 |
| [1295_number_theory.java](1295_number_theory.java) | Java 1.8 | number_theory | O(log n) | AC | 0.125 s | 1600 KB | 11284648 |
| [1295_number_theory.py](1295_number_theory.py) | Python 3.12 x64 | number_theory | O(log n) | AC | 0.093 s | 464 KB | 11284644 |
| [1295_number_theory.rs](1295_number_theory.rs) | Rust 1.75 x64 | number_theory | O(log n) | AC | 0.046 s | 240 KB | 11284651 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1295_math_optimized.java](1295_math_optimized.java) | Java 1.8 | math | O(1) arithmetic/storage + decimal input | AC | 0.078 s | 340 KB | 11327403 |
| [1295_number_theory_optimized.py](1295_number_theory_optimized.py) | Python 3.12 x64 | number_theory | O(log n) | AC | 0.062 s | 660 KB | 11327024 |
| [1295_number_theory_optimized.go](1295_number_theory_optimized.go) | Go 1.14 x64 | number_theory | O(log n) | AC | 0.031 s | 932 KB | 11331007 |

