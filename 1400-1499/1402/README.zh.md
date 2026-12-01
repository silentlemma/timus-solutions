# 1402. 鸡尾酒

[Timus 1402](https://acm.timus.ru/problem.aspx?space=1&num=1402) · 难度 130 · combinatorics

原题作者 Sergey Pupyrev，出自 2005 年 10 月 15 日第十二届斯维尔德洛夫斯克州中学生团体程序设计锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

鸡尾酒由 N ≤ 21 种饮料中的两种或更多种调成，每种至多用一次，且饮料的顺序不
同算不同的鸡尾酒。求不同鸡尾酒的数目。

时间限制：1 秒。内存限制：64 MB。

## 输入

数 N（1 ≤ N ≤ 21）。

## 输出

鸡尾酒的数目。

## 评测方式

仓库测试比较完整输出文本，仅忽略末尾空白。应保留有意义的空格、换行、大小写及标点。

## 样例

### 样例 1

输入:

```
3
```

输出:

```
12
```

## 解法

k 种饮料的鸡尾酒就是从中有序地选出 k 种不同的饮料，共有
N·(N − 1)·…·(N − k + 1) 种。对 k 从 2 到 N 求和，每个乘积由上一个得到。
`O(N)`。

注意事项：

- 只有一种饮料时没有鸡尾酒（测试 02）；
- N = 21 时答案约为 1.4·10²⁰，超过 64 位，所以解答使用 128 位整数或大整数
  （测试 07）。

测试按精确比较判定。

## 优化解法

`1402_combinatorics_optimized.py`. 保留逐步下降阶乘：ways 初始为 N，对 k=2..N 乘 N-k+1 并累加到 total。无需阶乘表或重算每个乘积即可计有序选择，N=1 正确得零。N<=21 下为 O(N) 次有界宽度算术和 O(1) 整数槽。 使用同一精确 Python 整数递推和字节输入，不声称改变组合公式。 独立评测程序在 os._exit(0) 前显式刷新 stdout，跳过常规解释器清理。其自身 Accepted 记录证明内存收益。单独改变退出方式不改进渐近复杂度，运行环境收益也不保证跨平台成立。简单版本保持不变。

与 `1402_combinatorics.py` 相比：时间 0.078 s → 0.125 s；内存 388 KB → 244 KB。

`1402_combinatorics_optimized.rs`. 保留逐步下降阶乘：ways 初始为 N，对 k=2..N 乘 N-k+1 并累加到 total。无需阶乘表或重算每个乘积即可计有序选择，N=1 正确得零。N<=21 下为 O(N) 次有界宽度算术和 O(1) 整数槽。 保留 u128，因为21种饮料的答案超过64位。固定39字节十进制缓冲可容纳任意 u128，保守总量上界21*21! 远低于其上限。 Rust 版本通过 C 运行库读写，不保留解码后的输入 String，也不构造格式化的输出 String。保留简单版本及其 Accepted。

与 `1402_combinatorics.rs` 相比：时间 0.031 s → 0.062 s；内存 232 KB → 56 KB。

优化的 C++ 解法仍用 128 位整数求和，但把各位数字从后往前写进一个 23 个字符的固定
数组，而不是逐个插到 `std::string` 的开头：因为 `N ≤ 21`，答案小于
21·21! < 10²²，22 位数字加上结尾的零总能放下。不用 `<string>`，程序本身就不在堆
上分配内存：{1402_combinatorics_optimized.cpp}。

优化的 Java 解法直接从 `System.in` 逐字节读入 N，而不是创建 `Scanner`，后者的正
则表达式和区域设置数据比至多二十次乘法本身还费资源；求和仍用 `BigInteger`：
{1402_combinatorics_optimized.java}。

### 实测改进

以下成对降低比例是历史观察，不是准入规则。C++ 原始 Accepted 时间 0.015 s 与 0.001 s 对应降低 93.33%；按规则将自己的时间下限设为 0.015 s 后，两者均为 0.015 s，规范化降低为零。保留两项原始测量。负值表示开销增加，简单源代码不变。

- `1402_combinatorics_optimized.cpp`: 时间降低 +93.33%; 内存降低 +48.94%; 基础版本: `1402_combinatorics.cpp`.

- `1402_combinatorics_optimized.java`: 时间降低 +0.00%; 内存降低 +73.70%; 基础版本: `1402_combinatorics.java`.

## 各语言说明

所有语言遵循统一[标准](../../RATING_CRITERIA.md)。仅严格低于 1024 KB 时不比较内存，恰为 1024 KB 须比较两项。排除快于 0.015 s 的对手，仅自己的时间设下限。常规样本要求前十或前 15%，同值并列，百分位门槛向上取整；相同编译器小样本使用参考和抖动容差规则。

缓存比较：两版 C++ 时间均为 1/47，通过。优化 Java 内存 444 KB，时间 20/162（门槛 25）通过；简单版内存 76/162 不通过。Go 有三个精确编译器对手，第三参考给出限额 0.046 s / 1338.60 KB，简单版 0.031 s / 1176 KB 通过。简单 Python 时间 8/71 通过；优化 PyPy 时间 62/71 不通过，尽管内存为 1/71，故保留星号，语言由简单版覆盖。Rust 无当前编译器对手，但有两个合格 Rust 1.25 结果；同语言回退比较使两版时间均为 3/3，符合前十。这是排名证据，不是改善例外或人工定性批准。

N≤21 时，各版均需 O(N) 次有界宽度算术及 O(1) 个整数槽，结果小于 21·21! < 10²²。C++ 用无符号 128 位、Rust 用 u128、Java 用 BigInteger、Go 用 math/big、Python 用精确整数。简单 C++ 构造十进制字符串，优化缓冲容纳 22 位及终止零。Java 用逐字节读取替代 Scanner；优化 Python 在 os._exit(0) 前刷新，优化 Rust 使用 C 运行时输入输出。这些实现改动不改变递推或渐近界。

## 解答

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1402_combinatorics.cpp](1402_combinatorics.cpp) | G++ 13.2 x64 | combinatorics | O(N) | AC | 0.015 s | 188 KB | 11286026 |
| [1402_combinatorics.go](1402_combinatorics.go) | Go 1.14 x64 | combinatorics | O(N) | AC | 0.031 s | 1176 KB | 11286027 |
| [1402_combinatorics.java](1402_combinatorics.java) | Java 1.8 | combinatorics | O(N) | AC | 0.109 s | 1688 KB | 11286031 |
| [1402_combinatorics.py](1402_combinatorics.py) | Python 3.12 x64 | combinatorics | O(N) | AC | 0.078 s | 388 KB | 11286029 |
| [1402_combinatorics.rs](1402_combinatorics.rs) | Rust 1.75 x64 | combinatorics | O(N) | AC | 0.031 s | 232 KB | 11286032 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1402_combinatorics_optimized.cpp](1402_combinatorics_optimized.cpp) | G++ 13.2 x64 | combinatorics | O(N) | AC | 0.001 s | 96 KB | 11304432 |
| [1402_combinatorics_optimized.java](1402_combinatorics_optimized.java) | Java 1.8 | combinatorics | O(N) | AC | 0.109 s | 444 KB | 11304433 |
| [1402_combinatorics_optimized.py](1402_combinatorics_optimized.py) \* | PyPy 3.10 x64 | combinatorics | O(N) | AC | 0.125 s | 244 KB | 11324912 |
| [1402_combinatorics_optimized.rs](1402_combinatorics_optimized.rs) | Rust 1.75 x64 | combinatorics | O(N) | AC | 0.062 s | 56 KB | 11325095 |

\* Accepted；尚未达到排名目标，该版本仍有优化空间。
