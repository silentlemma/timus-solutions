# 1433. 四面体

[Timus 1433](https://acm.timus.ru/problem.aspx?space=1&num=1433) · 难度 264 · bruteforce, math

原题作者 Pavel Egorov 与 Stanislav Vasiliev，出自 2006 年 2 月 25 日第七届乌拉尔国立大学个人公开赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

两个同样大小的正四面体，每个面都涂成 R、G、B 或 Y。两者的颜色按同样的顺序列出：
底面、左前面、右前面和后面。若其中一个四面体可以转动成与另一个完全一样，输出
"equal"，否则输出 "different"。

时间限制：1 秒。内存限制：64 MB。

## 输入

两行，每行四个字母。

## 输出

"equal" 或 "different"。

## 评测方式

仓库仅去掉完整输出末尾空白后精确比较。答案为小写 equal 或 different；开头空白、多余词元及其他字符均不通过。这是 exact 模式，不是词元比较。

## 样例

### 样例 1

输入:

```
YGGB
GYGB
```

输出:

```
equal
```

## 解法

转动四面体会置换它的四个面，所有转动恰好给出 12 个偶置换：绕过顶点的轴转动使三个
面循环，绕过两条对棱中点的轴转半圈交换两对面，而奇置换（例如一次对换）则是镜像。
所以枚举四个面的全部 24 种排列，保留逆序数为偶数的，检查其中是否有一个把第一种涂
色变成第二种。`O(1)`。

注意事项：

- 镜像是不同的：四种颜色互不相同时，交换两个面不是转动（测试 03、11）；
- 有重复颜色时，同样颜色的任何排列都相等，因为交换两个同色面可以修正奇偶性
  （测试 05、07、08、12）。

## 优化解法

先比较各颜色的出现次数。C++ 和直接判定的 Python 版本对副本排序。Java 用 26 个计数器记录频数差，并用位掩码检测重复颜色。多重集不同就无法匹配。如果多重集相同且有重复颜色，交换两个同色面即可把奇匹配变为偶匹配。否则每个目标面都对应唯一的原位置。统计这四个下标的逆序数，当且仅当它为偶数时可以匹配。时间和空间均为 O(1)。

## 各语言说明

C++ 和 Java 优化版均检查奇偶性。C++ 用时相同而内存更少，Java 两项指标都降低了。基础表还列出 Python 的两种方法。PyPy 的奇偶性检查比 CPython 的枚举占用更少内存，但用时更长。由于没有可比较的 Rust 提交，Rust 采用定性评估。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1433_bruteforce.cpp](1433_bruteforce.cpp) | G++ 13.2 x64 | bruteforce | O(1) | AC | 0.015 s | 360 KB | 11286216 |
| [1433_bruteforce.go](1433_bruteforce.go) | Go 1.14 x64 | bruteforce | O(1) | AC | 0.031 s | 1084 KB | 11286217 |
| [1433_bruteforce.java](1433_bruteforce.java) | Java 1.8 | bruteforce | O(1) | AC | 0.125 s | 1568 KB | 11286219 |
| [1433_bruteforce.py](1433_bruteforce.py) | Python 3.12 x64 | bruteforce | O(1) | AC | 0.078 s | 440 KB | 11286218 |
| [1433_bruteforce.rs](1433_bruteforce.rs) | Rust 1.75 x64 | bruteforce | O(1) | AC | 0.031 s | 224 KB | 11286220 |
| [1433_math.py](1433_math.py) | PyPy 3.10 x64 | math | O(1) | AC | 0.109 s | 284 KB | 11309683 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1433_math_optimized.cpp](1433_math_optimized.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 112 KB | 11342494 |
| [1433_math_optimized.java](1433_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.093 s | 336 KB | 11342534 |
