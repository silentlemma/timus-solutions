# 1208. 没有共同队员的传奇队伍最多有几支

[Timus 1208](https://acm.timus.ru/problem.aspx?space=1&num=1208) · 难度 210 · bitmask, dp

原题作者 Leonid Volkov，出自 2002 年 3 月乌拉尔国立大学团体赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

从 `1 ≤ K ≤ 18` 支队伍中选择尽可能多支，使任意两支所选队伍没有共同成员。
每队恰有三个不同姓名，每个姓名至多 20 个小写拉丁字母；同一姓名可以出现在多队。
时间限制 0.5 秒，内存限制 64 MB。

## 输入

第一行是整数 K（1 ≤ K ≤ 18）。接下来 K 行每行列出一队的三个不同名字。每个名字由 1 到 20 个小写拉丁字母组成。

## 输出

能参赛的最多队伍数。

## 评测方式

检查器按顺序比较答案词元，忽略空白分隔符的差异。

## 样例

### 样例 1

输入：

```
6
ada bob cyan
bob dana ember
dana finn gray
finn ada haze
elm fir oak
pine ash birch
```

输出：

```
4
```

## 解法

两队成员集合相交就冲突。对每队 `i` 保存冲突掩码 `clash[i]`，包含自己。
对于剩余集合 `S`，取最低位队伍 `i`。任何合法选择要么不选它，
要么选它并删除所有与它冲突的队伍：

`best(S) = max(best(S 去掉 i), 1 + best(S 去掉 clash[i]))`。

两种情况覆盖所有可能，空集答案为零。新掩码都清掉 `i`，数值严格变小，
原生语言基线因而按掩码递增填表。Python 用 `lru_cache` 惰性求同一递推，
不一定访问所有掩码。姓名长度有界时，时间 `O(2^K + K²)`，表或记忆化
最多占 `O(2^K)` 空间。五份原 Accepted 基线逐字节保留。
姓名出现在不同列仍然冲突，相同队伍被列两次也不能同时选择。

另一份 Python 解法将队伍分成两半。先求左半每个子集的最优值，再枚举右半的独立集，每选一队就清除冲突的左半位。到叶子时查表取最佳补集。时间 O(K² + 2^(K/2))，空间 O(K + 2^(K/2))。在 PyPy 上比 CPython 的记忆化版本省内存但更慢。

## 优化解法

搜索只保留与已选队伍相容的队伍。选一队就删除它和冲突队伍，否则只删它，两条分支都使掩码变小。若全部选入也无法改进当前最优值，则剪枝。剩余队伍之间无冲突时可全选。优先考虑冲突最多的队伍有利于剪枝。每个结点用 O(K) 时间统计邻居，因此最坏时间为 O(K² + K·2^K)，名字长度有限时掩码和递归占用 O(K) 空间。

## 各语言说明

C++、Go 和 Rust 两两比较队伍中的名字。Java 按完整名字合并所属队伍的掩码。搜索版在四种语言中均节省内存，C++ 耗时持平，另三种更快。Rust 没有可比较的其他提交，因而采用算法审查。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1208_bitmask.cpp](1208_bitmask.cpp) | G++ 13.2 x64 | bitmask | O(2^K + K^2) | AC | 0.015 s | 976 KB | 11283611 |
| [1208_bitmask.go](1208_bitmask.go) | Go 1.14 x64 | bitmask | O(2^K + K^2) | AC | 0.062 s | 3204 KB | 11283615 |
| [1208_bitmask.java](1208_bitmask.java) | Java 1.8 | bitmask | O(2^K + K^2) | AC | 0.109 s | 2688 KB | 11283617 |
| [1208_bitmask.py](1208_bitmask.py) | Python 3.12 x64 | bitmask | O(2^K + K^2) | AC | 0.078 s | 456 KB | 11283616 |
| [1208_bitmask.rs](1208_bitmask.rs) | Rust 1.75 x64 | bitmask | O(2^K + K^2) | AC | 0.046 s | 684 KB | 11283620 |
| [1208_bitmask_dp.py](1208_bitmask_dp.py) | PyPy 3.10 x64 | bitmask, dp | O(K^2 + 2^(K/2)) time, O(2^(K/2)+K) memory | AC | 0.125 s | 296 KB | 11309782 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1208_backtracking_bitmask_optimized.cpp](1208_backtracking_bitmask_optimized.cpp) | G++ 13.2 x64 | backtracking, bitmask | O(K 2^K + K^2) | AC | 0.015 s | 176 KB | 11308198 |
| [1208_backtracking_bitmask_optimized.go](1208_backtracking_bitmask_optimized.go) | Go 1.14 x64 | backtracking, bitmask | O(K 2^K + K^2) | AC | 0.031 s | 1104 KB | 11308199 |
| [1208_backtracking_bitmask_optimized.java](1208_backtracking_bitmask_optimized.java) | Java 1.8 | backtracking, bitmask | O(K 2^K + K^2) | AC | 0.093 s | 456 KB | 11326964 |
| [1208_backtracking_bitmask_optimized.rs](1208_backtracking_bitmask_optimized.rs) | Rust 1.75 x64 | backtracking, bitmask | O(K 2^K + K^2) | AC | 0.015 s | 236 KB | 11341770 |
