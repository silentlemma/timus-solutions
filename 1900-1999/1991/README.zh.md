# 1991. 统计剩余供给与未消除目标

[Timus 1991](https://acm.timus.ru/problem.aspx?space=1&num=1991) · 难度 48 · implementation

原题作者 Denis Dublennykh（由 Egor Shchelkonogov 整理）。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

**当前注释修订的 Accepted。** `1991_implementation_optimized.rs` — #11335462, 0.015 s / 384 KB. 可执行算法未改变。每组时间与内存来自对应精确源码的同一次提交；下方此前的比较仅作历史记录。

## 任务

有 `n` 个独立组，每组恰有 `k` 个目标。第 `i` 组得到 `a_i` 单位供给，每单位只能使用一次，消除本组一个目标，且总能成功。组间不能交换供给。各组尽可能消除目标后，求未使用供给总数和剩余目标总数。

限制：`1≤n,k≤10000`，`0≤a_i≤100000`。时间限制 1 秒，内存限制 64 MB。

## 输入

第一行是 `n k`，第二行是 `n` 个供给数量。

## 输出

两个整数：先输出未使用供给总数，再输出剩余目标总数。

## 评测方式

按记号逐个比较输出。

## 样例

输入：

```
5 4
1 7 4 0 6
```

输出：

```
5 7
```

各时段的 `(剩余物资,未匹配目标)` 依次为 `(0,3)`、`(3,0)`、`(0,0)`、`(0,4)` 和 `(2,0)`，合计 `(5,7)`。

## 解法

每组用 min(aᵢ, k) 份补给消灭 min(aᵢ, k) 个目标。因此当 aᵢ > k 时剩下 aᵢ − k 份
未用的补给，否则剩下 k − aᵢ 个目标。把这些数按组相加即可。时间为 `O(n)`。

计数状态本身只需 O(1) 辅助空间。对通常的有界长度记号输入，流式 C++（两个文件）、Go、Java 也使用 O(1) 辅助空间。两份 Python 均保留全部拆分后的输入记号，因此在该约定下占 O(n)；简单 Python 还构造整数列表及切片，优化 Python 避免这些转换后的列表，但不是流式解析器。两个 Rust 都保存完整输入：简单版为 String，优化版为字节 Vec。若 L 为实际输入字节数，读取另需 O(L) 时间；保留输入的 Python 空间为 O(L+n)，Rust 为 O(L)。在记号宽度和通常空白间隔有界时，L=O(n)。

注意事项：

- 补给不能在组之间转移，所以一组可能有多余的补给，而另一组还有目标：只比较
  总数是错的；
- 未用补给的总数可达 10 000 · 99 999 ≈ 10⁹，仍在 32 位有符号整数范围内。

## 优化解法

优化的 C++ 解法用 `scanf` 和 `printf` 代替 `iostream`：132 KB，而不是 448 KB。总数
的计算不变。

### 新的已通过版本

以下版本使用统一的[排名标准](../../RATING_CRITERIA.md)，并具有精确源码的 Accepted 证据。此前的性能讨论记录历史提交及快照，不构成另一套现行准入规则。有意义的简单版本及此前不同的实现均保留。

`1991_implementation_optimized.rs` 保留相同的逐组算术，先将完整输入读取为字节 Vec，再手动扫描 ASCII 空白并累积十进制数字，代替简单 Rust 的 String 解码与 split_ascii_whitespace/parse。两项总数从固定 64 字节栈缓冲区的末尾向前写入，经 write_all 输出，代替 println 格式化。C 入口直接调用求解函数，返回前刷新 Rust stdout。保留输入仍需 O(L) 空间，固定输出缓冲为 O(1)。改变的是初始化开销与常数，不是时间或空间的渐近界限。下列配对 Accepted 测量不能分别确定每项改动对耗时的影响。保留普通入口的教学实现。

**仅修改注释并重新提交之前的历史测量。** Accepted #11328941 (Rust 1.75 x64): **0.015 s / 388 KB**. 历史对照: `1991_implementation.rs` (Rust 1.75 x64) — 0.046 s / 480 KB (#11292387).

## 各语言说明

全部文件使用相同的逐组算术。未用补给总数上限为 999,990,000，剩余目标总数上限为 100,000,000，均适合有符号 32 位整数。C++、Go、Java 仍使用有符号 64 位累加值；简单 Rust 使用 u64，优化 Rust 使用有符号 64 位总数，Python 使用精确整数。输入存储差异见上文。

遍历整数迭代器时累加两个总数，无需构造或切分整数列表。通过的提交 11302034 用时 0.078 秒、占用 984 KB；简单版用时 0.093 秒、占用 1380 KB。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1991_implementation.cpp](1991_implementation.cpp) | G++ 13.2 x64 | implementation | O(n) | AC | 0.015 s | 448 KB | 11292383 |
| [1991_implementation.go](1991_implementation.go) | Go 1.14 x64 | implementation | O(n) | AC | 0.031 s | 1236 KB | 11292384 |
| [1991_implementation.java](1991_implementation.java) | Java 1.8 | implementation | O(n) | AC | 0.093 s | 472 KB | 11303526 |
| [1991_implementation.py](1991_implementation.py) | Python 3.12 x64 | implementation | O(n) | AC | 0.093 s | 1380 KB | 11292385 |
| [1991_implementation.rs](1991_implementation.rs) | Rust 1.75 x64 | implementation | O(n) | AC | 0.046 s | 480 KB | 11292387 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1991_implementation_optimized.cpp](1991_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(n) | AC | 0.015 s | 132 KB | 11303652 |
| [1991_implementation_optimized.py](1991_implementation_optimized.py) | Python 3.12 x64 | implementation | O(n) | AC | 0.078 s | 984 KB | 11302034 |
| [1991_implementation_optimized.rs](1991_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(n) | AC | 0.015 s | 384 KB | 11335462 |
