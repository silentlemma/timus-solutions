# 1506. 数字列

[Timus 1506](https://acm.timus.ru/problem.aspx?space=1&num=1506) · 难度 134 · implementation

原题作者 Stanislav Vasiliev，出自 2006 年第 31 届 ACM ICPC 叶卡捷琳堡四分之一决赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

把 N 个 0 到 999 之间的数（1 ≤ N ≤ 100）排成 K 列（1 ≤ K ≤ N），行数尽可能少。除最
后一列可以较短外，各列高度相同。数先从上到下填满第一列，再填第二列，依此类推。每个
数在 4 个字符宽的字段中右对齐，行末没有多余空格。
保证存在恰好有 K 个非空列的合法表格。

时间限制：1 秒。内存限制：64 MB。

## 输入

第一行是整数 N、K，满足 1 ≤ N ≤ 100、1 ≤ K ≤ N。第二行有 N 个 [0, 999] 内的整数。保证能排成恰好 K 个非空列。

## 输出

输出上述对齐表格。每个非空行必须以换行结束，最后一个数后不得有空格。

## 评测方式

仓库测试比较完整输出文本，仅忽略末尾空白。应保留有意义的空格、换行、大小写及标点。 尤其要保留表格对齐以及每个字段前的填充空格。

## 样例

### 样例 1

输入:

```
8 3
0 9 90 123 4 56 789 8
```

输出:

```
   0 123 789
   9   4   8
  90  56
```

## 解法

最少的行数是 H = ⌈N / K⌉。任何合法高度 h 都满足 h ≥ H 且 (K − 1)·h < N。
由有解的保证可得 (K − 1)·H < N，因此高度 H 下最后一列非空。
第 c 列放下标从 c·H 到 c·H + H − 1 的数，所以第 r 行由
c = 0, 1, … 时存在的数 c·H + r 组成；它们在第一个用完的列处停止，而这只可能是最后
一列。每个数占 4 个字符输出，然后结束这一行。`O(N)`。

注意事项：

- 数是沿列往下排的，而不是沿行（测试 01）；
- 每个数都占 4 个字符，第一个也是，所以每行都以空格开头（测试 01）；
- 最后一列较短时，下面的行少一个数提前结束，且没有行末空格（测试 06）；
- 有解的保证不可忽略：最后一列至少有一个数（测试 06）；并非所有满足 1 ≤ K ≤ N 的组合都有解；
- K = N 时只有一行，K = 1 时只有一列（测试 03、04）。

每个输入值恰好访问一次：对有界三位数需 O(N) 时间，另需 O(I) 扫描 I 个输入字节。简单 C++、Go 保存 O(N) 个值并逐行输出。简单 Java 还保存 O(N) 个输出字符；简单 Rust、Python 保留 O(I) 输入文本/词元及 O(N) 值或输出。固定容量 C++、Rust 预留 100 个值，优化 Java、Python 仍需 O(N) 空间。都无需额外的矩形表。

## 优化解法

`1506_implementation_optimized.py` 逐字节未变。所选精确源码 CPython 3.12 Accepted #11327027 为 0.046 s / 720 KB；保存的当前语言族样本中时间排名 1/291、内存排名 285/291。内存低于 1024 KB 只比较时间，因此满足统一现行标准，正确地没有星号。同一文件的早期 PyPy 3.10 Accepted #11325476 为 0.125 s / 248 KB。每次运行的指标必须成对：CPython 提供所选时间结果，早先的省内存观察针对 PyPy。所有教学源码保留。

`1506_implementation_optimized.py`. 保留 height=ceil(n/k) 及按列布局。一次解析数值，直接访问 row,row+height,...，每次输出一行四字符宽右对齐字段。去掉全部格式化行的列表及数字字符串切片；仍保留输入整数列表，时间、空间 O(n)。前导填充和换行有意义。 Accepted 行标明实际评测运行时及成对时间/内存。先 flush 输出，再以 os._exit(0) 跳过解释器清理；实测内存收益属于该运行时，不代表渐近加速。

与 `1506_implementation.py` 相比：时间 0.093 s → 0.125 s；内存 460 KB → 248 KB。

优化的 C++ 解法把数放在栈上 100 个 `int` 的固定数组里，而不是 `std::vector`，因
为 N ≤ 100，所以程序完全不在堆上分配内存：{1506_implementation_optimized.cpp}。

优化的 Java 解法自己补齐每个格子：用 `Integer.toString` 转换数字，并在前面补空格
到 4 个字符，而不是调用 `String.format`，后者每个格子都要新建一个格式化器并解析
格式串。不超过 999 的数最多三位，所以每个格子前面至少有一个空格：
{1506_implementation_optimized.java}。

### 实测改进

以下是各次运行成对指标的历史比较，不是另一项准入规则。保留基础源码。负的降幅表示开销增加，单个计时刻度不足以证明计算加速。现行准入采用下述统一排名标准。

- `1506_implementation_optimized.cpp`: 时间降低 +0.00%; 内存降低 +48.98%; 基础版本: `1506_implementation.cpp`.

- `1506_implementation_optimized.java`: 时间降低 +14.68%; 内存降低 +56.56%; 基础版本: `1506_implementation.java`.

`1506_implementation_optimized.rs`. 最多 100 个值存入固定 u16 数组，按列和行计算下标，直接输出所需填充空格。无需保存单个数字字符串、拼接的行或完整输出构造器。时间 O(N)，存储由固定数组及数字输出状态限定。 Rust 通过 C 运行库输入输出，避免完整的解码输入输出 String 和 Rust 格式化。简单且已通过评测的源代码保持不变。

与 `1506_implementation.rs` 相比：时间 0.015 s → 0.031 s；内存 252 KB → 52 KB。

## 各语言说明

采用统一[排名标准](../../RATING_CRITERIA.md)：五个语言族均为前十或前 15%，内存低于 1024 KB 时仅比较时间。同一编译器有 1–10 个合格对手时，以第一/第二/第三参考及 15% 容差替代排名，时间至少允许一个显示刻度。对手低于 0.015 s 的运行在选择样本前排除；候选本身低于 0.015 s 则按 0.015 s 比较。并列共享名次。30% 改善或单独的语言第一名目标已不是准入路径。

缓存包含其他作者且无提交 ID 或日期门槛。Python 使用当前语言族样本，所选 CPython 时间排名 1/291。历史 PyPy 比较为时间 279/291、内存 2/291。Rust 无当前编译器对手，故回退到两位旧 Rust 对手（1.25、1.58）；优化版时间 2/3、内存 1/3，按时间达标，而非凭改善例外。这些是缓存比较，并未重新联网获取。表内 Accepted 指标仍与各自精确源码配对。

## 解答

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1506_implementation.cpp](1506_implementation.cpp) | G++ 13.2 x64 | implementation | O(N) | AC | 0.015 s | 196 KB | 11287283 |
| [1506_implementation.go](1506_implementation.go) | Go 1.14 x64 | implementation | O(N) | AC | 0.015 s | 1108 KB | 11287284 |
| [1506_implementation.java](1506_implementation.java) | Java 1.8 | implementation | O(N) | AC | 0.109 s | 976 KB | 11287286 |
| [1506_implementation.py](1506_implementation.py) | Python 3.12 x64 | implementation | O(N) | AC | 0.093 s | 460 KB | 11287285 |
| [1506_implementation.rs](1506_implementation.rs) | Rust 1.75 x64 | implementation | O(N) | AC | 0.015 s | 252 KB | 11287287 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1506_implementation_optimized.cpp](1506_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(N) | AC | 0.015 s | 100 KB | 11304437 |
| [1506_implementation_optimized.java](1506_implementation_optimized.java) | Java 1.8 | implementation | O(N) | AC | 0.093 s | 424 KB | 11304438 |
| [1506_implementation_optimized.rs](1506_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(N) | AC | 0.031 s | 52 KB | 11325099 |
| [1506_implementation_optimized.py](1506_implementation_optimized.py) | Python 3.12 x64 | implementation | O(n) time; O(n) space | AC | 0.046 s | 720 KB | 11327027 |
