# 1604. 在傻瓜国

[Timus 1604](https://acm.timus.ru/problem.aspx?space=1&num=1604) · 难度 139 · greedy

原题作者 Alexander Ipatov（创意来自 Alexander Toropov），出自 2008 年 3 月 1 日第九届乌拉尔国立大学个人公开赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

有 k 种限速牌，第 i 种有 nᵢ 块，总数不超过 10000。要把它们全部沿公路摆放，使司机尽可能多地改变车速：
第一块牌以及每块与前一块不同的牌处都会改变车速。任何最优顺序都可接受。

时间限制：1 秒。内存限制：64 MB。

## 输入

k，然后是 n₁, …, nₖ，其中 1 ≤ k ≤ 10000，每个 nᵢ 都是正整数，总和不超过 10000。

## 输出

按道路顺序输出恰好n=Σnᵢ个整数编号，各在1..k中，编号i恰出现nᵢ次。最大化变速次数，第一块也计一次。任意最优顺序有效，样例只是一个见证。

## 检查

本地检查器按空白分词，要求恰好n个只含数字的整数词元。逐项验证nᵢ数量，结合总长度也排除1..k外编号。相邻相同对数必须恰为max(0,2m−n−1)，m=max nᵢ，故变速数为n−max(0,2m−n−1)。不与期望见证文件比较；任意最优顺序均接受，编号间空格/换行不限。缺失/额外词元、错误数量/编号和非最优邻接均拒绝。

## 样例

### 样例 1

输入:

```
3
3 1 1
```

输出:

```
1 2 1 3 1
```

此例m=3,n=5，最少相邻相同数为0。第1种用三次，其余各一次；交换2与3也有效。原公开样例保留为测试08。

## 解法

尽可能多地改变车速，就是让相邻相同的牌尽可能少。设最大数量为 m，总数为 n。其余 n − m 块牌最多把最常见种类的
m 块牌分成 n − m + 1 组，所以相邻相同的对数至少为 max(0, 2m − n − 1)。

贪心顺序能达到这个下界：总是放剩余最多的种类，除非它就是前一块牌，那时放剩余第二多的种类。用堆可以在
`O(log(k+1))` 内取出这两者，整个顺序需要 `O(n log(k+1))`。

测试使用检查器，统计相邻相同的对数并与下界比较。下界本身已在小规模的牌集合上与枚举所有顺序的结果对照。

注意事项：

- 当且仅当 2m > n + 1 时，相邻相同无法避免，贪心会把它们集中放在末尾（测试 05）；
  在 2m = n + 1 时仍可避免相邻相同（测试 02 和 04）；
- 每次都取最常见的种类而不看前一块牌，会造成重复；而不看数量轮流取各种类，可能过早用完其他种类（测试 07）。

对所有k≥1，堆构造时间O(n log(k+1))，包含k=1时Θ(n)输出；n≥k也覆盖建堆。此界计有界整数操作及输出编号，原始文本解析另计。活跃堆O(k)项、贪心状态O(1)。教学C++/Java/Python及教学/解析Rust保存O(n)答案或十进制文本（编号至多五位）；教学Go缓冲流式输出，只需O(k)活跃堆。压缩C++也流式输出，但不论k都预留10000个int。类型化Go与优化Java为O(k)堆及固定输出缓冲。压缩Python为O(k)堆及256编号输出块，循环前释放词元；读入时完整输入/词元增加O(I)。流式Rust仍保存O(I+k)输入/堆；解析Rust不同于流式版，还保留完整输出。分配器/GC额外开销不属于这些活跃数据界。

## 优化解法

`1604_constructive.py`. 不同构造算法无需堆。此处T=n、K=k。选最高频类别 A。f_A≤ceil(T/2) 时先填 A 的偶数槽，其他类别填剩余偶数/奇数槽；频次均≤f_A，跨越的组不会邻接自身偶数段。A 占多数时先输出 2f_A−T 个 A，再将每个其他标志与 A 交替，恰达不可避免下界 max(0,2f_A−T−1) 相邻相同。接受任意最优见证，不限堆顺序。K,T≤10000，计数与编号容于 uint16；输入每块512字节并保留未完数字；输出每块128编号。切片临时数组也在O(T)空间内。O(K+T) 时间空间，无排序索引数组。保留教学堆与优化堆版。所选精确 CPython 为 0.062 s/944 KB。

精确源码：Python 3.12 x64 Accepted #11327876: 0.062 s / 944 KB。2026-11-20 保存的编译器组排名，时间然后内存：1/112; 1/112。严格收录采用低于 1024 KB 只看时间：前十或前 15%，同值共享名次，百分比向上取整。两项第一，无需星号。保留的旧版本有自己的配对指标 #11304460 (Python 3.12 x64): 0.093 s / 1028 KB，不混合测量或运行时。教学源码保持不变。

- `1604_constructive.py`: 0.062 s / 944 KB; 保留教学版 `1604_greedy.py` (Python 3.12 x64): 0.093 s / 1776 KB.

优化的 C++ 解法把种类和它的剩余数量压进一个 `int`：数量·2¹⁴ + 种类。两者都不超
过 10000，小于 2¹⁴ = 16384，所以两个字段不会重叠，比较压缩后的数就是先比数量、再
比种类，与比较二元组相同。堆是一个容纳 10000 个这种数的固定数组，用
`std::push_heap` 和 `std::pop_heap` 维护，而不是由二元组组成的
`priority_queue`；种类选出后立即用 `printf` 输出，而不是先拼进字符串：
[1604_greedy_optimized.cpp](1604_greedy_optimized.cpp)。

优化的 Go 解法在预留了 k 个位置的切片上自己实现堆，而不是用 `container/heap`，后
者会把每块压入和弹出的牌转换成 `interface{}` 值并为它分配内存。数字从
`bufio.Reader` 中逐字节解析，而不是用 `fmt.Fscan`：[1604_greedy_optimized.go](1604_greedy_optimized.go)。

优化的 Java 解法传给 `PriorityQueue` 的是普通的 `Comparator` 类，而不是 lambda；
lambda 第一次使用时会加载运行时的额外机制。放置一个种类时，它的数组本来就已从堆
中取出，所以解法直接在这个数组里减少计数再放回去，而不是每块牌新建一个数组。种类
通过 `BufferedWriter` 输出，而不是 `StringBuilder`：
[1604_greedy_optimized.java](1604_greedy_optimized.java)。

优化的 Python 解法把堆元素 (−数量, 种类) 压成一个整数 −数量·(k + 1) + 种类，而不
是元组：种类在 1 到 k 之间，小于基数 k + 1，所以这些整数的比较结果与元组完全相
同，`divmod` 可以还原两个字段。它按字节读入，在主循环之前释放词元列表，并以每
256 个为一批输出种类，而不是把整个顺序留在内存中：[1604_greedy_optimized.py](1604_greedy_optimized.py)。

优化的 Rust 解法每放置一个种类就通过 `BufWriter` 写出，而不是把多达 10000 个字符
串收集到 `Vec` 中再拼接成另一个字符串：[1604_greedy_optimized.rs](1604_greedy_optimized.rs)。

### 实测改进

下列百分比是表中成对提交的历史比较，不是当前准入要求。所有版本仍为Accepted。负降低表示成本增加，一对时间不证明普遍加速。星号仅指统一排名目标。

- `1604_greedy_optimized.cpp`: 时间降低 +0.00%; 内存降低 +49.32%; 基础版本: `1604_greedy.cpp`.

- `1604_greedy_optimized.go`: 时间降低 +51.61%; 内存降低 +49.27%; 基础版本: `1604_greedy.go`.

- `1604_greedy_optimized.java`: 时间降低 +19.87%; 内存降低 +64.35%; 基础版本: `1604_greedy.java`.

- `1604_greedy_optimized.py`: 时间降低 +0.00%; 内存降低 +42.12%; 基础版本: `1604_greedy.py`.

- `1604_greedy_optimized.rs`: 时间降低 -313.33%; 内存降低 +56.70%; 基础版本: `1604_greedy.rs`.

### 新的已通过版本

以下版本使用统一的[排名标准](../../RATING_CRITERIA.md)，并具有精确源码的 Accepted 证据。此前的性能讨论记录历史提交及快照，不构成另一套现行准入规则。有意义的简单版本及此前不同的实现均保留。

`1604_greedy_parsing_optimized.rs`. 保留原有算法及整数类型，直接转换十进制词元，避免通用字符串解析。负数按负值累积，因此最小有符号整数也不会在取绝对值时溢出。输入存储和算法复杂度不变。

Accepted #11328575 (Rust 1.75 x64): **0.031 s / 988 KB**. 历史对照: `1604_greedy.rs` (Rust 1.75 x64) — 0.015 s / 1044 KB (#11288144).

## 语言说明

保留十二份有意义实现。当前数值覆盖由C++/Go/Java教学及优化堆、Python `1604_constructive.py`、Rust `1604_greedy_parsing_optimized.rs`提供，均有各自源码绑定Accepted。保留的压缩Python堆及流式Rust堆星号只表示排名目标未达，并非不正确。独立教学版需正确，不要求快速排名。统一[排名标准](../../RATING_CRITERIA.md)仅候选内存严格少于1024 KB才忽略内存；944 KB构造Python及988 KB解析Rust只看时间，1028 KB压缩Python、1108 KB Go、1232 KB Java仍比较两项适用指标。解析Rust保存教学输出列表，不是流式文件。下列历史百分比是观察，不是另一个30%改善准入规则。源码字节、注释和所有Accepted指标配对不变。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1604_greedy.cpp](1604_greedy.cpp) | G++ 13.2 x64 | greedy | O(n log(k+1)) | AC | 0.015 s | 292 KB | 11288133 |
| [1604_greedy.go](1604_greedy.go) | Go 1.14 x64 | greedy | O(n log(k+1)) | AC | 0.031 s | 2184 KB | 11288136 |
| [1604_greedy.java](1604_greedy.java) | Java 1.8 | greedy | O(n log(k+1)) | AC | 0.156 s | 3456 KB | 11288142 |
| [1604_greedy.py](1604_greedy.py) | Python 3.12 x64 | greedy | O(n log(k+1)) | AC | 0.093 s | 1776 KB | 11288140 |
| [1604_greedy.rs](1604_greedy.rs) | Rust 1.75 x64 | greedy | O(n log(k+1)) | AC | 0.015 s | 1044 KB | 11288144 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1604_greedy_optimized.cpp](1604_greedy_optimized.cpp) | G++ 13.2 x64 | greedy | O(n log(k+1)) | AC | 0.015 s | 148 KB | 11304457 |
| [1604_greedy_optimized.go](1604_greedy_optimized.go) | Go 1.14 x64 | greedy | O(n log(k+1)) | AC | 0.015 s | 1108 KB | 11304458 |
| [1604_greedy_optimized.java](1604_greedy_optimized.java) | Java 1.8 | greedy | O(n log(k+1)) | AC | 0.125 s | 1232 KB | 11304459 |
| [1604_greedy_optimized.py](1604_greedy_optimized.py) \* | Python 3.12 x64 | greedy | O(n log(k+1)) | AC | 0.093 s | 1028 KB | 11304460 |
| [1604_constructive.py](1604_constructive.py) | Python 3.12 x64 | constructive | O(K+T) time and storage | AC | 0.062 s | 944 KB | 11327876 |
| [1604_greedy_optimized.rs](1604_greedy_optimized.rs) \* | Rust 1.75 x64 | greedy | O(n log(k+1)) | AC | 0.062 s | 452 KB | 11304461 |
| [1604_greedy_parsing_optimized.rs](1604_greedy_parsing_optimized.rs) | Rust 1.75 x64 | greedy, parsing | O(n log(k+1)) | AC | 0.031 s | 988 KB | 11328575 |

\* Accepted；尚未达到 [RATING_CRITERIA.md](../../RATING_CRITERIA.md) 中的排名目标，可继续优化。
