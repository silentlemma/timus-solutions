# 2015. 选择负担得起的住房与居住方式

[Timus 2015](https://acm.timus.ru/problem.aspx?space=1&num=2015) · 难度 300 · bruteforce

原题作者 Eugene Kurpilyansky，出自 NEERC 2014 东部分区赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

选择一套住房，独住或与列表中的一位朋友合住。独住可选一室或两室；合住只能选两室。独住支付全部租金，合住时双方各付恰好一半，并各自满足预算。总分为住房收益加对应房间数的独住收益，或加所选朋友的收益。求任意可负担的最高分方案；只有完全无可行方案时才报告无法租房。

## 输入

首先是自身预算及一室、两室独住收益。然后 `n`，`0 ≤ n ≤ 256`，及 `n` 对朋友预算与收益。再给 `m`，`1 ≤ m ≤ 256`，及 `m` 组三元组：房间数（1 或 2）、完整租金、住房收益。预算与租金都是 1 到 100,000 的整数，收益为 0 到 100,000。朋友与住房按输入顺序从 1 编号。时间限制 1 秒，内存 64 MB。

## 输出

独住住房 `i` 输出 `You should rent the apartment #i alone.`；与朋友 `j` 合住输出 `You should rent the apartment #i with the friend #j.`。无可行方案输出 `Forget about apartments. Live in the dormitory.`。将 `i,j` 替换为编号，保留英文、空格、`#` 和句号。

## 评测方式

检查器核对句子、编号、房间数和两人的预算，并把得分与最优值比较；任何最优选择都被接受，只有在什么都租不起时才接受拒绝的答复。

## 样例

```
7 3 5
1
4 6
2
1 7 9
2 15 40
```

```
You should rent the apartment #1 alone.
```

```
8 0 1
2
4 9
6 5
2
2 9 8
1 8 12
```

```
You should rent the apartment #1 with the friend #2.
```

```
3 0 4
0
1
2 7 99
```

```
Forget about apartments. Live in the dormitory.
```

第一例住房 1 独住得 9+3=12；另一套租金 15，半价 7.5 超过自身预算 7。第二例住房 1 每人需付 4.5：收益较高的朋友 1 付不起，朋友 2 合住得 8+5=13，超过住房 2 独住的 12。最后无朋友，租金 7 超过预算 3。

## 解法

顺序枚举住房。若全租金不超过自身预算，考虑 `住房收益+独住收益[房间数−1]`。若是两室，再枚举每位朋友。合住当且仅当 `租金≤2·自身预算` 且 `租金≤2·朋友预算`，得分为 `住房收益+朋友收益`。加倍比较对奇数租金也精确，无需除法或浮点数。

保存最高分及两个编号。最高分初始化为 −1，小于所有合法得分；只有严格更好才替换，这给出确定的平分选择，但评测不要求该顺序。内部用朋友编号零表示独住。若从未更新，就输出无法租房。

任意合法方案必为独住一套住房，或与一位朋友合住两室。循环覆盖全部可能，且恰好排除付款超过任一预算的选项。候选得分也恰为相关两项收益之和。归纳可知已保存方案始终是已检查可行选项中的最高分，所以结束时全局最优，或确实无解。负的初始值确保零分可行方案不会被当成无解。

至多检查 `m(n+1) ≤ 65,792` 个候选，时间 `O(m(n+1))`，也包含 `n=0`。输入占空间 `O(n+m)`，选择状态额外 `O(1)`。得分与加倍预算至多 200,000，普通有符号整数足够。另一做法是按预算排序朋友并查询可负担的最大收益，但本题范围下枚举已足够。

## 优化解法

按预算排序朋友。对每个后缀保存最大收益及其原始编号。若自己能承担两居室租金的一半，二分查找预算翻倍后达到租金的第一位朋友。所有合格朋友恰好构成该后缀。将其最优收益与独住方案比较。对 n 位朋友和 m 套住房，时间 O(n + S(n) + m log(n+2))，工作空间 O(n+1)。S(n) 为排序 n 位朋友的时间。C++ 和 Rust 的排序耗时 O(n log(n+2))。Java 8 对 long 键排序，通常耗时 O(n log(n+2))，保守最坏上界为 O(n²)。高位存储预算，低位保留原始下标。即使没有朋友，仍需线性时间读取并检查 m 套住房。

与表中的基础版本相比，本次记录有以下差异。相差一个计时刻度不能证明稳定加速。

- **C++** — 比较时将历史成绩 0.001 秒按下限 0.015 秒计，两者用时相同。优化版占用的内存更少。
- **Rust** — 耗时更短，内存更少。
- **Java** — 耗时更短，内存更多。

## 各语言说明

C++ 和 Java 使用后缀下标。Rust 在每条记录内写入最优收益和编号，同时保留原预算，故二分查找仍有效。Go 和 Python 直接枚举朋友。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [2015_bruteforce.cpp](2015_bruteforce.cpp) | G++ 13.2 x64 | bruteforce | O(m (n + 1)) | AC | 0.015 s | 404 KB | 11292526 |
| [2015_bruteforce.go](2015_bruteforce.go) | Go 1.14 x64 | bruteforce | O(m (n + 1)) | AC | 0.015 s | 1136 KB | 11292536 |
| [2015_bruteforce.java](2015_bruteforce.java) | Java 1.8 | bruteforce | O(m (n + 1)) | AC | 0.109 s | 368 KB | 11325564 |
| [2015_bruteforce.py](2015_bruteforce.py) | Python 3.12 x64 | bruteforce | O(m (n + 1)) | AC | 0.078 s | 584 KB | 11292543 |
| [2015_bruteforce.rs](2015_bruteforce.rs) | Rust 1.75 x64 | bruteforce | O(m (n + 1)) | AC | 0.031 s | 240 KB | 11292565 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [2015_binary_search_sorting_optimized.cpp](2015_binary_search_sorting_optimized.cpp) | G++ 13.2 x64 | binary_search, sorting | O((n+m) log(n+2)) | AC | 0.001 s | 116 KB | 11310956 |
| [2015_sorting_binary_search_optimized.rs](2015_sorting_binary_search_optimized.rs) | Rust 1.75 x64 | sorting, binary_search | O((n+m) log(n+2)) | AC | 0.015 s | 68 KB | 11311237 |
| [2015_sorting_binary_search_optimized.java](2015_sorting_binary_search_optimized.java) | Java 1.8 | sorting, binary_search | O(n+S(n)+m log(n+2)) | AC | 0.093 s | 552 KB | 11344022 |
