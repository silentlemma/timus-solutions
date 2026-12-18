# 1700. 觉醒

[Timus 1700](https://acm.timus.ru/problem.aspx?space=1&num=1700) · 难度 482 · implementation

原题作者 Pavel Atnashev，出自 2009 年 4 月 4 日第十三届乌拉尔竞技编程锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

每个物体有一组联想词。对若干组物体中的每一组，按字母顺序输出所有物体共有的联想词；若没有，输出 “No solution.”。

时间限制：2秒。内存限制：64MB。

## 输入

首行n（2≤n≤1000），随后n行`名称: 联想词 联想词 …`定义；接着单独一行m（1≤m≤1000），再m行组，每组至少两个已有物体名。名称/联想词均小写拉丁字母，每行最多250字符。允许空联想、重复联想及重复成员，按集合语义处理。

## 输出

每组一行。

## 评测方式

清单为`judging: exact`，rstrip()后比较完整输出，仅忽略末尾空白。内部空格/换行、字母序、大小写及No solution.标点均有意义，不是词元集合比较或任意顺序接受。独立本地测试另逐字节比较，含最后换行。展示自编样例，旧例留测试13。

## 样例

### 样例 1

输入：

```
3
lamp: warm light light
sun: bright warm light
ice: cold
3
lamp sun
lamp sun ice
lamp lamp
```

输出：

```
light warm
No solution.
light warm
```

## 解法

以名称为键，把每个物体的联想词存成集合。对一组物体，求各成员集合的交集，排序后输出；若为空则输出 “No solution.”。
每行都很短；每组需要 `O(L²)` 次集合查询。对长为 L 的行，复杂度为 `O((n + m · L) · L log(n + L))`。

辅助空间：S为存储定义/名称字符，E为对象–词成员项，J为最大组大小，C为单答案长度，B为总输出。简单C++/Java保留字典/集合、交集拷贝及全部答案，O(S+E+n+J+C+B)。简单Go保留字典、单组/结果及固定I/O，O(S+E+n+J+C)，不存全部B。简单Python另保留I字符完整分行输入和答案，O(I+S+E+n+B)。简单Rust保留全部输入String，名称/BTreeSet词借用它，O(n+E)树/映射项，当前引用/交集/join及累计B，O(I+n+E+J+C+B)。含可变字符串内容，不只数容器项。

快C++/Go为整数成员列表、共享词汇及当前查询/交集/结果。C++拥有词拼写；Go子串键可保留整条定义的底层字符串，实际字符O(I_def)，并非仅不同词字节。流式Python为frozenset成员和共享串加当前组/交集/输出行。Java排序版存有序串数组及当前克隆列表，用BufferedWriter流式输出。它们不累计全部B，但仍保留定义字典。intern影响常数和重复，非无条件O(1)。

注意事项：

- 同一物体的联想词可能重复出现，但只输出一次（测试 02）；
- 一组中同一物体可能出现两次（测试 03）；
- 物体可能完全没有联想词，此时该行在冒号后就结束了。

独立本地检查用整数位掩码表示成员关系，验证排序、重复及连续查询不修改定义。

## 各语言说明

当前按统一[排名规则](../../RATING_CRITERIA.md)，展示运行均至少1024KB需两项。C++由整数列表版覆盖（时间2/29、内存7/29），教学15/29、19/29未达；Java sorting两项1/25覆盖，教学3/25、13/25内存未达。下方旧基础准入句属于历史快照，不是当前覆盖。

CPython两个精确对手，第二#10584929（0.500 s /12884KB），限0.575 s /14816.60KB；教学0.359 s /13596KB、流式0.343 s /8920KB两项合格，普通家族名次不替代小样本。Go当前无对手，同语言旧版回退两个Go1.3，基础/ID两版普通时间1/3、内存3/3合格。Rust一个精确对手#11287438（0.218 s /5544KB），限0.25070 s /6375.60KB；优化0.046 s /5216KB两项合格，教学0.546 s /3604KB时间未达。无需手工例外。保留简单，Go/Python基础可覆盖无需相同优化副本，保留不同替代。下方Accepted对不变。

## 优化解法

C++/Go 将关联词映射为共享整数 ID，每对象保存排序去重的 ID 列表。查询复制最短列表，用双索引与其他列表求交，最后只对存活词汇按拼写排序输出；不修改原对象。重复成员和重复关联不影响交集。Python 流式保存 intern 字符串的 frozenset，复制最小集合后求交。三者均流式输出。T 为输入字符数、A 为最多关联数、K 为组大小、W 为词长；ID 求交 O(KA)，拼写排序 O(A log A·W)，哈希为通常期望界。共享不同词汇而非逐对象重复，且不保存完整输入输出。保留简单集合版；当前Java/Rust覆盖使用不同的有序数组/整数ID替代版。

通过评测的 Go 1.14 x64 版本耗时 0.062 秒，基础版为 0.765 秒，内存为 10 348 KB，基础版为 8908 KB。

在先前的比较快照中，基础实现 [1700_implementation.java](1700_implementation.java), [1700_implementation.rs](1700_implementation.rs) 的时间和内存均符合前 15% 或前十名的收录规则。其测量结果保留在简单版本表中。

将各组关联词存入排序数组，用双指针求交集，并逐条输出查询结果。通过的提交 11324225 用时 0.250 秒、占用 8 536 KB；简单版用时 0.437 秒、占用 12376 KB。

### 新的已通过版本

以下版本使用统一的[排名标准](../../RATING_CRITERIA.md)，并具有精确源码的 Accepted 证据。此前的性能讨论记录历史提交及快照，不构成另一套现行准入规则。有意义的简单版本及此前不同的实现均保留。

`1700_hashing_sorting_optimized.rs`. 为关联词分配字典序编号，从最小集合开始求有序整数集合的交集，每个查询对象仅查找一次。A 为关联条目数，Q 为查询对象名总数，W 为参与集合的长度总和，I/O 为输入输出大小。 C 入口直接调用求解函数，返回前刷新 Rust 输出；保留普通入口的原实现。

Rust广义界中A为所有联想出现项，Q为所有查询名，W为参与整数列表长度之和，I/O为总字符输入/输出，H≥1为最大词长。字典序ID排序比较字符串，O(A log(A+1)·H)，并保守覆盖每对象整数排序。查询引用按长度排序O(Q log(Q+1))，求交O(W)。期望总时间O(A H log(A+1)+Q log(Q+1)+W+I+O)，辅助空间O(A+I+O)。题定H≤250，但广义公式不能略去。名称/词汇借用保留的输入，rank/order/词汇数组及整数列表O(A)，累计全部输出。

Accepted #11329024 (Rust 1.75 x64): **0.046 s / 5216 KB**. 历史对照: `1700_implementation.rs` (Rust 1.75 x64) — 0.593 s / 3584 KB (#11289079).

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1700_implementation.cpp](1700_implementation.cpp) | G++ 13.2 x64 | implementation | O((n + m · L) · L log(n + L)) | AC | 0.343 s | 7776 KB | 11329300 |
| [1700_implementation.go](1700_implementation.go) | Go 1.14 x64 | implementation | O((n + m · L) · L log(n + L)) | AC | 0.765 s | 8908 KB | 11289071 |
| [1700_implementation.java](1700_implementation.java) | Java 1.8 | implementation | O((n + m · L) · L log(n + L)) | AC | 0.421 s | 12352 KB | 11329305 |
| [1700_implementation.py](1700_implementation.py) | Python 3.12 x64 | implementation | O((n + m · L) · L log(n + L)) | AC | 0.359 s | 13596 KB | 11329306 |
| [1700_implementation.rs](1700_implementation.rs) | Rust 1.75 x64 | implementation | O((n + m · L) · L log(n + L)) | AC | 0.546 s | 3604 KB | 11329307 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1700_hashing_sorting.cpp](1700_hashing_sorting.cpp) | G++ 13.2 x64 | hashing, sorting | O(T + nA log A + m(KA + A log A·W)) expected | AC | 0.046 s | 6148 KB | 11315323 |
| [1700_hashing_sorting.go](1700_hashing_sorting.go) | Go 1.14 x64 | hashing, sorting | O(T + nA log A + m(KA + A log A·W)) expected | AC | 0.062 s | 10348 KB | 11315329 |
| [1700_implementation_optimized.py](1700_implementation_optimized.py) | Python 3.12 x64 | implementation | O(T + m(KA + A log A·W)) expected | AC | 0.343 s | 8920 KB | 11315330 |
| [1700_sorting.java](1700_sorting.java) | Java 1.8 | sorting | O((n + m · L) · L log(n + L)) | AC | 0.250 s | 8 536 KB | 11324225 |
| [1700_hashing_sorting_optimized.rs](1700_hashing_sorting_optimized.rs) | Rust 1.75 x64 | hashing, sorting | O(A H log(A+1) + Q log(Q+1) + W + I + O) expected time; O(A+I+O) space | AC | 0.046 s | 5216 KB | 11329024 |

**当前测量。** 解法表记录所保留精确源码的最新 Accepted 结果。此前的性能比较描述历史提交；当前准入遵循统一的[排名标准](../../RATING_CRITERIA.md)。
