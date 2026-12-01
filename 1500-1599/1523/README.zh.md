# 1523. K-逆序

[Timus 1523](https://acm.timus.ru/problem.aspx?space=1&num=1523) · 难度 296 · fenwick

原题作者 Dmitry Gozman，出自 2007 年 1 月彼得罗扎沃茨克冬季集训的 Dmitry Gozman Contest 1。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

**当前源码验证。** 下方当前解法表已将修改后的文件与源码验证通过的Accepted提交关联。此前关于待提交或历史表项的审查记录描述重新提交前的阶段；其中等待Accepted的说明已由本次验证取代。每行的时间和内存均来自该行列出的同一次提交。独立简单版本为便于理解而保留，不作为优化目标。

## 任务

给定 1 … n 的一个排列 a1, …, an（1 ≤ n ≤ 20000），统计它的 k-逆序（2 ≤ k ≤ 10）：满
足 ai1 > ai2 > … > aik 的下标序列 i1 < i2 < … < ik。输出数目模 10⁹。

时间限制：1 秒。内存限制：64 MB。

## 输入

n 和 k，然后是排列。

## 输出

k-逆序的数目模 10⁹。

## 评测方式

仓库测试只去掉末尾空白后比较完整文本。输出一个十进制整数余数；前导空白、内部换行变化和额外词元有意义。

## 样例

### 样例 1

输入:

```
4 2
3 1 4 2
```

输出:

```
3
```

### 样例 2

输入:

```
6 4
6 5 4 3 2 1
```

输出:

```
15
```

## 解法

设 ends[i] 为在位置 i 结束的长度为 L 的递减序列数；L = 1 时处处为 1。在 i 结束的长
度为 L + 1 的序列，是在更早位置 p（ap > ai）结束的长度为 L 的序列后面接上 i。所以每
一层是一次从左到右的扫描，用按值的树状数组：查询大于 ai 的值的和，再在 ai 处加上
ends[i]。把值从大到小编号，“大于”就变成前缀。k − 1 次扫描，共 `O(n·k·log n)`。

注意事项：

- k 可能超过最长递减序列的长度，甚至超过 n，这时答案为 0（测试 04、05、gen3）；
- 数目增长如 C(20000, 10)，所以累加时要取模 10⁹（gen2、gen5）。

两类实现仅保留常数个 n 元数组，故存活 DP 空间 O(n)，不是 O(nk)：教学版保存新旧计数及树状数组；优化版先暂存旧值再覆盖，并复用树。原生优化余数用 32 位，采用 16 位坐标的实现足以容纳范围；Go 坐标为 uint32。Python 紧凑数组降低对象开销。教学 Python/Rust 与优化 Rust 保留整个输入文本/词元，另需 O(I) 空间，I 为输入字节数；优化 Python 解析时保留当前行。类型专用 Go 用有界补充缓冲，不保留全部 k 层历史。

## 优化解法

分层逆序 DP 原地使用一个数组。处理位置时先保存旧层值，查询只含更早旧层位置的 Fenwick 树，覆盖数组，再插入保存的旧值。插入新值会混合层次，导致错误。下一层清空复用树。余数和坐标有界，可用紧凑存储；两个余数之和用条件减法代替除法。

- `1523_fenwick_optimized.cpp`: 0.015 s / 192 KB; 基础版 `1523_fenwick.cpp`: 0.031 s / 596 KB; 相对基础版的变化: 时间 -51.6%, 内存 -67.8%.
- `1523_fenwick_optimized.java`: 0.140 s / 624 KB; 基础版 `1523_fenwick.java`: 0.125 s / 3512 KB; 相对基础版的变化: 时间 +12.0%, 内存 -82.2%.
- `1523_fenwick_optimized.py`: 0.859 s / 2000 KB; 基础版 `1523_fenwick.py`: 0.562 s / 5172 KB; 相对基础版的变化: 时间 +52.8%, 内存 -61.3%.
- `1523_fenwick_optimized.rs`: 0.031 s / 472 KB; 基础版 `1523_fenwick.rs`: 0.031 s / 1292 KB; 相对基础版的变化: 时间 -0.0%, 内存 -63.5%.

### 新的已通过版本

以下版本使用统一的[排名标准](../../RATING_CRITERIA.md)，并具有精确源码的 Accepted 证据。此前的性能讨论记录历史提交及快照，不构成另一套现行准入规则。有意义的简单版本及此前不同的实现均保留。

`1523_implementation_parsing_optimized.go`. 保留 uint32 余数、复用树状数组和原地 DP。子序列长度为一时直接返回 n，其余情况采用直接类型化输入输出。 词元转换及数值输出按实际类型专门化，移除未使用的通用分支，保留算法和注释。

Accepted #11329123 (Go 1.14 x64): **0.031 s / 1056 KB**. 历史对照: `1523_fenwick.go` (Go 1.14 x64) — 0.031 s / 4576 KB (#11287383).

待精确源码验证：Go 文件为既有24字节十进制容量命名，并准确描述处理部分写入，数值和计算未变。表格保留前一#11329123成对指标作为历史证据，此修订需新Accepted。

## 语言说明

采用统一[排名标准](../../RATING_CRITERIA.md)：五个语言族均为前十或前 15%，内存低于 1024 KB 时仅比较时间。同一编译器有 1–10 个合格对手时，以第一/第二/第三参考及 15% 容差替代排名，时间至少允许一个显示刻度。对手低于 0.015 s 的运行在选择样本前排除；候选本身低于 0.015 s 则按 0.015 s 比较。并列共享名次。30% 改善或单独的语言第一名目标已不是准入路径。

现行精确源码覆盖与下方历史列表不同。Go 由 `1523_implementation_parsing_optimized.go`（#11329123）覆盖，不是教学 Go：同编译器有一位对手时，优化版 0.031 s / 1056 KB 通过参考比较，而教学版 4576 KB 未过内存。教学版为清晰保留。C++/Java 使用优化文件，Python、Rust 的简单文件也达标，并保留不同的优化实现。

以下为旧标准下 2026 年 11 月 1–2 日历史样本（下列源码名称及排名属历史，不是现行准入结论）：

- C++: 优先教学基础版 `1523_fenwick.cpp`; 覆盖实现 `1523_fenwick_optimized.cpp`; 时间/内存名次 1/1, 其他作者记录 95/95.

- Go: 优先教学基础版 `1523_fenwick.go`; 覆盖实现 `1523_fenwick.go`; 时间/内存名次 1/1, 其他作者记录 0/0.

- Java: 优先教学基础版 `1523_fenwick.java`; 覆盖实现 `1523_fenwick_optimized.java`; 时间/内存名次 4/1, 其他作者记录 5/5.

- Python/PyPy: 优先教学基础版 `1523_fenwick.py`; 覆盖实现 `1523_fenwick_optimized.py`; 时间/内存名次 7/1, 其他作者记录 7/7.

- Rust: 优先教学基础版 `1523_fenwick.rs`; 覆盖实现 `1523_fenwick_optimized.rs`; 时间/内存名次 2/1, 其他作者记录 2/2.

## 解答

简单表包含优先教学源码和保留的 Accepted 替代实现。各语言族的优先基础版见语言说明。

### 简单版本

| 解法 | 语言 | 方法 | 复杂度 | 结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1523_fenwick.cpp](1523_fenwick.cpp) | G++ 13.2 x64 | fenwick | O(n * k * log n) | AC | 0.031 s | 596 KB | 11287382 |
| [1523_fenwick.go](1523_fenwick.go) | Go 1.14 x64 | fenwick | O(n * k * log n) | AC | 0.031 s | 4576 KB | 11287383 |
| [1523_fenwick.java](1523_fenwick.java) | Java 1.8 | fenwick | O(n * k * log n) | AC | 0.125 s | 3512 KB | 11287388 |
| [1523_fenwick.py](1523_fenwick.py) | Python 3.12 x64 | fenwick | O(n * k * log n) | AC | 0.562 s | 5172 KB | 11287386 |
| [1523_fenwick.rs](1523_fenwick.rs) | Rust 1.75 x64 | fenwick | O(n * k * log n) | AC | 0.031 s | 1292 KB | 11287389 |

### 优化版本

| 解法 | 语言 | 方法 | 复杂度 | 结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1523_fenwick_optimized.cpp](1523_fenwick_optimized.cpp) | G++ 13.2 x64 | fenwick | O(NK log N) | AC | 0.015 s | 192 KB | 11309407 |
| [1523_fenwick_optimized.java](1523_fenwick_optimized.java) | Java 1.8 | fenwick | O(NK log N) | AC | 0.140 s | 624 KB | 11309408 |
| [1523_fenwick_optimized.py](1523_fenwick_optimized.py) | Python 3.12 x64 | fenwick | O(NK log N) | AC | 0.859 s | 2000 KB | 11309406 |
| [1523_fenwick_optimized.rs](1523_fenwick_optimized.rs) | Rust 1.75 x64 | fenwick | O(NK log N) | AC | 0.031 s | 472 KB | 11309409 |
| [1523_implementation_parsing_optimized.go](1523_implementation_parsing_optimized.go) | Go 1.14 x64 | implementation, parsing | O(n * k * log n) | AC | 0.031 s | 1048 KB | 11333253 |
