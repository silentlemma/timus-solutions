# 1639. 掰巧克力的奇偶性

[Timus 1639](https://acm.timus.ru/problem.aspx?space=1&num=1639) · 难度 32 · games

原题作者 Alexander Pronchenkov（由 Ivan Burmistrov 准备），出自 2008 年 10 月的乌拉尔国立大学中学生竞赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

两人轮流切分m×n的单位格矩形。每步选择当前一个矩形块，沿贯穿它的格线分成两块。不能跳过；所有块均为1×1时，无合法动作的一方输。确定选先手还是后手能保证获胜。

时间限制：1秒。内存限制：64MB。

## 输入

一行给出两个整数 m 和 n（1 ≤ m, n ≤ 50）。

## 输出

先走必胜时输出 `[:=[first]`，否则输出 `[second]=:]`。

## 检查

仓库使用`judging: tokens`：要求恰好一个相应的`[:=[first]`或`[second]=:]`词元。忽略首尾空白；大小写、括号和标点均重要，额外/缺失词元及不同拼写失败。不接受策略或其他见证。

## 样例

### 样例 1

输入：

```
3 6
```

输出：

```
[:=[first]
```

### 样例 2

输入：

```
5 7
```

输出：

```
[second]=:]
```

## 解法

每一步都把一块变成两块，也就是块数恰好加一。游戏从一块开始、以 m · n 块结束，所以无论双方怎么走，
总是恰好 m · n − 1 步。当且仅当 m · n − 1 为奇数，即 m · n 为偶数时，先手走最后一步并获胜。`O(1)`。

易错点：

- 策略毫无影响，所以没有什么需要搜索的；
- 1 × 1 的巧克力一步也走不了，先手立即输掉（测试 03）。

## 优化解法

Java用`System.in.read`手工读取两个数，替代Scanner，检查m·n是否为偶数。

Python 读取字节记号，直接检查 m*n 的奇偶性。

两版均保留。

Go优化版以ioutil.ReadAll读取整个输入，用索引扫描十进制字节，调用os.Stdout.WriteString输出所选固定答案。 没有复用输出缓冲，也没有十进制输出转换。

Rust优化版使用固定4096字节原生输入缓冲，循环写出固定答案以处理部分写入。 平台专用原生调用的安全/错误检查保持不变。

## 语言说明

游戏不变量给出O(1)有界算术和状态；m·n≤2500甚至可用16位无符号数。 读取I字节需O(I)。 教学C++/Go/Java流式读取并保留固定数值状态；教学Python保留一行、Rust保留完整String，优化Python/Go整体读取，均占O(I)空间。 原生Rust改用固定输入缓冲和答案字节。

应用统一时间下限后的表内成对比较：Java: 记录时间和内存均更低; Python: 比较时间相同且记录内存更低; Go: 比较时间相同且记录内存更低; Rust: 记录时间和内存均更低。这些观察支持保留的角色；专用解析与输出增加实现细节，单次运行不能证明可重复的因果加速。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1639_games.cpp](1639_games.cpp) | G++ 13.2 x64 | games | O(1) | AC | 0.015 s | 120 KB | 11288461 |
| [1639_games.go](1639_games.go) | Go 1.14 x64 | games | O(1) | AC | 0.031 s | 1132 KB | 11288462 |
| [1639_games.java](1639_games.java) | Java 1.8 | games | O(1) | AC | 0.125 s | 1608 KB | 11288464 |
| [1639_games.py](1639_games.py) | Python 3.12 x64 | games | O(1) | AC | 0.078 s | 412 KB | 11288463 |
| [1639_games.rs](1639_games.rs) | Rust 1.75 x64 | games | O(1) | AC | 0.046 s | 236 KB | 11303478 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1639_games_optimized.java](1639_games_optimized.java) | Java 1.8 | games | O(1) | AC | 0.109 s | 372 KB | 11303628 |
| [1639_games_optimized.py](1639_games_optimized.py) | Python 3.12 x64 | games | O(1) | AC | 0.078 s | 404 KB | 11301875 |
| [1639_games_optimized.go](1639_games_optimized.go) | Go 1.14 x64 | games | O(1) | AC | 0.031 s | 908 KB | 11328578 |
| [1639_parsing_implementation_optimized.rs](1639_parsing_implementation_optimized.rs) | Rust 1.75 x64 | parsing, implementation | O(1) | AC | 0.031 s | 48 KB | 11330235 |
