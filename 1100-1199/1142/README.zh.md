# 1142. 统计 N 个对象允许并列的排序方式数

[Timus 1142](https://acm.timus.ru/problem.aspx?space=1&num=1142) · 难度 155 · combinatorics

原题来自 Timus，未注明作者和出处。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

`N` 个可比较的对象中任意两个之间满足 `a = b`、`a < b`、`b < a` 之一。
统计在这种意义下（允许相等）排列 `N` 个对象的不同方式数：三个对象有 13
种，从 `a = b = c` 到 `c < b < a`。对若干个 2 到 10 之间的 `N` 作答；输入以
`-1` 结束。

时间限制：1 秒。内存限制：64 MB。

## 输入

若干个 `N`，每行一个，最后是 `-1`。

## 输出

每个 `N` 对应的数目，每行一个。

## 评测方式

仓库测试精确比较输出记号，记号之间的空白分隔不影响结果。

## 样例

### 样例 1

输入：

```
4
6
-1
```

输出：

```
75
4683
```

## 解法

允许并列的排序就是一列由相等对象组成的组，各组严格递增。看第一组：它是
任意一个含 `k` 个对象的非空集合，有 `C(n, k)` 种选法，剩下的 `n − k` 个对象
自己构成一个允许并列的排序。所以令 `a(0) = 1`，

`a(n) = Σ_{k=1..n} C(n, k)·a(n − k)`。

这就是有序贝尔数（Fubini 数）1, 1, 3, 13, 75, 541, …；需要的最大值
`a(10) = 102247563` 在 32 位范围内。用帕斯卡三角形一次建好表，每个询问只需
查表。建表 `O(10²)`。

注意事项：

- 输入没有给出个数，要读到 `-1` 为止；
- 同一个 `N` 可能被询问多次。

这些值已与独立的公式 `a(n) = Σ k!·S(n, k)`（第二类斯特林数）比对，`n ≤ 6`
时还与列举全部排序的结果比对。

## 优化解法

所有实现运行时计算弱序计数并处理查询直到−1。题目没有限制查询总数，因此输入输出逐步处理，答案缓冲上限不依赖查询批次大小。易读Python逐行读入并经标准缓冲stdout逐项写答；易读Rust用BufRead行迭代与BufWriter。易读Java用标准有界缓冲PrintWriter；优化Java的可复用StringBuilder达到4096字符即输出并清空，每答至多十字符，故活跃内容至多4105字符。易读Pascal矩阵递推及注释保留。

紧凑Go保留同一递推和11×11Pascal矩阵，以Go1.14 syscall.Read/Write操作固定256字节输入、64字节输出，处理调用中断及部分写入。Java/Rust逐步计算每行二项式系数choose=choose·(n−k+1)/k，仅保留L=10对应的L+1计数。Java用1KB补充字节读取替代Scanner；Rust用无指针参数的C运行时getchar/putchar及Windows msvcrt链接。应用共同的计时下限后，两次 Go 提交的比较时间相同，而紧凑版内存更少。优化 Java 和 Rust 的配对记录在比较时间及内存上都低于各自基础版。这些是单次运行的配对观察，不保证普遍加速；当前精确测量仍仅列于表格。

## 各语言说明

Q为查询数，I为物理输入字节，B为输出字节，H为当前输入记录最大长度。递推构造O(L²)，合法查询O(1)，完整字节处理O(L²+I+B)。易读版本保留O(L²)递推数据；逐行Python/Rust增加O(H)当前行，保守读取器O(H)余量也覆盖Java Scanner。所保留答案的空间上限不依赖Q。C++与普通Go使用有界缓冲；紧凑Go在O(L²)矩阵外仅加固定缓冲，紧凑Java/Rust为O(L)计数加有界缓冲。通常有界长度记录下，内存不随Q增长。

共享[排名标准](../../RATING_CRITERIA.md)使用源码匹配的Accepted配对。低于计时粒度的原始时间仍列于表中，比较下限只由规则应用。保留易读教学版本而不重复无用副本；运行环境或库变化不证明普遍因果加速。没有嵌入离线答案表，全部计数由递推得到。

`tests/test_counts.py`以独立Stirling/满射恒等式验证保存值。完整编译器测试覆盖全部合法尺寸、单独结束标记、重复查询及100000个最大尺寸查询的流。该数量只是回归参数，不是新增输入上限。

## 解答

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1142_combinatorics.cpp](1142_combinatorics.cpp) | G++ 13.2 x64 | combinatorics | O(L²+I+B) time; O(L²) space | AC | 0.001 s | 128 KB | 11279451 |
| [1142_combinatorics.go](1142_combinatorics.go) | Go 1.14 x64 | combinatorics | O(L²+I+B) time; O(L²) space | AC | 0.001 s | 1084 KB | 11279453 |
| [1142_combinatorics.java](1142_combinatorics.java) | Java 1.8 | combinatorics | O(L²+I+B) time; O(L²+H) space | AC | 0.078 s | 1596 KB | 11341179 |
| [1142_combinatorics.py](1142_combinatorics.py) | Python 3.12 x64 | combinatorics | O(L²+I+B) time; O(L²+H) space | AC | 0.046 s | 304 KB | 11341184 |
| [1142_combinatorics.rs](1142_combinatorics.rs) | Rust 1.75 x64 | combinatorics | O(L²+I+B) time; O(L²+H) space | AC | 0.031 s | 212 KB | 11341186 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1142_combinatorics_optimized.java](1142_combinatorics_optimized.java) | Java 1.8 | combinatorics | O(L²+I+B) time; O(L) space | AC | 0.062 s | 408 KB | 11341210 |
| [1142_combinatorics_optimized.rs](1142_combinatorics_optimized.rs) | Rust 1.75 x64 | combinatorics | O(L²+I+B) time; O(L) space | AC | 0.001 s | 44 KB | 11341228 |
| [1142_combinatorics_optimized.go](1142_combinatorics_optimized.go) | Go 1.14 x64 | combinatorics | O(L²+I+B) time; O(L²) space | AC | 0.015 s | 272 KB | 11325652 |

