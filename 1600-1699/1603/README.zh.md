# 1603. 博学者

[Timus 1603](https://acm.timus.ru/problem.aspx?space=1&num=1603) · 难度 255 · implementation

原题作者 Vladimir Yakovlev，出自 2008 年 3 月 1 日第九届乌拉尔国立大学个人公开赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

一个 4 × 4 的表格中填着小写字母。单词可以沿着水平或竖直相邻的格子组成的路径写出，路径可以在任意处直角转弯，
但不能重复经过同一格。对最多 100 个长度为 1 到 16 的单词，判断能否在表中找到。

时间限制：1 秒。内存限制：64 MB。

## 输入

前四行各含四个小写拉丁字母`a`–`z`。随后字典大小n≤100及n行小写拉丁单词，每词长度1..16。可有重复单词，输出保留每个出现项。

## 输出

每个单词输出 `word: YES` 或 `word: NO`。

## 评测方式

`exact`模式只去掉末尾空白后比较完整输出。前导/内部空格、换行、原单词及大写`YES`/`NO`有意义。每个输入项都输出一行`word: YES`或`word: NO`，保留原顺序和重复项。

## 样例

### 样例 1

输入:

```
abcd
efgh
ijkl
mnop
5
abcg
af
abca
abcdhgfeijklponm
abcg
```

输出:

```
abcg: YES
af: NO
abca: NO
abcdhgfeijklponm: YES
abcg: YES
```

`abcg`在c处向下转弯；`af`要求对角步，`abca`重用a；16字母词沿蛇形遍历全部格。重复项也再次输出。原公开样例保留为测试08。

## 解法

从每个写着首字母的格子开始深度优先搜索，每步走到一个未用过、写着下一个字母的相邻格子。已用过的格子构成 16 位掩码。
重复的字母会让搜索多次进入同一局面：同样的已用格子集合、同样的最后一格、同样的剩余单词。所以失败的
(掩码, 格子) 对会被记住，不再重复搜索；这样的对至多 16·2¹⁶ 个，实际能到达的少得多。另有一个快速检查，
先排除需要某个字母多于表中数量的单词。

结果已在生成的表格上与独立实现对照，包括单一重复字母配长单词的表格。

注意事项：

- 字母计数可以在搜索前排除单词：十五个 `a` 格子无法提供十六个 `a`，唯一的 `b` 格子也不能同时作为单词的两端（测试 04）；
- 重复字母可能导致重复搜索状态，因此应记住失败的 (掩码, 格子) 对；测试 07 有十四个 `a` 格子以及各一个 `b`、`c` 格子，最长的单词能通过字母计数检查；
- 这样的 NO 可能单由奇偶性导致：把表格按国际象棋盘染色，16 格的路径总是在另一种颜色上结束，
  所以首尾格子同色的单词不可能占满全部 16 格（测试 07）；
- 格子不能用两次，而且只能水平或竖直走（测试 03）。

令C=16、L≤16、n≤100、D为不同查询串数、I为输入/输出文本大小、S=C·2^C。教学版每个出现项独立搜索，哈希集合操作期望O(1)时总期望O(I+nS)，记忆O(S)项、递归深度≤L。这是按子集的指数界，不是C的多项式。Java/Python及教学Rust还缓冲O(nL)输出，Python/Rust保留O(I)全文。此题棋盘/字符/邻接存储固定，上述界为活跃搜索数据，不是延迟垃圾回收时实际堆峰值的保证。

教学Python递归闭包引用自身，废弃失败集合可在不可达环中保留到循环垃圾回收。若回收延迟，保留记忆可达O(nS)，即使当前搜索只需O(S)。优化Python在搜索间共享一张大表，旧闭包不捕获各自大表。教学文件保留。

## 优化解法

优化搜索可反转单词以稀有端字母开始，因为棋盘无向，反向路径保持存在性。棋盘双色字母容量排除不可能的奇偶需求。反向后缀域检查邻接时允许重用，所以只是必要剪枝，最终DFS仍禁止重复格。每个未缓存词前重置失败状态。C++/Go/Java/Rust从掩码删去已知存在的终点位：16·2^15位=65536字节。Python共享65536个无符号16位终点掩码，131072字节；重置时临时再分配同样数组。递归深度≤L。

重复查询查找并非免费。C++/Java/Rust线性扫描先前字符串，最坏O(n²L)，最多存n串/结果（C++预留100项）。Go/Python用结果哈希表，通常期望O(nL)哈希/比较，保守碰撞界O(n²L)。每个不同词只搜索一次，稠密表分配/清零及DFS为O((D+1)S)。整批优化时间O(I+(D+1)S+n²L)，含重复查询和输出；辅助空间O(S+nL+I)，具体打包大小如上，S复用而不乘D。测试09重复成功/失败词；测试10含100个长度16且共享14字母前缀的不同词。

- `1603_implementation_optimized.cpp`: 0.015 s / 176 KB; 基础版 `1603_implementation.cpp`: 0.031 s / 452 KB; 相对基础版的变化: 时间 -51.6%, 内存 -61.1%.
- `1603_implementation_optimized.go`: 0.031 s / 988 KB; 基础版 `1603_implementation.go`: 0.031 s / 5708 KB; 相对基础版的变化: 时间 -0.0%, 内存 -82.7%.
- `1603_implementation_optimized.java`: 0.093 s / 620 KB; 基础版 `1603_implementation.java`: 0.109 s / 5228 KB; 相对基础版的变化: 时间 -14.7%, 内存 -88.1%.
- `1603_implementation_optimized.py`: 0.093 s / 1128 KB; 基础版 `1603_implementation.py`: 0.359 s / 21264 KB; 相对基础版的变化: 时间 -74.1%, 内存 -94.7%.
- `1603_implementation_optimized.rs`: 0.031 s / 292 KB; 基础版 `1603_implementation.rs`: 0.062 s / 420 KB; 相对基础版的变化: 时间 -50.0%, 内存 -30.5%.

## 语言说明

五份优化精确Accepted源码均满足当前统一[排名标准](../../RATING_CRITERIA.md)，教学C++也满足。其余教学版为正确性/说明保留，不要求快速排名。Go由`1603_implementation_optimized.go`（#11309252，0.031秒/988 KB）覆盖，而非教学版（#11288126，0.031秒/5708 KB）；时间相同，但只有优化版少于1024 KB、仅按时间评估。优化Python的1128 KB仍检查两项适用指标。无某语言必须第一的单独要求，空样本不证明数值准入。

历史快照为2026年11月1–2日：旧时间/内存名次C++1/1（其他作者条目59/59）、Go1/1（0/0）、Java1/2（2/2）、Python1/1（3/3）、Rust1/1（1/1）。这些是旧配置的存档观察，不是当前名次/准入规则；旧Go空队列不能证明现覆盖源码。表内所有原源码/编译器/Accepted指标配对均未改。

## 解答

简单表包含优先教学源码和保留的 Accepted 替代实现。各语言族的优先基础版见语言说明。

### 简单版本

| 解法 | 语言 | 方法 | 复杂度 | 结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1603_implementation.cpp](1603_implementation.cpp) | G++ 13.2 x64 | implementation | O(I + nS), expected | AC | 0.031 s | 452 KB | 11288124 |
| [1603_implementation.go](1603_implementation.go) | Go 1.14 x64 | implementation | O(I + nS), expected | AC | 0.031 s | 5708 KB | 11288126 |
| [1603_implementation.java](1603_implementation.java) | Java 1.8 | implementation | O(I + nS), expected | AC | 0.109 s | 5228 KB | 11288130 |
| [1603_implementation.py](1603_implementation.py) | Python 3.12 x64 | implementation | O(I + nS), expected | AC | 0.359 s | 21264 KB | 11288128 |
| [1603_implementation.rs](1603_implementation.rs) | Rust 1.75 x64 | implementation | O(I + nS), expected | AC | 0.062 s | 420 KB | 11288131 |

### 优化版本

| 解法 | 语言 | 方法 | 复杂度 | 结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1603_implementation_optimized.cpp](1603_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(I + (D+1)S + n²L) | AC | 0.015 s | 176 KB | 11309250 |
| [1603_implementation_optimized.go](1603_implementation_optimized.go) | Go 1.14 x64 | implementation | O(I + (D+1)S + n²L) | AC | 0.031 s | 988 KB | 11309252 |
| [1603_implementation_optimized.java](1603_implementation_optimized.java) | Java 1.8 | implementation | O(I + (D+1)S + n²L) | AC | 0.093 s | 620 KB | 11309251 |
| [1603_implementation_optimized.py](1603_implementation_optimized.py) | Python 3.12 x64 | implementation | O(I + (D+1)S + n²L) | AC | 0.093 s | 1128 KB | 11309249 |
| [1603_implementation_optimized.rs](1603_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(I + (D+1)S + n²L) | AC | 0.031 s | 292 KB | 11309253 |
