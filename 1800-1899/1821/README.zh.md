# 1821. 错时出发的成绩比较

[Timus 1821](https://acm.timus.ru/problem.aspx?space=1&num=1821) · 难度 178 · sorting

原题作者 Alexander Ipatov 和 Alexey Samsonov，出自 2011 年 3 月 19 日第十二届乌拉尔国立大学公开个人赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

在间隔出发的比赛中，选手依次出发，间隔 30 秒。记分牌显示已到达终点的选手中用时最好的那一位。
按出发顺序给出选手及其比赛用时，列出所有曾出现在记分牌上的选手。

时间限制：0.5 秒。内存限制：64 MB。

## 输入

n（1 ≤ n ≤ 100），然后 n 行：非空姓氏（至多 20 个英文字母，首字母大写，其余小写）和用时 "mm:ss.d"。
所有姓氏互不相同。没有两人同时到达终点，也没有两人用时相同。

## 输出

在到达终点时处于领先的选手人数，然后按字典序每行输出一个他们的姓氏。

## 评测方式

仓库测试精确比较输出记号，记号之间的空白分隔不影响结果。

## 样例

### 样例 1

输入：

```
4
Zulu 10:00.0
Maple 09:20.0
Oak 09:10.0
Ash 08:55.0
```

输出：

```
3
Ash
Maple
Oak
```

## 解法

以十分之一秒为单位。第 i 位选手（从 0 开始）在 300·i 出发，在 300·i 加上用时到达终点。
按到达终点的时刻对选手排序并重放比赛：若某选手的用时好于此前所有已到达者，就上记分牌。把收集到的姓氏排序后输出。`O(n log n)`。

自制样例中，Maple 在5900个十分之一秒到达，Zulu 在6000，Oak 在6100，Ash 在6250。Maple、Oak、Ash依次把最佳比赛用时降低为5600、5500、5350；Zulu未领先。按字母顺序输出Ash、Maple、Oak。

注意事项：

- 到达顺序与出发顺序不同，所以要按到达时刻排序，而不是按用时；
- 记分牌显示的是目前最好的用时，而不是最早到达的人；
- 比较到达时刻时要加上出发偏移：测试 06 中，Late 在 6000 个十分之一秒时到达，Early 在 6601 时到达，因此只有 Late 领先；
- 答案按姓氏排序，而不是按记分牌变化的顺序。

## 优化解法

C++ 直接将姓名和时间字段读入容量为 100 的固定数组。每个姓氏含末尾零字节占 21 字节。排序领先者姓氏的指针节省内存，耗时相同。Java 缓冲读取各行，直接排序实现了比较接口的完赛记录，耗时和内存都减少。

## 各语言说明

设最长姓氏长度为 L，两次排序总时间 O(n log(n+1) · L)，空间 O(nL) 足够。L ≤ 20。最晚完赛时刻不超过 59999 + 300 · 99 个十分之一秒，有符号 32 位整数足够。Go、Python 和 Rust 使用基础算法。

## 解答

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1821_sorting.cpp](1821_sorting.cpp) | G++ 13.2 x64 | sorting | O(n log n) | AC | 0.015 s | 448 KB | 11304255 |
| [1821_sorting.go](1821_sorting.go) | Go 1.14 x64 | sorting | O(n log n) | AC | 0.031 s | 1136 KB | 11290261 |
| [1821_sorting.java](1821_sorting.java) | Java 1.8 | sorting | O(n log n) | AC | 0.156 s | 3936 KB | 11290273 |
| [1821_sorting.py](1821_sorting.py) | Python 3.12 x64 | sorting | O(n log n) | AC | 0.093 s | 460 KB | 11290266 |
| [1821_sorting.rs](1821_sorting.rs) | Rust 1.75 x64 | sorting | O(n log n) | AC | 0.031 s | 228 KB | 11290275 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1821_sorting_optimized.cpp](1821_sorting_optimized.cpp) | G++ 13.2 x64 | sorting | O(n log n) | AC | 0.015 s | 120 KB | 11307289 |
| [1821_sorting_optimized.java](1821_sorting_optimized.java) | Java 1.8 | sorting | O(n log n) | AC | 0.109 s | 664 KB | 11307294 |
