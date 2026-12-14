# 2149. 把 ASCII 鸽子转成整齐的图案

[Timus 2149](https://acm.timus.ru/problem.aspx?space=1&num=2149) · 难度 148 · implementation

原题作者 Kirill Borozdin，出自 2019 年乌拉尔程序设计团体赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

n 只鸽子排成一排（n 为偶数），每只朝左或朝右，用 ASCII 字符画出。当左半边朝一个方向、右半边朝另一个方向，或者偶数位置的鸽子朝一个方向、奇数位置的朝另一个方向时，这一排就是整齐的。求最少需要转身的鸽子数。时间限制 0.5 秒，内存限制 256 MB。

## 输入

n（2 ≤ n ≤ 100），然后是三行、每行 5n − 1 个字符的鸽子图：朝左的鸽子为 `<@..`、`.OO=`、`./\.`，朝右的为 `..@>`、`=OO.`、`./\.`，相邻鸽子之间用一列点隔开。

## 输出

最少的转身次数。

## 评测方式

tests.json 使用 exact：执行器对双方完整输出应用 rstrip() 后比较。忽略末尾空白，但不忽略开头空白、前导零、额外 token 或不同数字写法。输出唯一最小值的普通十进制整数。

## 样例

### 样例 1

输入：

```
10
..@>...@>...@>...@>...@>...@>...@>...@>...@>.<@..
=OO..=OO..=OO..=OO..=OO..=OO..=OO..=OO..=OO...OO=
./\.../\.../\.../\.../\.../\.../\.../\.../\.../\.
```

输出：

```
4
```

### 样例 2

输入：

```
6
<@.....@>.<@.....@>...@>...@>
.OO=.=OO...OO=.=OO..=OO..=OO.
./\.../\.../\.../\.../\.../\.
```

输出：

```
1
```

## 解法

只需要第一行：鸽子和字符均从 0 编号，鸽子 i 朝左当且仅当位置 5i 上的字符是 `<`。检查四个候选整齐图案，分成两对互为相反的图案。统计与"左半边朝左、右半边朝右"不同的鸽子数；与之相反的图案恰好在其余鸽子上不同，所以需要 n 减去这个数。"偶数位置朝左、奇数位置朝右"同理。答案是这四个数中的最小值，用时 O(n)。

I 为输入字节数。完整时间 O(I+n)，规范四行图画为 O(n)。方向计数器只需 O(1) 字，但输入存储另计：基础 C++/Go/Java/Python 保留顶行 O(n)，Rust 保留完整 String O(I)。Python 计数版本保留 bytes 顶行并建立 row[::10] 切片，峰值 O(n)，不是常数。优化 C++ 实际分配 row[500]、row_format[16]，为 O(MAX_N)，MAX_N=100，在本题上限下为常数。优化 Java 使用4096字节读取缓冲和21字节输出数组，工作空间 O(1)，独立于 n。任意开头空白影响读取字节数，不增加鸽子；不能省略读取成本。

第一个自制样例有十只鸽子，最小四次；第二个有六只，末两位置之一破坏某个合适图案，最小一次。两个图画均自行构造并精确保存在测试中。

## 优化解法

C++ 用 scanf 和固定 500 字节行替代 iostream/string，容纳至多 499 字符与 NUL。顶行决定所有朝向；下两行对此计算冗余，尽管中行也表示方向。C++ 读取两行。Java 通过 4096 字节缓冲直接读每个五列块的首字符，避免 Scanner、顶行 String 和格式化数值输出。缓冲可预读下行而无需显式读完。两者保持四个目标的不匹配计数算法。

表中配对显示 C++ 时间相同、内存更少，Java 时间和内存更少。Python 计数恒等式是另一基础算法：设向左总数 L，前半向左数 F，零基偶数位置向左数 E，答案 h−max(|2F−L|,|2E−L|)，h=n/2。两对相反目标的成本分别为 h±(2F−L)、h±(2E−L)。步长切片选隔一个块的首字符。选定 PyPy 比直接 CPython 循环内存更少但时间更多，因此属于教学方案而非更快实现；跨环境测量不能独立证明算法收益。

## 各语言说明

数值审计认可基础 C++、Go、CPython、Rust 和优化 C++、Java。基础 Java 为易读性保留。不同的计数基础 Python 需正确、不必快速排名；直接 CPython 覆盖该语言。采用[统一标准](../../RATING_CRITERIA.md)，含精确编译器小样本参考及内存严格小于 1024 KB 时只计时间。收据各属自身字节和运行环境。

## 解答

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2149_implementation.cpp](2149_implementation.cpp) | G++ 13.2 x64 | implementation | O(I+n) | AC | 0.015 s | 392 KB | 11304075 |
| [2149_implementation.go](2149_implementation.go) | Go 1.14 x64 | implementation | O(I+n) | AC | 0.015 s | 1100 KB | 11295005 |
| [2149_implementation.java](2149_implementation.java) | Java 1.8 | implementation | O(I+n) | AC | 0.125 s | 1576 KB | 11304076 |
| [2149_implementation.py](2149_implementation.py) | Python 3.12 x64 | implementation | O(I+n) | AC | 0.078 s | 412 KB | 11295006 |
| [2149_implementation.rs](2149_implementation.rs) | Rust 1.75 x64 | implementation | O(I+n) | AC | 0.046 s | 240 KB | 11295008 |
| [2149_math.py](2149_math.py) | PyPy 3.10 x64 | math | O(I+n) | AC | 0.125 s | 244 KB | 11323575 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2149_implementation_optimized.cpp](2149_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(I+n) | AC | 0.015 s | 116 KB | 11341076 |
| [2149_implementation_optimized.java](2149_implementation_optimized.java) | Java 1.8 | implementation | O(I+n) | AC | 0.093 s | 360 KB | 11327419 |

