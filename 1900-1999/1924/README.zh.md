# 1924. 奇偶性不变的符号游戏

[Timus 1924](https://acm.timus.ru/problem.aspx?space=1&num=1924) · 难度 39 · math

原题为经典题，出自 2012 年乌拉尔地区团体程序设计竞赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

整数 1 到 n 按顺序排列。两队交替在尚未填写的相邻整数间隙放置
符号 + 或 −。先手队 `black` 希望最终表达式为偶数，`grimy` 希望为奇数。
双方最优行动，求胜队。n=1 时没有间隙，表达式就是 1。
限制：1 秒，64 MB。

## 输入

一个整数 n，1≤n≤50。

## 输出

若偶数目标队获胜，输出 `black`，否则输出 `grimy`。

## 评测方式

精确比较单个小写单词词元。

## 样例

```
9
```

```
grimy
```

```
28
```

```
black
```

## 解法

把数 x 前面的 + 改成 −，结果改变 2 x，是一个偶数。所以双方能得到的任何表达式都与
1 + 2 + … + n = n(n + 1)/2 奇偶性相同，任何走法都改变不了胜者：和为偶数时 black
获胜，为奇数时 grimy 获胜。`O(1)`。

注意：n = 1 时根本没有走法，但仍由 1 的奇偶性决定胜负。

## 优化解法

优化 C++ 使用 `scanf` 读入、`puts` 输出，而不是 `iostream`，公式不变。

优化 Java 从 `System.in` 逐字节解析数字，而不是使用 `Scanner`，奇偶判断不变。

Python 优化版使用四值奇偶周期，n mod 4 属于 {0,3} 即为 black。在 n<=50 下，同一奇偶不变量只需常数算术。它用 `open(0,"rb",buffering=0).read()` 读取全部输入，打印后显式刷新 stdout，再调用 `os._exit(0)`。无缓冲打开不等于增量读取，峰值空间仍包括完整输入字节。跳过普通收尾改变的是进程退出，而不是数学算法，也不保证可移植的时间或内存收益。保留三角和教学版。


Go 优化版. 用小型流式状态机读取有界整数，再按模四余数分类。这与三角和奇偶判断等价，无需乘法和通用数字解析。退出前完整写出固定答案。

此精确源码有独立 Accepted，并满足统一的[排名标准](../../RATING_CRITERIA.md)。下述时间与内存来自同一次提交，重复测量可能因评测计时而不同。保留已有简单版本和不同的优化版本。

## 各语言说明

改任一符号只改变偶数2 x，所以所有完整表达式奇偶相同，策略/落子次序无影响。n<=50时乘积≤2550、三角和≤1275，32位安全。独立地可统计奇数项或求全部有符号总和；n=1无行动仍grimy。

规范一两位输入下时间/算术/空间O(1)。一般文本令L为字节数、B为最长数字词元，时间上界O(L)。两种Python及Rust均保存完整输入，空间O(L)；修订Go基础保存词元B及固定bufio缓冲，Java Scanner保守上界O(L)。C++、逐字节Java、流式Go为固定缓冲/O(1)状态。Go优化256字节分块读首个整数，判n&3，以部分写入循环输出≤6字节答案再syscall.Exit(0)，不保存完整L。是I/O差异，不是不同游戏算法；Python无缓冲open后.read()仍读取全部。

Go 基础版将词元读作文本，再通过 strconv.Atoi 显式按十进制转换，保留教学用三角数求和算法。简单 Java 和 Python 仍是易读教学版本；未改动的 Rust 基础实现也承担快速版本的角色。

使用统一的[排名标准](../../RATING_CRITERIA.md)，包括小样本的同编译器参考比较、评测时钟刻度容差，以及内存低于 1024 KB 时仅比较时间。解法表格保留各次 Accepted 的成对测量。

自选样例9和28的总和45和406。全部50个规范值仍完整覆盖有限输入域，包括必要的无行动情况 n=1，以及模4余数为0的 n=4；这是穷举范围，不是另加复制样例。新测试51检查带前导零的数值9跨越缓冲区补充边界的情况。独立测试传播全部可达有符号总和，小n用选择任意空隙的字面极小极大游戏，不依赖公式/模四。输出按文本词元比较，允许空白变化，大小写及拼法必须准确。

表中的成对提交显示优化 Python 的记录时间更短，但内存更高。一次有利测量并不能证明普遍加速。

应用统一时间下限后，成对 C++ 提交的比较时间相同，优化提交记录的内存更低。这些成对观察支持其角色，但不能证明普遍加速。

应用统一时间下限后的当前成对比较：C++: 比较时间相同且记录内存更低; Java: 记录时间和内存均更低; Python: 记录时间更短但内存更高; Go: 记录时间和内存均更低。这些是整个进程的测量，与上述渐近空间界不同，不能证明因果关系或普遍可重复的加速。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1924_math.cpp](1924_math.cpp) | G++ 13.2 x64 | math | O(L) input time, O(1) arithmetic; O(1) space | AC | 0.015 s | 380 KB | 11291523 |
| [1924_math.go](1924_math.go) | Go 1.14 x64 | math | O(L) input time, O(1) arithmetic; O(B) space | AC | 0.031 s | 1072 KB | 11333016 |
| [1924_math.java](1924_math.java) | Java 1.8 | math | O(L) input time, O(1) arithmetic; O(L) space | AC | 0.125 s | 1616 KB | 11291534 |
| [1924_math.py](1924_math.py) | Python 3.12 x64 | math | O(L) input time, O(1) arithmetic; O(L) space | AC | 0.093 s | 396 KB | 11291532 |
| [1924_math.rs](1924_math.rs) | Rust 1.75 x64 | math | O(L) input time, O(1) arithmetic; O(L) space | AC | 0.031 s | 236 KB | 11291542 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1924_math_optimized.cpp](1924_math_optimized.cpp) | G++ 13.2 x64 | math | O(L) input time, O(1) arithmetic; O(1) space | AC | 0.015 s | 104 KB | 11335447 |
| [1924_math_optimized.java](1924_math_optimized.java) | Java 1.8 | math | O(L) input time, O(1) arithmetic; O(1) space | AC | 0.109 s | 336 KB | 11303788 |
| [1924_math_optimized.py](1924_math_optimized.py) | Python 3.12 x64 | math | O(L) input time, O(1) arithmetic; O(L) space | AC | 0.078 s | 684 KB | 11327041 |
| [1924_math_parsing_optimized.go](1924_math_parsing_optimized.go) | Go 1.14 x64 | math, parsing | O(L) input time, O(1) arithmetic; O(1) space | AC | 0.015 s | 276 KB | 11329532 |
