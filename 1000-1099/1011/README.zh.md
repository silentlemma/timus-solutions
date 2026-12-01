# 1011. 占比严格介于两个百分数之间的最小人口

[Timus 1011](https://acm.timus.ru/problem.aspx?space=1&num=1011) · 难度 248 · math, number_theory

原题出自 1997 年乌拉尔国立大学锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

给定两个百分数 `P` 和 `Q`（`0.01 ≤ P, Q ≤ 99.99`，小数点后至多两位，`P < Q`），求最小的正整数 `n`，
使得存在整数 `c` 满足 `P% < c / n < Q%`，两个不等号都是严格的。

时间限制：2 秒。内存限制：64 MB。

## 输入

`P` 和 `Q`，以空格或换行分隔。它们可能写成整数（`13`），也可能带一位或两位小数（`14.1`、`12.50`）。

## 输出

最小的 `n`。

## 评测方式

精确比较答案词元，空白排版无关。

- `1011_number_theory_optimized.cpp` (G++ 13.2 x64): 14个仓库测试; 115个额外精确源码比较.

- `1011_number_theory.go` (Go 1.14 x64): 14个仓库测试; 14个额外精确源码比较.

- `1011_number_theory.java` (Java 1.8): 14个仓库测试; 115个额外精确源码比较.



## 样例

### 样例 1

输入：

```
10 12
```

输出：

```
9
```

### 样例 2

输入：

```
12.5
12.6
```

输出：

```
127
```

## 解法
首先避开浮点数。两个边界小数点后至多两位，因此 `p = 100·P` 和 `q = 100·Q` 都是整数（以百分之一个
百分点为单位），条件变为 `p·n < 10000·c < q·n`。

**枚举 n。** 对给定的 `n`，大于下界的最小 `c` 为 `c = ⌊p·n / 10000⌋ + 1`；当且仅当这个 `c` 仍小于
上界，即 `10000·c < q·n` 时，`n` 可行。依次尝试 `n = 1, 2, ...`。区间宽度至少为 `1/10000`，所以总有
某个 `n ≤ 10000` 可行（最大答案为 5001），枚举瞬间完成。

**Stern–Brocot 树。** 答案就是严格位于 `(p/10000, q/10000)` 内的分数的最小分母。从边界 `0/1` 和 `1/0`
出发沿 Stern–Brocot 树下降：取当前两边界的中位分数 `(a + c)/(b + d)`；若它不大于区间下界，则成为新
的左边界；若不小于区间上界，则成为新的右边界；否则它就是答案。树中第一个落入区间的分数分母最小。

注意事项：

- 把边界读成浮点数：`14.1` 在二进制中无法精确表示，与 `c / n` 在边界处的比较可能出错；
- 两个不等号都是严格的：`P = 12.5` 时 `1/8` 不在区间内；
- `n = 1` 永远不可行，因为 `0 < P` 且 `Q < 100`。

## 优化解法

`1011_number_theory_optimized.java`. 仍用商跳跃 Stern-Brocot 搜索找严格位于两个百分比之间的最小分母。256 字节输入精确读百分之一，128 字节缓冲直接写十进制，避免逐字节流调用和格式化输出。两端相等均不允许。WHOLE=10000，O(log WHOLE) 算术步、O(1) 数值状态，分母至多 10001 足够。算法与保留的数论版相同，故快实现命名 _optimized；旧版及短分母枚举教学版均保留。

精确源码：Java 1.8 Accepted #11327460: 0.109 s / 368 KB。2026-11-20 保存的编译器组排名，时间然后内存：10/73; 1/73。严格收录采用低于 1024 KB 只看时间：前十或前 15%，同值共享名次，百分比向上取整。按统一标准，此 Java 行无需星号。保留的旧版本有自己的配对指标 #11308797 (Java 1.8): 0.125 s / 332 KB，不混合测量或运行时。教学源码保持不变。

- `1011_number_theory_optimized.java`: 0.109 s / 368 KB; 保留教学版 `1011_math.java` (Java 1.8): 0.125 s / 1580 KB.

`1011_number_theory_optimized.py`。教学源码 `1011_number_theory.py`
每次只移动一个中介分数；优化版本也改变了搜索，用精确整数商跳过仍在端点外
的最长连续一段。下降从 `O(answer)` 次单步移动减少到 `O(log WHOLE)`
次商跳跃，数值状态为常数（`WHOLE = 10000`）。两者都以精确交叉乘积搜索
相同的开区间。字节解析百分之一、显式刷新和 `os._exit(0)` 另改变输入及
退出开销。保留的教学版本没有商跳跃。

精确源代码 CPython 3.12 Accepted #11327007：0.078 s / 700 KB。2026-11-20 保存的当前语言族编译器组比较：时间排名 5/30，内存排名 14/30。低于 1024 KB，严格收录只看时间。

- `1011_number_theory_optimized.py`: 0.078 s / 700 KB; 保留的教学基础版 `1011_number_theory.py` (Python 3.12 x64): 0.109 s / 468 KB; 时间变化 -28.4%; 内存变化 +49.6%.

保留枚举分母及逐步Stern–Brocot教学源码。快速版本保存位于开区间之外的相邻分数a/b、c/d，其中介分数是两者间最简单的分数。若仍在区间外，用精确整数商跳过该侧最长一段；被跳过的分数均已证明不合法，因此第一个区间内的中介分数具有最小分母。百分数解析为整数百分之一，WHOLE=10000，交叉相乘比较，端点相等也排除。商跳跃对应连分数下降，需O(log WHOLE)步和常量数值状态。Go使用可移植有界syscall缓冲，当前优化Python使用字节输入及表中明确的CPython。

- `1011_number_theory_optimized.cpp`: 0.015 s / 104 KB; 基础 `1011_math.cpp`: 0.015 s / 352 KB; 相对变化: 时间 -0.0%, 内存 -70.5%.
- `1011_number_theory.go`: 0.031 s / 280 KB; 基础 `1011_math.go`: 0.015 s / 1088 KB; 相对变化: 时间 +106.7%, 内存 -74.3%.
- `1011_number_theory.java`: 0.125 s / 332 KB; 基础 `1011_math.java`: 0.125 s / 1580 KB; 相对变化: 时间 -0.0%, 内存 -79.0%.


## 各语言说明

这些比较记录保留 2026 年 11 月 1–2 日的历史快照。当前所有语言族统一采用
[排名标准](../../RATING_CRITERIA.md)：前十或前 15%，同一编译器有 1–10 个
对手时改用专门比较，内存低于 1024 KB 时只比较时间。不另设第一名目标。
空样本不能证明数值排名，须有已记录的算法审核，不能自动满足要求。

这些历史快照曾使用非 C++ 的固定提交 ID 下限 10770000，以及 C++ 内存
只比较前 1000 行的规则。它们不是当前准入规则，也不是精确日历筛选。当前
审计使用记录的编译器组及同语言回退，排除自己的提交和低于 0.015 s 的对手；
只有自己的时间按 0.015 s 设下限。历史配对指标保持不变。

- C++: 首选教学基础 `1011_math.cpp`; 覆盖源码 `1011_number_theory_optimized.cpp`; 时间/内存名次 1/3, 其他作者记录 155/155.

- Go: 首选教学基础 `1011_math.go`; 覆盖源码 `1011_number_theory.go`; 时间/内存名次 2/1, 其他作者记录 1/1.

- Java: 首选教学基础 `1011_math.java`; 覆盖源码 `1011_number_theory.java`; 时间/内存名次 2/1, 其他作者记录 5/5.

- Python/PyPy: 精确源代码 CPython 3.12 Accepted #11327007：0.078 s / 700 KB。2026-11-20 保存的当前语言族编译器组比较：时间排名 5/30，内存排名 14/30。低于 1024 KB，严格收录只看时间。

- Rust: 首选教学基础 `1011_math.rs`; 覆盖源码 `1011_math.rs`; 时间/内存名次 1/1, 其他作者记录 1/1.

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1011_math.cpp](1011_math.cpp) | G++ 13.2 x64 | math | O(answer) | AC | 0.015 s | 352 KB | 11278046 |
| [1011_math.go](1011_math.go) | Go 1.14 x64 | math | O(answer) | AC | 0.015 s | 1088 KB | 11278054 |
| [1011_math.java](1011_math.java) | Java 1.8 | math | O(answer) | AC | 0.125 s | 1580 KB | 11278060 |
| [1011_number_theory.py](1011_number_theory.py) | Python 3.12 x64 | number_theory | O(answer) tree steps | AC | 0.109 s | 468 KB | 11278057 |
| [1011_math.rs](1011_math.rs) | Rust 1.75 x64 | math | O(answer) | AC | 0.015 s | 228 KB | 11278063 |

