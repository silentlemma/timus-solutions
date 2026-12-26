# 1350. 食堂

[Timus 1350](https://acm.timus.ru/problem.aspx?space=1&num=1350) · 难度 384 · implementation

原题作者 Pavel Egorov，出自 2005 年 3 月中学生锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

菜单上有 N ≤ 100 种食材，当天的饭菜用了其中 M 种不同的食材，但不知道是哪几种。K + 1 ≤ 101 名学生吃了这顿饭；
已知哪些食材对每名学生有害。第一个学生吃完后安然无恙。对其余 K 名学生，若饭菜对其一定无害输出 `YES`，若一定
含有对其有害的食材输出 `NO`，两种情况都可能时输出 `MAYBE`。

时间限制：1 秒。内存限制：64 MB。

## 输入

第一行包含整数 N（1 ≤ N ≤ 100），随后 N 行分别给出非空、区分大小写的菜单名称，长度至多 40 个拉丁字母或数字。下一行包含整数 K（1 ≤ K ≤ 100）。随后 K+1 个学生块各以独立一行 Ni（0 ≤ Ni ≤ N）开头，再跟 Ni 行菜单中对该学生有害的产品名称。第零块描述安全用餐的学生。最后一行包含 M（0 ≤ M ≤ N），即菜中不同产品数。

## 输出

K 行，每行 `YES`、`NO` 或 `MAYBE`，顺序对应第零块之后的 K 个学生块。第 i 行答案对应第 i+1 名学生。

## 评测方式

仓库测试精确比较输出记号，记号之间的空白分隔不影响结果。

## 样例

### 样例 1

输入：

```
5
Apple
Bread
Cocoa
Dill
Egg
3
1
Egg
1
Egg
3
Apple
Bread
Cocoa
1
Dill
2
```

输出：

```
YES
NO
MAYBE
```

## 解法

第一个学生没事，所以对其有危险的食材一个都不在饭菜里：饭菜是其余食材（安全集合 S）中的某 M 种。对另一个
危险食材集合为 D 的学生：

- 若 M = 0，或 S 中没有食材属于 D，任何可能的饭菜都无害：`YES`；
- 若 S 中不属于 D 的食材少于 M 种，任何 M 种食材的饭菜都必须取到 D 中的某种：`NO`；
- 否则有的饭菜能避开 D，有的会包含它：`MAYBE`。

输入成本、哈希最坏情况及保留空间见优化实现说明和复杂度表格。

注意事项：

- M = 0 时什么都没吃，大家都没事（测试 02）；
- 名字区分大小写：`Milk` 和 `milk` 是两种食材（测试 04）；
- 不在 S 中的危险食材无关紧要，因为它们不可能出现在饭菜里。

在 400 个最多 6 种食材的随机食堂上，与枚举所有可能饭菜的结果比较过。

## 优化解法

紧凑 C++、Go 和 Rust 为菜单产品分配编号，只保留各产品状态和各学生的危险产品计数。最后出现的学生编号可去除同一列表的重复提及。C++ 和 Rust 二分已排序名称，Go 使用哈希表。设 L ≤ 40 为最大名称长度，T 为危险名称提及总数，I 为输入字节，B 为固定缓冲区。紧凑存储为 O(NL+N+K+B)。排序查找时间为 O(I+(N+T)L log(N+1)+K)。Go 期望时间 O(I+N+T+K)，碰撞时保守最坏为 O(I+(N+T)NL+K)。独立 Java 位集实现为 P 个不同名称编号，每位学生存 W = ceil(P/64) 个字。开放寻址字典在碰撞时比较完整名称，并在去重前按 N 分配。期望时间 O(I+(K+1)W+N)，辅助空间 O(N+PL+(K+1)W+K+B)，包含字典分配。碰撞可使查找变慢，但不改变答案。较慢的额外缓冲 Java 保存在私有归档，清晰基础 Java 保留用于教学，不声称符合快速准入。

## 各语言说明

基础实现保留直观集合与清晰分类逻辑，保留数据的保守空间界为 O(I+(N+T)L+K)。基础 Python 已提供达标覆盖。基础 Java 是正确的教学版本，其独立位集实现提供达标覆盖。优化 Rust 没有合格的他人对手，因此使用与 Accepted 优化 C++ 参考绑定源码的明确算法批准。数值排名仍未知，不虚构名次。真实测量值均成对保留于表中。采用统一[标准](../../../docs/RATING_CRITERIA.md)，包括小样本、时间刻度和严格低于 1024 KB 的内存例外。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1350_implementation.cpp](1350_implementation.cpp) | G++ 13.2 x64 | implementation | O(I+NK log(N+1)) | AC | 0.062 s | 1344 KB | 11285155 |
| [1350_implementation.go](1350_implementation.go) | Go 1.14 x64 | implementation | Expected O(I+NK); worst O(I+N^2 K) | AC | 0.031 s | 2156 KB | 11285156 |
| [1350_implementation.java](1350_implementation.java) | Java 1.8 | implementation | Expected O(I+NK); worst O(I+N^2 K) | AC | 0.140 s | 6524 KB | 11285160 |
| [1350_implementation.py](1350_implementation.py) | Python 3.12 x64 | implementation | Expected O(I+NK); worst O(I+N^2 K) | AC | 0.078 s | 2240 KB | 11285157 |
| [1350_implementation.rs](1350_implementation.rs) | Rust 1.75 x64 | implementation | Expected O(I+NK); worst O(I+N^2 K) | AC | 0.015 s | 1560 KB | 11285161 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1350_implementation_optimized.cpp](1350_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(I+(N+T)L log(N+1)+K) time; O(NL+N+K+B) space | AC | 0.015 s | 428 KB | 11345806 |
| [1350_implementation_optimized.go](1350_implementation_optimized.go) | Go 1.14 x64 | implementation | Expected O(I+N+T+K); worst O(I+(N+T)NL+K); O(NL+N+K+B) space | AC | 0.031 s | 924 KB | 11345808 |
| [1350_implementation_optimized.rs](1350_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(I+(N+T)L log(N+1)+K) time; O(NL+N+K+B) space | AC | 0.015 s | 212 KB | 11345810 |
| [1350_bitmask_implementation_optimized.java](1350_bitmask_implementation_optimized.java) | Java 1.8 | bitmask, implementation | Expected O(I+(K+1)W+N) time; O(N+PL+(K+1)W+K+B) space | AC | 0.109 s | 448 KB | 11326945 |
