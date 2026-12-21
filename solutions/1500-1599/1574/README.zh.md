# 1574. 括号串的合法循环移位数

[Timus 1574](https://acm.timus.ru/problem.aspx?space=1&num=1574) · 难度 353 · strings

原题作者 Alexander Toropov，出自 2007 年 10 月第十四届斯维尔德洛夫斯克州中学生团体程序设计公开赛（USU Junior Contest）。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

给定长度1 ≤ n ≤ 100000的非空圆括号串，统计旋转后正确的循环切点。正确序列的左右括号总数相同，且每个前缀的左括号数不少于右括号数。0…n−1的不同切点分别计数，即使得到相同字符串。

时间限制：1秒。内存限制：64 MB。

## 输入

一行括号。

## 输出

这样的移位个数。

## 评测方式

仓库测试比较完整输出文本，仅忽略末尾空白。应保留有意义的空格、换行、大小写及标点。

## 样例

### 样例 1

输入:

```
)((())
```

输出:

```
1
```

### 样例 2

输入:

```
(())(())
```

输出:

```
2
```

### 样例 3

输入:

```
(()())
```

输出:

```
1
```

## 解法

设p(j)为前j个字符的平衡值，p(0)=0。旋转不改变总平衡，p(n)≠0时答案为零。假设p(n)=0，在i个字符后切开，0≤i<n。旋转前缀长t时，若t≤n−i，平衡为p(i+t)−p(i)；越过原串末尾后为p(n)−p(i)+p(i+t−n)=p(i+t−n)−p(i)。越界时对应的原前缀下标不同，但都与p(i)比较。因此所有旋转前缀非负，当且仅当p(i)为全局最小值。

统计p(0),…,p(n−1)的最小值次数，或等价统计p(1),…,p(n)：p(0)=p(n)对应同一切点，只取一次。可在线维护最小值与次数，时间O(n)。简单C++/Go/Java已这样做，但保留O(n)输入字符串，数值状态O(1)；简单Python和Rust建立O(n)前缀数组。独立缓冲版流式处理而不保留n项数组，Java块16384字节，Python块4096字节。

- 像 `(())(())` 这样的行通过两个不同的移位得到同一个正确的行，两个都算（第二个样例）；
- 移动零个字符也算（第三个样例）；
- 不平衡的行答案只能是 0，即使某个移位让所有平衡值都非负（测试 04、05）。

## 优化解法

C++、Go 和 Rust 版本在读入时统计最小前缀平衡值的出现次数。遇到更小的平衡值时将计数重置为 1。统计长度从 1 到 n 的前缀。总平衡值为零时，完整前缀代替空前缀，两者对应同一个循环切分点。C++ 使用带缓冲的标准输入，Go 读取定长块，Rust 直接使用标准输入缓冲区。时间 O(n)，额外空间 O(1)。

与表中的基础版本相比，本次记录有以下差异。相差一个计时刻度不能证明稳定加速。

- **C++** — 耗时更短，内存更少。
- **Go** — 时间相同，内存更少。
- **Rust** — 耗时更短，内存更少。
- **Java** — 时间相同，内存更少。
- **Python** — 时间相同，内存更少。

## 各语言说明

C++ 按 16 KiB 分块读取。Java 和 Python 优化版也分块处理，无需保存整行或前缀数组。Python 在立即退出前刷新输出。最终余额非零则无合法切点。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1574_strings.cpp](1574_strings.cpp) | G++ 13.2 x64 | strings | O(n) | AC | 0.046 s | 484 KB | 11344196 |
| [1574_strings.go](1574_strings.go) | Go 1.14 x64 | strings | O(n) | AC | 0.031 s | 1768 KB | 11344198 |
| [1574_strings.java](1574_strings.java) | Java 1.8 | strings | O(n) | AC | 0.109 s | 1180 KB | 11344202 |
| [1574_strings.py](1574_strings.py) | Python 3.12 x64 | strings | O(n) | AC | 0.093 s | 5140 KB | 11344204 |
| [1574_strings.rs](1574_strings.rs) | Rust 1.75 x64 | strings | O(n) | AC | 0.046 s | 2052 KB | 11344209 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1574_strings_optimized.cpp](1574_strings_optimized.cpp) | G++ 13.2 x64 | strings | O(n) | AC | 0.015 s | 92 KB | 11326997 |
| [1574_strings_optimized.go](1574_strings_optimized.go) | Go 1.14 x64 | strings | O(n) | AC | 0.031 s | 824 KB | 11310380 |
| [1574_strings_optimized.rs](1574_strings_optimized.rs) | Rust 1.75 x64 | strings | O(n) | AC | 0.015 s | 208 KB | 11310379 |
| [1574_strings_optimized.java](1574_strings_optimized.java) | Java 1.8 | strings | O(N) time; O(1) auxiliary space | AC | 0.109 s | 560 KB | 11327330 |
| [1574_strings_optimized.py](1574_strings_optimized.py) | Python 3.12 x64 | strings | O(N) time; O(B) buffer space | AC | 0.093 s | 660 KB | 11344211 |
