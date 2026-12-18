# 1122. 把 4 × 4 棋盘变成单一颜色的最少步数

[Timus 1122](https://acm.timus.ru/problem.aspx?space=1&num=1122) · 难度 251 · bitmask

原题作者 Leonid Volkov、Oleg Kats 和 Alexander Somov，出自 2001 年 10 月 USU Open Collegiate Programming Contest（Junior Session）。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

`4 × 4` 的棋盘上放着双面棋子，白面（`W`）或黑面（`B`）朝上。一步选择一个格子，并翻转以它为中心的固定 `3 × 3`
模板所标记的棋子；模板可以任意，不必对称，超出棋盘的部分忽略。求使全部 16 枚棋子同色的最少步数，或输出 `Impossible`。

时间限制：1 秒。内存限制：64 MB。

## 输入

四行棋盘，然后三行模板（`1` 表示翻转，`0` 表示不翻）。

## 输出

最少步数，或 `Impossible`。

## 评测方式

输出按记号逐个比较；多余的空白字符无关紧要。

## 样例

### 样例 1

输入：

```
BBWW
BWWW
WWBW
WWWB
100
011
010
```

输出：

```
2
```

## 解法

用位掩码表示时，一步就是把棋盘与该格子的固定掩码做异或。异或可交换，同一格走两次会相互抵消，所以任何走法都等价于一个格子集合，每个格子用一次。集合只有
`2^16` 个：用去掉最低格子的集合推出每个集合的总翻转，`flips[s] = flips[s − lowest] ^ move[lowest]`，再取翻转结果等于棋盘（全白）或棋盘全部取反（全黑）的最小集合。`O(2^16)`。

穷举基础版保留每个 2^16 子集的翻转效果及 16 个操作掩码：
O(2^16) 辅助字。顺序遍历子集仍需该表。输入只有七行短文本，
输出为一个有界记号。折半版至多保留 2^8 个最便宜左效果，
以标量状态按 Gray 序扫描右效果：O(2^8) 个条目加 16 个操作
掩码，哈希容器开销也计入。固定 4x4 棋盘使这些界数值上恒定。

注意事项：

- 两种颜色都是合法目标，所以两个目标都要试；
- 模板以所选格子为中心，只有落在棋盘外的标记才会被忽略。只有中心有标记时，即使在角落也恰好翻转一个棋子（测试 05）。
- 如果只标记模板左上角，就无法翻转最后一行或最后一列。若这些格子有两种颜色，则无解。

## 优化解法

把 16 个操作分成两个各含八个操作的集合。用格雷码顺序枚举每一半，只改变一个操作即可更新 XOR 效果。对左半每种效果，只保存最少操作数。右半效果为 `r`、目标为 `t` 时，在左半查找 `t XOR r`，并分别尝试两种最终颜色。任意操作子集都有唯一的左右划分，即使操作效果线性相关，丢弃更贵的同效果左半表示也不会丢失最优解。这样只枚举两个 `2^8` 列表，而非 `2^16` 个子集。使用哈希表时，期望时间和空间为 `O(2^8)`；哈希表最坏时间可能是记录数的平方。

## 各语言说明

五个基础版都枚举 2^16 子集；Python 用 bit_length 及
bin(...).count("1")。五个快速版保留左效果哈希表，扫描右半时
查询它，不保留两个完整表。Java 还把基础版 Scanner 换为
4096 字节自写读取器；除搜索算法外也改变输入输出。

细微的用时差异可能随评测计时器的一个刻度而波动。

在表中所列的运行中，优化版与对应基础版的比较如下。

- C++、Java：用时相同，内存减少。
- Go、Python、Rust：用时和内存都减少。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1122_bitmask.cpp](1122_bitmask.cpp) | G++ 13.2 x64 | bitmask | O(2^16) | AC | 0.015 s | 428 KB | 11279286 |
| [1122_bitmask.go](1122_bitmask.go) | Go 1.14 x64 | bitmask | O(2^16) | AC | 0.031 s | 1608 KB | 11279289 |
| [1122_bitmask.java](1122_bitmask.java) | Java 1.8 | bitmask | O(2^16) | AC | 0.109 s | 1852 KB | 11279292 |
| [1122_bitmask.py](1122_bitmask.py) | Python 3.12 x64 | bitmask | O(2^16) | AC | 0.109 s | 3192 KB | 11279291 |
| [1122_bitmask.rs](1122_bitmask.rs) | Rust 1.75 x64 | bitmask | O(2^16) | AC | 0.031 s | 736 KB | 11279293 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1122_bitmask_meet_in_middle_optimized.cpp](1122_bitmask_meet_in_middle_optimized.cpp) | G++ 13.2 x64 | bitmask, meet_in_middle | O(2^8) expected | AC | 0.015 s | 184 KB | 11342582 |
| [1122_bitmask_meet_in_middle_optimized.go](1122_bitmask_meet_in_middle_optimized.go) | Go 1.14 x64 | bitmask, meet_in_middle | O(2^8) expected | AC | 0.015 s | 1220 KB | 11342584 |
| [1122_bitmask_meet_in_middle_optimized.java](1122_bitmask_meet_in_middle_optimized.java) | Java 1.8 | bitmask, meet_in_middle | O(2^8) expected | AC | 0.109 s | 500 KB | 11342586 |
| [1122_bitmask_meet_in_middle_optimized.py](1122_bitmask_meet_in_middle_optimized.py) | Python 3.12 x64 | bitmask, meet_in_middle | O(2^8) expected | AC | 0.093 s | 664 KB | 11342588 |
| [1122_bitmask_meet_in_middle_optimized.rs](1122_bitmask_meet_in_middle_optimized.rs) | Rust 1.75 x64 | bitmask, meet_in_middle | O(2^8) expected | AC | 0.015 s | 424 KB | 11342608 |
