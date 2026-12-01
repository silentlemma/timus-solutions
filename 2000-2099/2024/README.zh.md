# 2024. 选择完整的颜色组

[Timus 2024](https://acm.timus.ru/problem.aspx?space=1&num=2024) · 难度 339 · sorting, combinatorics

原题作者 Nikita Sivukhin，出自 2014 年乌拉尔地区团体程序设计竞赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

字符串的每个位置代表一个不同对象，该位置的小写字母表示颜色。选择一个至多包含 `k` 种颜色的子集，
求最大对象数量及达到最大数量的不同子集个数。两个子集不同，当且仅当某个对象下标只属于其中一个。
改变顺序或选择不存在的颜色名称，不会产生新的对象子集。

限制：`1 ≤ n ≤ 100000`、`1 ≤ k ≤ 26`，颜色为 `a` 至 `z`。时间 1 秒，内存 64 MB。
计数要求精确整数，没有取模。

## 输入

第一行是长度为 `n` 的颜色字符串，不单独给出 `n`。第二行是 `k`。

## 输出

输出两个以空格分隔的整数：最大子集大小，以及达到这个大小的子集个数。

## 评测方式

按记号逐个比较输出。

## 样例

```
qxyqxz
1
```

```
2 2
```

```
zzxyxzy
2
```

```
5 2
```

## 解法

统计全部 26 种颜色的频数，包含零频数，并按降序排序。前 `k` 个频数之和就是最大大小。
令 `b` 为排序后第 `k` 个频数。

若 `b = 0`，实际出现的颜色不足 `k` 种，可以选中全部对象，而这样的子集只有一个。
选择不同的缺失颜色不会改变对象下标集合。

否则，设严格大于 `b` 的频数有 `g` 个，等于 `b` 的有 `t` 个。最优子集必须选择全部
`g` 个较大组，再从 `t` 个边界组中选择 `r = k-g` 个，因此方案数为 `C(t,r)`。

为什么可以只考虑完整颜色组？如果已选某个颜色，却漏掉该颜色的一个对象，补上这个对象会增加大小，
而不会增加颜色种数，所以原子集不可能最优。若还允许增加颜色，加入任意剩余非空组也能改进大小。
因此应选频数最大的 `k` 个非空组；实际组数不足 `k` 时全选。

如果选中了较小组却未选较大组，交换两组会严格增大大小。所以高于边界 `b` 的组全部必选，
低于边界的全部排除，只有相同正频数的边界组可以选择。任意 `r` 个边界组的总大小相同。
这些组非空，不同选择一定对应不同的对象下标集合；颜色确定后必须包含组内全部对象，没有组内额外选择。

计算组合数时取 `q = min(r,t-r)`，初始化 `ways = 1`，对 `i = 1..q` 执行
`ways = ways * (t-i+1) / i`。每步结果都是 `C(t,i)`，所以整除没有误差。
乘法使用宽整数，不能先算阶乘：最终答案至多 `C(26,13) = 10400600`，但 `26!` 超出 64 位。

第一个样例频数为 q=2、x=2、y=1、z=1，限一种颜色时选择完整 q 组或 x 组，大小为 2，共两种最优子集。第二个 z=3、x=2、y=2，所有 z 对象必选，再选 x 或 y 组，大小为 5，共两种。

设字母表大小为 `σ`，时间为 `O(n + σ log σ)`，频数空间为 `O(σ)`。
本题 `σ = 26`，所以时间为 `O(n)`。程序缓存输入字符串，总额外空间为 `O(n + σ)`，
固定字母表下为 `O(n)`。也可以在完整组上做限制组数的背包，统计后用 `O(σk)` 工作，适合独立验证。

注意事项：

- 限制的是颜色种数，而非对象个数。
- 同色对象下标仍不同，但最优选择必须包含所选组的全部对象。
- 计数的是子集而非排列；零频数不增加方案。
- 正确处理边界相同频数，以及 `k = 1`、`k = 26`。
- 不要使用阶乘或浮点数计算精确方案数。

## 优化解法

C++ 和 Rust 边读单词边统计频次，无需保存单词。排序 26 个计数器，找到频次等于分界值的区间。仍用乘法递推计算在并列颜色中选择的方案数。中间乘积不超过 26·C(26, 13)，可用 32 位整数保存。

Java 复用达标简单 [2024_sorting_combinatorics.java](2024_sorting_combinatorics.java) #11328363（0.093 秒／1224 KB），保存时间排名 1/61、内存 4/61，两项满足通常统一规则。Go 使用 [2024_combinatorics_parsing_optimized.go](2024_combinatorics_parsing_optimized.go) #11329328（0.015 秒／1468 KB）。精确 Go 1.14 唯一对手 #10788003（0.015 秒／1540 KB）给出强制上限 0.031 秒、1771.00 KB，两项满足。简单 Go #11292833（0.046 秒／1772 KB）两项超限，保留教学版。Python 使用 [2024_sorting_combinatorics_optimized.py](2024_sorting_combinatorics_optimized.py) #11328620（0.078 秒／876 KB）。精确 CPython 3.12 有六个对手，选第三个 #11152194（0.078 秒／1068 KB），时间上限 0.093 秒。自身内存小于 1024 KB 豁免，简单 Python #11292836（0.109 秒／776 KB）时间超限。语言族排名不能替代强制小样本比较。所有有意义的简单版保留，达标源码不复制。

### 新的已通过版本

以下版本使用统一的[排名标准](../../RATING_CRITERIA.md)，并具有精确源码的 Accepted 证据。此前的性能讨论记录历史提交及快照，不构成另一套现行准入规则。有意义的简单版本及此前不同的实现均保留。

`2024_sorting_combinatorics_optimized.py`. 用内置字符串计数统计所需字母，原来的计数公式不变。 独立程序先刷新两个输出流，再调用 os._exit(0)，在完整答案写出后跳过解释器清理。这只改变进程结束方式，不改变数学算法；简单版本仍保留。

Accepted #11328620 (Python 3.12 x64): **0.078 s / 876 KB**. 历史对照: `2024_sorting_combinatorics.py` (Python 3.12 x64) — 0.109 s / 776 KB (#11292836).


`2024_combinatorics_parsing_optimized.go`. 选择一个字母时扫描最大值及并列数，选择整个字母表时直接取总长度；其余限制保留一般频数排序和精确边界二项式计数。 词元转换及数值输出按实际类型专门化，移除未使用的通用分支，保留算法和注释。

此精确源码有独立 Accepted，并满足统一的[排名标准](../../RATING_CRITERIA.md)。下述时间与内存来自同一次提交，重复测量可能因评测计时而不同。保留已有简单版本和不同的优化版本。

Accepted #11329328 (Go 1.14 x64): **0.015 s / 1468 KB**.

## 各语言说明

以下说明针对基础实现。

C++、Go、Rust 用 64 位整数计算组合数，Java 用 `long`，Python 的整数保持精确。
频数之和用普通整数即可。Java 按升序排序并取最后 `k` 项，其余版本按降序取前 `k` 项。
Go 使用带缓冲读取器的 `fmt.Fscan`，可读入 100000 字符的单个 token，不受 Scanner 默认长度上限影响。
CPython 使用相同的线性扫描。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [2024_sorting_combinatorics.cpp](2024_sorting_combinatorics.cpp) | G++ 13.2 x64 | sorting, combinatorics | O(n) | AC | 0.015 s | 668 KB | 11292830 |
| [2024_sorting_combinatorics.go](2024_sorting_combinatorics.go) | Go 1.14 x64 | sorting, combinatorics | O(n) | AC | 0.046 s | 1772 KB | 11292833 |
| [2024_sorting_combinatorics.java](2024_sorting_combinatorics.java) | Java 1.8 | sorting, combinatorics | O(n) | AC | 0.093 s | 1224 KB | 11328363 |
| [2024_sorting_combinatorics.py](2024_sorting_combinatorics.py) | Python 3.12 x64 | sorting, combinatorics | O(n) | AC | 0.109 s | 776 KB | 11292836 |
| [2024_sorting_combinatorics.rs](2024_sorting_combinatorics.rs) | Rust 1.75 x64 | sorting, combinatorics | O(n) | AC | 0.046 s | 472 KB | 11292855 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [2024_sorting_combinatorics_optimized.cpp](2024_sorting_combinatorics_optimized.cpp) | G++ 13.2 x64 | sorting, combinatorics | O(n) | AC | 0.015 s | 120 KB | 11310461 |
| [2024_sorting_combinatorics_optimized.rs](2024_sorting_combinatorics_optimized.rs) \* | Rust 1.75 x64 | sorting, combinatorics | O(n) | AC | 0.046 s | 212 KB | 11310463 |
| [2024_sorting_combinatorics_optimized.py](2024_sorting_combinatorics_optimized.py) | Python 3.12 x64 | sorting, combinatorics | O(n) | AC | 0.078 s | 876 KB | 11328620 |
| [2024_combinatorics_parsing_optimized.go](2024_combinatorics_parsing_optimized.go) | Go 1.14 x64 | combinatorics, parsing | O(n) | AC | 0.015 s | 1468 KB | 11329328 |

\* 已接受。Rust 保存的完整语言排名表即使回退到所有编译器版本也无合格对手，数值排名未知，并非实测失败。现有定性批准适用于优化 #11310463 相对 C++ #11310461，候选／参考源码与英文条件绑定未变。它是记录中的模型辅助批量审查，人工处理有标记或无效回答，不新声称独立逐份人工证明。保留原未知排名标记；定性批准不虚构数值名次。