### 其他 Accepted 实现

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1011_number_theory.cpp](1011_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(answer) tree steps | AC | 0.015 s | 352 KB | 11278050 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1011_number_theory_optimized.cpp](1011_number_theory_optimized.cpp) | G++ 13.2 x64 | number_theory | O(log WHOLE) quotient steps; O(1) numeric state | AC | 0.015 s | 104 KB | 11308795 |
| [1011_number_theory.go](1011_number_theory.go) | Go 1.14 x64 | number_theory | O(log WHOLE) quotient steps; O(1) numeric state | AC | 0.031 s | 280 KB | 11328258 |
| [1011_number_theory.java](1011_number_theory.java) \* | Java 1.8 | number_theory | O(log WHOLE) quotient steps; O(1) numeric state | AC | 0.125 s | 332 KB | 11308797 |
| [1011_number_theory_optimized.java](1011_number_theory_optimized.java) | Java 1.8 | number_theory | O(log WHOLE) quotient steps; O(1) numeric state | AC | 0.109 s | 368 KB | 11327460 |
| [1011_number_theory_optimized.py](1011_number_theory_optimized.py) | Python 3.12 x64 | number_theory | O(log WHOLE) quotient steps; O(1) numeric state | AC | 0.078 s | 700 KB | 11327007 |

\* 已接受；尚未达到排名目标，此版本仍可继续优化。
