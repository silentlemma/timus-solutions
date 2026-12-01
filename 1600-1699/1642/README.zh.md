# 1642. 一维迷宫

[Timus 1642](https://acm.timus.ru/problem.aspx?space=1&num=1642) · 难度 96 · implementation

原题作者 Daniil Ayzenshteyn，出自 2008 年 10 月的乌拉尔国立大学中学生竞赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

一个人站在直线上的 0 点，线上有障碍物，出口在 x。此人朝选定的方向走，一到出口就离开，遇到障碍物
就掉头。对两种初始方向——向前（坐标增大）和向后——分别求离开前走过的距离，或指出出口无法到达。

时间限制：1秒。内存限制：64MB。

## 输入

首行整数n、x，0≤n≤100。第二行含n个互异整数障碍坐标。出口与各障碍坐标均为非零整数，绝对值不超过1000，障碍不等于x。保证任意初始方向最终都会遇到出口或障碍。

## 输出

两个距离，先给向前的，或者输出 `Impossible`。

## 评测方式

仓库测试精确比较输出记号，记号之间的空白分隔不影响结果。

## 样例

### 样例 1

输入：

```
3 4
-6 -2 7
```

输出：

```
4 8
```

### 样例 2

输入：

```
4 5
-8 9 2 -3
```

输出：

```
Impossible
```

## 解法

只有最近的障碍物有用：left 为小于 0 的最大者（若无则为 −∞），right 为大于 0 的最小者（若无则为 +∞）。
当且仅当 left < x < right 时出口可达，否则输出 `Impossible`。此时两个方向上的路线要么直达，
要么绕一次：

- x > 0：向前为 x；向后走到 left 再回来，为 2 · |left| + x；
- x < 0：向前走到 right 再回来，为 2 · right + |x|；向后为 |x|。

绕路所需的障碍物由题目保证存在。`O(n)`。

易错点：

- 起点与出口之间的障碍物会挡住两个方向，所以一个答案管两个方向（第二个样例、测试 06）；
- 出口那一侧可能完全没有障碍物。

在 300 条随机直线上，答案与一个独立的已通过实现一致。

## 优化解法

`1642_implementation_optimized.py`. 保留最近障碍与原距离公式。零与出口之间有墙即永不可达，可立即结束。否则一次折返仅需最近反向墙，题目保证存在。一次读取并 split 有界输入，os.write 后 os._exit(0)。O(N) 时间、O(I) token 空间及常数几何状态；与旧版不同，不是有界缓冲流式解析。

Python3.12 x64 Accepted #11327790为0.078秒/744KB，满足当前统一规则，表中无星号。2026年11月20日保存样本的历史名次为时间20/243、内存225/243，低于1024KB只比较时间。更早#11325697为前一源码快照的0.156秒/252KB，属于另一指标对。教学文件保留自身测量。

- `1642_implementation_optimized.py`: 0.078 s / 744 KB; 保留教学基础版 `1642_implementation.py`: 0.093 s / 504 KB.

`1642_implementation_optimized.java`. Java 保留零点两侧最近的障碍和相同的两种路程公式。零点与出口之间的任意障碍都会永久阻断出口，因此立即输出 Impossible 并返回。否则 x>0 时路程为 x 和 x-2*left；x<0 时为 2*right-x 和 -x。题目保证反方向有障碍，从而绕行距离有限。带符号字节解析和直接数字、文本输出替代 Scanner 与拼接。最坏时间 O(N)，辅助空间 O(1)，不保存障碍数组。

Java1.8 Accepted #11327458为0.093秒/416KB，满足当前统一规则，表中无星号。2026年11月20日保存样本为时间4/83、内存6/83。更早#11303629为0.125秒/436KB，是独立历史指标对。源码及教学测量不变。

- `1642_implementation_optimized.java`: 0.093 s / 416 KB; 保留教学基础版 `1642_implementation.java`: 0.14 s / 1688 KB.

`1642_implementation_optimized.cpp`. 一遍输入保留左右最近障碍，再应用相同的可达性及两种路程公式。手动 C 字节解析和打印替代整数格式化转换，中间值为有符号 64 位。不保存障碍列表：时间 O(n)，显式工作状态 O(1)。

与 `1642_implementation.cpp` 相比：时间 0.031 s → 0.015 s；内存 124 KB → 72 KB。

`1642_implementation_optimized.rs`. 每读入一个障碍就更新两侧最近边界，无需收集输入并两次扫描向量。距离公式不变。C 运行库数值输入输出与两个边界变量给出 O(n) 时间、O(1) 额外空间。

与 `1642_implementation.rs` 相比：时间 0.031 s → 0.015 s；内存 228 KB → 48 KB。

## 语言说明

各版使用同一最近墙论证。教学C++/Go/Java流式读取，数值状态有界；教学Python保存整体输入、整数列表和墙切片副本，Rust保留String与Vec<i32>，空间O(I+n)。优化Python仍在提前决定前读取并split全部I字节；惰性map不是流式解析。它先os.write后os._exit，无需刷新Python的缓冲print。优化Java有固定1024字节输入/输出及十字节数字数组，证明不可能后可不读剩余墙。C++/Rust替代版用C字节输入输出和20字节数字数组；库缓冲仍在。最坏数值工作O(n)，原始解析O(I)，流式显式状态O(1)。

保证条件提供可达折返所需的反向墙，路程最多3000，哨兵2000不作为实际转折点。虽然数值范围允许n=0，但非零x时它不满足双向均遇出口/障碍的另一个保证；算法依赖该保证。

当前缓存确认Go、教学Rust及四优化文件达标；C++/Java/Python由优化版覆盖，简单版为清晰性保留。统一[排名规则](../../RATING_CRITERIA.md)含严格低于1024KB只比时间及小样本/刻度规则，无独立第一名要求。九份源码、实质注释及表内成对测量不变。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1642_implementation.cpp](1642_implementation.cpp) | G++ 13.2 x64 | implementation | O(n) | AC | 0.031 s | 124 KB | 11303497 |
| [1642_implementation.go](1642_implementation.go) | Go 1.14 x64 | implementation | O(n) | AC | 0.031 s | 1076 KB | 11288477 |
| [1642_implementation.java](1642_implementation.java) | Java 1.8 | implementation | O(n) | AC | 0.140 s | 1688 KB | 11288479 |
| [1642_implementation.py](1642_implementation.py) | Python 3.12 x64 | implementation | O(n) | AC | 0.093 s | 504 KB | 11288478 |
| [1642_implementation.rs](1642_implementation.rs) | Rust 1.75 x64 | implementation | O(n) | AC | 0.031 s | 228 KB | 11303498 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1642_implementation_optimized.java](1642_implementation_optimized.java) | Java 1.8 | implementation | O(N) time; O(1) auxiliary space | AC | 0.093 s | 416 KB | 11327458 |
| [1642_implementation_optimized.cpp](1642_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(n) | AC | 0.015 s | 72 KB | 11325060 |
| [1642_implementation_optimized.rs](1642_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(n) | AC | 0.015 s | 48 KB | 11324980 |
| [1642_implementation_optimized.py](1642_implementation_optimized.py) | Python 3.12 x64 | implementation | O(N) time; O(I) token storage | AC | 0.078 s | 744 KB | 11327790 |
