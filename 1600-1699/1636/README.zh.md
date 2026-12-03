# 1636. 去掉失败提交罚时后比较成绩

[Timus 1636](https://acm.timus.ru/problem.aspx?space=1&num=1636) · 难度 61 · implementation

原题作者 Alex Samsonov，出自第十三届乌拉尔国立大学公开团体程序设计锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

两队都解出了相同的十道题。原胜者罚时为T1，亚军为T2；亚军在已解题上的每次罚时提交增加20分钟。给定十个次数，判断去掉这些罚时后亚军是否取胜。平局仍由原胜者获胜。

时间限制：1秒。内存限制：64MB。

## 输入

第一行给出分钟数T1、T2，250≤T1≤T2≤2400。第二行恰含十个非负整数，分别为亚军各题的罚时提交次数。

## 输出

若这些被拒的提交让 亚军 失去第一，输出 `Dirty debug :(`，否则输出 `No chance.`。

## 评测方式

仓库测试精确比较输出记号，记号之间的空白分隔不影响结果。

## 样例

### 样例 1

输入：

```
450 550
1 0 0 2 0 0 0 1 0 1
```

输出：

```
No chance.
```

### 样例 2

输入：

```
450 549
1 0 0 2 0 0 0 1 0 1
```

输出：

```
Dirty debug :(
```

## 解法

从T2中每次减去20分钟。只有结果严格小于T1时亚军才赢；相等保留原顺序。十次求和与一次比较为O(1)算术工作。原始输入长度为I时，解析为O(I)；Python词元数组及Rust整段String占O(I)空间，流式C++/Go/Java保留有界数值状态。

易错点：

- 去掉罚时后相等仍然是输（测试 03），少一分钟就是赢（测试 04）；
- 答案末尾的句点和哭脸都是期望输出的一部分。

在 100 个随机测试上，答案与一个独立的已通过实现一致。

## 优化解法

优化Java从`System.in`逐字节解析，替代`Scanner`。其成对Accepted为0.093秒/368KB，教学版为0.109秒/1600KB：显示时间减少14.7%，内存减少77%。这仅是一对相差约一个计时刻度的测量，不证明每次运行都稳定加速。

`1636_implementation_optimized.py`. 保留严格比较 T2-20*sum(rejections)<T1，相等仍输出 No chance。通过 map 读取整数字节记号，用 sum 直接消费剩下十个次数，避免单独的 attempts 整数列表和解码输入。P=10 个次数时工作量 O(P)，仍有解析记号存储。 独立评测程序在 os._exit(0) 前显式刷新 stdout，跳过常规解释器清理。其自身 Accepted 记录证明内存收益。单独改变退出方式不改进渐近复杂度，运行环境收益也不保证跨平台成立。简单版本保持不变。

与 `1636_implementation.py` 相比：时间 0.078 s → 0.109 s；内存 428 KB → 216 KB。

## 各语言说明

2026年11月18日的历史快照使用其他作者在当时当前编译器上的提交，无编号/日期门槛。保留PyPy版当时时间62/80、内存1/80；这些名次只描述该快照。

各族采用当前统一[排名规则](../../RATING_CRITERIA.md)：普通样本用前十或前15%，精确编译器有1–10个对手时改用文档中的参考提交/刻度规则。排除低于0.015秒的对手，只对我方时间设置下限；我方内存严格低于1024KB时只比较时间。30%提升及独立第一名要求不是准入规则，没有对手不能证明数值达标。

当前缓存中C++、Go、Rust、教学CPython达标，优化Java覆盖Java。较慢的保留PyPy虽Accepted，时间仍未达标，原星号保留。Python即使用惰性整数转换、不建单独次数列表，分词仍占O(I)空间；os._exit前刷新仅用于保留这个独立程序的输出。简单Java为清晰性保留，无需达到优化速度目标。七份源码和实际编译器/Accepted/时间/内存配对均不变。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1636_implementation.cpp](1636_implementation.cpp) | G++ 13.2 x64 | implementation | O(1) | AC | 0.015 s | 116 KB | 11303772 |
| [1636_implementation.go](1636_implementation.go) | Go 1.14 x64 | implementation | O(1) | AC | 0.031 s | 1064 KB | 11288447 |
| [1636_implementation.java](1636_implementation.java) | Java 1.8 | implementation | O(1) | AC | 0.109 s | 1600 KB | 11288449 |
| [1636_implementation.py](1636_implementation.py) | Python 3.12 x64 | implementation | O(1) | AC | 0.078 s | 428 KB | 11288448 |
| [1636_implementation.rs](1636_implementation.rs) | Rust 1.75 x64 | implementation | O(1) | AC | 0.015 s | 244 KB | 11303773 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1636_implementation_optimized.java](1636_implementation_optimized.java) | Java 1.8 | implementation | O(1) | AC | 0.093 s | 368 KB | 11303765 |
| [1636_implementation_optimized.py](1636_implementation_optimized.py) \* | PyPy 3.10 x64 | implementation | O(P), P=10 | AC | 0.109 s | 216 KB | 11325073 |

\* Accepted；尚未达到排名目标，该版本仍有优化空间。
