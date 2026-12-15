# 1864. 按果汁余量分配补偿

[Timus 1864](https://acm.timus.ru/problem.aspx?space=1&num=1864) · 难度 177 · math

原题为民间流传的题目（由 Daniil Ayzenshteyn 准备），出自 2011 年乌拉尔联邦大学开放团体程序设计锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

n 位朋友各买 aᵢ 升果汁，与没有买果汁的主人平分。主人按每个人超出自己份额的供给量分配 100 卢布。求每人所得，分别向下取整。

时间限制：1.0 秒。内存限制：64 MB。

## 输入

第一行是整数 n（2 ≤ n ≤ 100）。第二行是 n 个整数 aᵢ（0 ≤ aᵢ ≤ 100），总和为正。

## 输出

按输入顺序在一行输出 n 个整数金额。

## 评测方式

仓库测试精确比较输出记号，记号之间的空白分隔不影响结果。

## 样例

### 样例 1

输入：

```
4
9 6 1 4
```

输出：

```
71 28 0 0
```

### 样例 2

输入：

```
2
6 9
```

输出：

```
20 80
```

## 解法

设总量 S，每人包括 主人 喝 c=S/(n+1)。朋友 i 替他人提供 max(0,a_i-c) 升，100卢布按这些正量分配。乘以 n+1 得整数贡献 e_i=max(0,a_i(n+1)-S)，答案 floor(100 e_i/D)，D=sum(e_i)。截断负值前总和为 S>0，故 D≥S>0，无除零。分别向下取整可剩余钱，不应强迫结果总和为100。

简单 C++/Go/Java/Rust 只算一次 S、贡献、公共分母，时间 O(n)，数组/向量与保留输出需 O(n) 辅助空间。简单 Python 在生成器中为每个答案重算 sum(over)，n次长度n的和导致 O(n²)，存储仍 O(n)；保留此正确教学版本。Python 与简单 Rust 整读输入，峰值 O(n+I)，读取 I 字节需 O(I) 时间。数值受题面限制，按固定字长分析。

S≤10000、a_i(n+1)≤10100、每贡献≤10100、D≤(n+1)S≤1010000，分子100 e_i≤1010000，均适合有符号32位，i64也安全。e_i≤D，故输出0..100；零购买及购买恰等于消费都得零。

自制首例 S=20，五个人各喝4，正盈余5和2升，金额 floor(500/7)=71、floor(200/7)=28，另两人零，剩一卢布。次例 S=15，每人5，盈余1和4给20和80。主人 也喝，不能省去他。

## 优化解法

快速 Python 在分配前只计算一次权重之和，将计算时间从 O(n²) 降至 O(n)。立即退出之前先刷新流缓冲区。空间仍为 O(n+I)。C++ 使用两个容量为 100 的定长数组。Go 和 Java 在购买量数组中写入权重并直接输出字节。每份金额最多三位数加一个分隔符。三种版本均为线性时间。给定容量下 C++ 的数组空间为常量，Go 和 Java 使用 O(n)。

## 各语言说明

比较时，低于 0.015 秒的记录按 0.015 秒计算。因此两个 C++ 版本的比较时间相同，定长数组版本占用的内存更少。两个 Go 版本的实测时间相同，按字节读写的版本更省内存。Java 的两项指标均有改善。Python 用更多内存换取更快的速度。Rust 基础版已满足标准。

## 解答

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1864_math.cpp](1864_math.cpp) | G++ 13.2 x64 | math | O(n) time; O(n) space | AC | 0.001 s | 180 KB | 11341478 |
| [1864_math.go](1864_math.go) | Go 1.14 x64 | math | O(n) time; O(n) space | AC | 0.031 s | 1096 KB | 11341482 |
| [1864_math.java](1864_math.java) | Java 1.8 | math | O(n) time; O(n) space | AC | 0.156 s | 1680 KB | 11341485 |
| [1864_math.py](1864_math.py) | Python 3.12 x64 | math | O(n²) time; O(n+I) space | AC | 0.078 s | 388 KB | 11341490 |
| [1864_math.rs](1864_math.rs) | Rust 1.75 x64 | math | O(n) time; O(n+I) space | AC | 0.015 s | 228 KB | 11341496 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1864_math_optimized.cpp](1864_math_optimized.cpp) | G++ 13.2 x64 | math | O(n) time; O(1) space | AC | 0.015 s | 112 KB | 11341501 |
| [1864_math_optimized.java](1864_math_optimized.java) | Java 1.8 | math | O(n) time; O(n) space | AC | 0.078 s | 360 KB | 11341502 |
| [1864_math_parsing_implementation_optimized.py](1864_math_parsing_implementation_optimized.py) | Python 3.12 x64 | math, parsing, implementation | O(n) time; O(n+I) space | AC | 0.062 s | 656 KB | 11341507 |
| [1864_parsing_optimized.go](1864_parsing_optimized.go) | Go 1.14 x64 | parsing | O(n) time; O(n) space | AC | 0.031 s | 800 KB | 11341511 |
