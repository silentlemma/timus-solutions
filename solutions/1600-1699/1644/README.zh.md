# 1644. 有保证的最小单调阈值

[Timus 1644](https://acm.timus.ru/problem.aspx?space=1&num=1644) · 难度 100 · implementation

原题作者 Alexey Samsonov，出自 2008 年 10 月的乌拉尔国立大学中学生竞赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

未知的整数数量单调布尔规则在2为假、10为真。每条观察给出3到9的数量及标签：`hungry`为假，`satisfied`为真。求对所有符合观察的单调规则都保证为真的最小数量；无一致规则则报告矛盾。观察可重复，n可为零。

时间限制：1秒。内存限制：64MB。

## 输入

首行整数n，0≤n≤100。随后n行各含3到9的整数数量及`hungry`或`satisfied`之一。

## 输出

一定能吃饱的最少核桃数，或 `Inconsistent`。

## 评测方式

仓库使用`judging: tokens`：一个拼写精确的十进制整数词元或区分大小写的`Inconsistent`。忽略首尾空白；额外/缺失词元、前导零、小数点及不同单词失败。输出必须是保证上界，而非任一可能阈值。无观察时阈值3..10皆可能，答案为10。

## 样例

### 样例 1

输入：

```
3
4 hungry
8 satisfied
6 hungry
```

输出：

```
8
```

### 样例 2

输入：

```
2
7 satisfied
7 hungry
```

输出：

```
Inconsistent
```

## 解法

取“饿”的最大数量（从 2 开始）和“饱”的最小数量（从 10 开始）。当且仅当后者更大时，记录与一个单调
阈值相符；此时答案就是“饱”的最小数量，因为更少的数量从未被证明能吃饱。否则输出 `Inconsistent`。
`O(n)`。

易错点：

- 没有记录时答案是 10（测试 03），只有“饿”的记录时答案仍是 10（测试 04）；
- 同一数量既记为饿又记为饱就是矛盾（测试 06）。

在 180 组随机记录上，答案与一个独立的已通过实现一致。

等价地，枚举符合记录的3到10各阈值：其中最大者才是在所有可能情况都足够的最小数量。第一例阈值7、8均可，故7无保证，答案为8。

## 优化解法

Java 保存饥饿量的最大值和饱腹量的最小值，初值为 2 和 10。使用固定输入、输出和数字数组，按有效判断的首字母识别并消耗其余字节。一旦 hungry≥full，矛盾不会消失，可以立即回答。

Python 用迭代器读取恰好 n 对数量和判断字节，不创建两个步长切片。仍保留拆分输入：I 个输入字节需 O(I) 存储，极值自身需 O(1)。在 os._exit(0) 前刷新 stdout。保留基础版本。

C++ C++ 优化版用scanf、十字节char数组和`%9s`；satisfied九字符加终止符恰好可容纳。首字母区分两个合法词。

## 各语言说明

基础C++/Go/Java随观察读取仅保存两个界及通用I/O设施。基础Python保存切分字符串及两个步长引用列表切片，Rust保存输入String和Vec<&str>，空间O(I+n)。Python替代版移除切片，仍保存切分字节输入。观察工作O(n+1)，包括n=0；原始读取另计O(I)。

易读基础实现已为 Rust 提供满足标准且源代码已验证的语言族覆盖，因此这些语言族不需要额外快速文件。表格保留每个剩余实现自己的Accepted及成对测量。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1644_implementation.cpp](1644_implementation.cpp) | G++ 13.2 x64 | implementation | O(n) | AC | 0.015 s | 388 KB | 11303499 |
| [1644_implementation.go](1644_implementation.go) | Go 1.14 x64 | implementation | O(n) | AC | 0.031 s | 1084 KB | 11288487 |
| [1644_implementation.java](1644_implementation.java) | Java 1.8 | implementation | O(n) | AC | 0.125 s | 1708 KB | 11288489 |
| [1644_implementation.py](1644_implementation.py) | Python 3.12 x64 | implementation | O(n) | AC | 0.109 s | 444 KB | 11288488 |
| [1644_implementation.rs](1644_implementation.rs) | Rust 1.75 x64 | implementation | O(n) | AC | 0.015 s | 220 KB | 11288490 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1644_implementation_optimized.cpp](1644_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(n) | AC | 0.015 s | 128 KB | 11303768 |
| [1644_implementation_optimized.java](1644_implementation_optimized.java) | Java 1.8 | implementation | O(N) time; O(1) auxiliary space | AC | 0.109 s | 368 KB | 11336009 |
| [1644_implementation_optimized.py](1644_implementation_optimized.py) | Python 3.12 x64 | implementation | O(n) time; O(I) space | AC | 0.078 s | 736 KB | 11327032 |
