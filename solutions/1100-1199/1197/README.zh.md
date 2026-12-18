# 1197. 一个孤立的马能攻击多少格

[Timus 1197](https://acm.timus.ru/problem.aspx?space=1&num=1197) · 难度 28 · implementation

原题为民间流传的题目，出自 2002 年 3 月 2 日第五届中学生团体程序设计锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

棋盘上只有一个马。对给出的 `N ≤ 64` 个格子中的每一个，求马在那里能攻击到棋盘
上的多少个格子。

时间限制：1 秒。内存限制：64 MB。

## 输入

首行为 N，1 ≤ N ≤ 64。接下来 N 行各给一个棋格：小写列字母 a–h 后接行数字 1–8。

## 输出

对每个格子，在单独一行输出被攻击的格子数。

## 评测方式

仓库测试精确比较答案词元，忽略空格与换行。题目仍要求每个查询结果单独一行；词元检查器本身不强制该排版。

## 样例

### 样例 1

输入：

```
4
b1
c2
h8
e5
```

输出：

```
3
6
2
8
```

## 解法

马有八种可能的跳法：朝一个方向走两格，再横向走一格。把八种都试一遍，统计落在
棋盘内的个数。`O(N)`。

注意事项：

- 在边上或角上只有一部分跳法留在棋盘内，所以每一跳的两个坐标都要检查；
- 字母是列、数字是行，不过棋盘是对称的，弄反了也不影响答案。

答案已在全部 64 个格子上与另一份独立解答比对。

## 优化解法

**Java。** Java 仍计数八种马步，但分解独立的坐标轴选择。 oneX/twoX 分别为横向一格、两格的合法方向数，oneY/twoY 同理。 答案为 `oneX * twoY + twoX * oneY`，两类步形不重叠。 这样去掉步形循环与二维数组，不使用棋盘答案表。 256 字节缓冲区直接读取坐标；答案均为一位数字，含换行的输出数组恰为 2*N 字节。 时间 O(N)，答案存储 O(N)，其余状态固定。 保留易读的枚举教学版。

优化的 C++ 解法用 `getchar` 代替 `iostream` 读入，并且不用表来数跳法。 一次跳跃把一个坐标移动 1，另一个移动 2，方向各自任选，两个坐标的选择互相独立； 所以答案是 `ways(x, 1) · ways(y, 2) + ways(x, 2) · ways(y, 1)`，其中 `ways(p, s)` 表示 `p - s` 和 `p + s` 中有几个仍在棋盘上。

## 各语言说明

基础解法枚举八种马步。Go 优化版把坐标读入两字节数组，以字节缓冲输出计数。

易读基础实现已为 Python 提供满足标准且源代码已验证的语言族覆盖，因此这些语言族不需要额外快速文件。表格保留每个剩余实现自己的Accepted及成对测量。

应用统一的 0.015 秒下限后，表中基础 Go 和优化 Go 的比较时间相同。优化提交记录的内存更低，因此可以保留其优化角色；低于计时刻度的显示时间本身不能证明加速。

应用统一时间下限后的表内成对比较：C++: 比较时间相同且记录内存更低; Java: 记录时间和内存均更低。这些观察支持保留的角色；专用解析与输出增加实现细节，单次运行不能证明可重复的因果加速。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1197_implementation.cpp](1197_implementation.cpp) | G++ 13.2 x64 | implementation | O(N) | AC | 0.001 s | 396 KB | 11283494 |
| [1197_implementation.go](1197_implementation.go) | Go 1.14 x64 | implementation | O(N) | AC | 0.015 s | 1072 KB | 11283496 |
| [1197_implementation.java](1197_implementation.java) | Java 1.8 | implementation | O(N) | AC | 0.093 s | 1576 KB | 11283500 |
| [1197_implementation.py](1197_implementation.py) | Python 3.12 x64 | implementation | O(N) | AC | 0.046 s | 328 KB | 11283499 |
| [1197_implementation.rs](1197_implementation.rs) | Rust 1.75 x64 | implementation | O(N) | AC | 0.015 s | 216 KB | 11283504 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1197_implementation_optimized.cpp](1197_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(N) | AC | 0.001 s | 84 KB | 11303578 |
| [1197_implementation_optimized.java](1197_implementation_optimized.java) | Java 1.8 | implementation | O(N) time; O(N) answer space | AC | 0.078 s | 192 KB | 11327340 |
| [1197_implementation_optimized.go](1197_implementation_optimized.go) | Go 1.14 x64 | implementation | O(N) | AC | 0.001 s | 908 KB | 11301829 |
