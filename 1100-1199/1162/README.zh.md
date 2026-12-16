# 1162. 有利可图的货币兑换

[Timus 1162](https://acm.timus.ru/problem.aspx?space=1&num=1162) · 难度 185 · shortest_paths

原题作者 Nick Durov，出自 2001 年 ACM ICPC 东北欧区域赛北部分区赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

有 `N ≤ 100` 种货币和 `M ≤ 100` 个兑换点，每个兑换点在两种货币之间双向兑换，
每个方向有各自的汇率和手续费：兑换 `x` 得到 `(x − 手续费)·汇率`，金额任何时候
都不能为负。初始持有 `V` 单位的货币 `S`，判断是否存在一系列兑换，最后回到货币
`S` 且金额大于 `V`。

时间限制：1 秒。内存限制：64 MB。

## 输入

先 N、M、S、V，随后 M 行各按 A B R_AB C_AB R_BA C_BA。
A,B 是 1..N 的货币编号；R_AB,C_AB 为 A→B 的汇率、手续费，
R_BA,C_BA 为反向。费用用源货币支付，同一对可有多个兑换点。

`1 ≤ S ≤ N ≤ 100`，`1 ≤ M ≤ 100`，`0 ≤ V ≤ 1000`。
汇率范围为 `[0.01, 100]`，手续费范围为 `[0, 100]`，两者最多有两位小数。
`V` 的小数位数没有限制。任意不重复使用兑换点的兑换序列，其最终金额与初始
金额之比小于 `10000`。

## 输出

`YES` 或 `NO`。

## 评测方式

按单个答案词比较。测试覆盖零余额、平行兑换点、极小利润以及远处的获利环。生成的汇率不超过 1.09，即使经过 100 个不同的兑换点，资金倍率也至多为 1.09¹⁰⁰ < 10⁴。

## 样例

### 样例 1

输入：

```
3 2 1 7.00
1 2 1.00 0.50 1.00 0.50
2 3 1.25 1.00 1.00 1.00
```

输出：

```
NO
```

### 样例 2

输入：

```
3 2 1 20.00
1 2 1.00 0.50 1.00 0.50
2 3 1.25 1.00 1.00 1.00
```

输出：

```
YES
```

## 解法

货币是顶点，兑换方向是边；当 `x≥fee` 时可得到 `(x−fee)·rate`。
五份简单版本使用同步 Bellman–Ford：第 `j` 轮后 `best[c]` 是至多 `j`
次兑换可达的最大金额，下一轮只读旧数组并写另一个数组。正汇率使后续操作
单调，因此每个货币只保留最大金额不会丢失更好的可行后续。不可达与可达零值
须区别。

使用精确整数。令 `P=max(2,V的小数位数)`，初始共同分母 `D=10^P`；汇率和
手续费保存为整数百分位 `R,C`。若分子 `x<C·D/100`，跳过；否则新分子为
`(x−C·D/100)·R`，新分母为 `100D`。每轮保留金额和初始本金也乘 100。
不截断 V 的小数位，不用浮点数或 epsilon。

源货币超过初值立即 YES。整轮无改进就是不动点，答案 NO。第 `N` 轮仍改进
则存在可获利环：若改进路径的所有重复顶点段均未增加入口金额，删去它们
不会破坏可行性，也不会降低单调的后缀，剩余至多 `N−1` 条边的简单路径，
与第 N 轮新改进矛盾。环是 `A·x−B`、`B≥0`；在 `x≥0` 严格增益意味着
`A>1`，重复后金额无界。每个点有正汇率反向边，资金足够时可支付回到 S 的
手续费并超过 V。零本金不会增长。

## 优化解法

C++、Java 和 Rust 每个块存九位十进制数字并复用空间。C++ 和 Java 只在 S 的连通分量内迭代。若其中有 K 种货币，同样的环论证表明 K 轮足够。Go 将汇率和手续费直接读成百分之一单位的整数，复用独立的临时大整数。实测 C++、Java 和 Go 的时间与内存均下降，Rust 时间相同而内存更少。比较时低于 0.015 秒的记录按 0.015 秒计。

## 各语言说明

基础版 C++ 和 Rust 使用百进制，Go 使用 `big.Int`，Java 使用 `BigInteger`，Python 使用内置整数。CPython 基础版已达到排名要求。

设输入有 I 字节，小数位数 P 至少取 2。每笔金额有 O(P+N) 位。每轮复制 N 个状态，扫描 2M 个方向，乘数有界。计入十进制转换，所有版本至多需要 O(I + P² + N(N+M)(P+N)) 次数位运算和 O(I + M + N(P+N)) 空间。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1162_shortest_paths.cpp](1162_shortest_paths.cpp) | G++ 13.2 x64 | shortest_paths | O(I + P² + N(N+M)(P+N)) | AC | 0.046 s | 676 KB | 11308458 |
| [1162_shortest_paths.go](1162_shortest_paths.go) | Go 1.14 x64 | shortest_paths | O(I + P² + N(N+M)(P+N)) | AC | 0.031 s | 5436 KB | 11308459 |
| [1162_shortest_paths.java](1162_shortest_paths.java) | Java 1.8 | shortest_paths | O(I + P² + N(N+M)(P+N)) | AC | 0.125 s | 4932 KB | 11308466 |
| [1162_shortest_paths.py](1162_shortest_paths.py) | Python 3.12 x64 | shortest_paths | O(I + P² + N(N+M)(P+N)) | AC | 0.078 s | 708 KB | 11308471 |
| [1162_shortest_paths.rs](1162_shortest_paths.rs) | Rust 1.75 x64 | shortest_paths | O(I + P² + N(N+M)(P+N)) | AC | 0.046 s | 300 KB | 11308481 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1162_shortest_paths_optimized.cpp](1162_shortest_paths_optimized.cpp) | G++ 13.2 x64 | shortest_paths | O(I + P² + N(N+M)(P+N)) | AC | 0.001 s | 248 KB | 11326984 |
| [1162_shortest_paths_optimized.java](1162_shortest_paths_optimized.java) | Java 1.8 | shortest_paths | O(I + P² + N(N+M)(P+N)) | AC | 0.093 s | 524 KB | 11327477 |
| [1162_shortest_paths_optimized.rs](1162_shortest_paths_optimized.rs) | Rust 1.75 x64 | shortest_paths | O(I + P² + N(N+M)(P+N)) | AC | 0.046 s | 128 KB | 11325629 |
| [1162_parsing_optimized.go](1162_parsing_optimized.go) | Go 1.14 x64 | parsing | O(I + P² + N(N+M)(P+N)) | AC | 0.015 s | 1180 KB | 11331010 |
