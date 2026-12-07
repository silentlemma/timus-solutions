# 2068. 拆分次数的奇偶性

[Timus 2068](https://acm.timus.ru/problem.aspx?space=1&num=2068) · 难度 108 · games

原题作者 Alexey Danilyuk，出自 2015 年乌拉尔地区程序设计团体赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

有 n 堆坚果，每堆的个数都是奇数。两人轮流操作；一次操作把某一堆分成三个非空的堆，且每堆的个数仍为奇数。无法操作的人输。Daenerys 先手，Stannis 后手。求双方都采取最优策略时的胜者。时间限制 1 秒，内存限制 64 MB。

## 输入

奇数 n（1 ≤ n ≤ 777），然后是 n 个奇数堆大小，范围 1 到 54321。

## 输出

若 Daenerys 获胜输出 `Daenerys`，否则输出 `Stannis`。

## 评测方式

仓库测试比较完整输出文本，仅忽略末尾空白。应保留有意义的空格、换行、大小写及标点。

## 样例

### 样例 1

输入：

```
1
7
```

输出：

```
Daenerys
```

### 样例 2

输入：

```
3
3 5 7
```

输出：

```
Stannis
```

### 样例 3

输入：

```
5
11 17 5 21 9
```

输出：

```
Daenerys
```

## 解法

这里策略无关紧要。一次操作把一堆换成三堆，所以堆数恰好增加 2，而坚果总数不变。游戏恰好在每堆只剩一个坚果时结束：3 个及以上（奇数个）坚果的堆总能分成 1 + 1 + (a − 2)。此时堆数等于坚果数，因此总操作次数恒为 (S − n) / 2，即各堆 (aᵢ − 1) / 2 之和。

Daenerys 走奇数步。自编三个例子分别有3、6、29步，答案依次 Daenerys、Stannis、Daenerys。第三组贡献5+8+2+10+4=29，时间 O(n)。

## 优化解法

Java 优化版. 保留 ((堆−1)/2) 奇偶 XOR。直接用已有标准输入，无额外字节数组；固定胜者字节经 System.out.write 后 flush。免 String 编码，仅普通标准流，无 FileDescriptor 访问。O(N) 时间、常数额外空间。

输入存储应与一位游戏状态分开计算。基础 C++、Go、Java 使用固定大小缓冲区；基础 Python 保留全部输入词元，基础 Rust 保留输入 String，均为 O(I)，I 为输入字节数。优化 Python 将至多 B=65536 字节的块拆分并保留块内词元及未完成词元，解析空间 O(B+T)，T 为最长词元。题目输入较小，一块可能装下全部输入；该优化并不避免生成词元。

优化 Python 保留步数不变量：每堆贡献 (a−1)//2，其奇偶 XOR 决定胜者。65536 字节读取器把当前块拆成字节词元，并跨块携带未完成的末尾词元。本题小输入可能全部装入一块；它避免保留全部已解析堆整数。堆大小有界时算术 O(n) 时间，游戏状态一位，解析空间 O(B+T)，B 为块大小，T 为最长词元。os._exit(0) 前刷新 stdout；跳过解释器清理不改变不变量及算术渐近，资源效果取决于完整实现和运行时。保留易读版。

## 各语言说明

2026-11-18 比较为无 ID／日期截断的历史记录。当前收录及标记遵循统一[评级规则](../../RATING_CRITERIA.md)：所有语言所需指标均前十或前15%。低于1024 KB 仅查时间，否则查两项。精确编译器对手1–10个时，用 min(3,count) 参考替代名次，允许15%，时间至少容许一个显示刻度；上限取较大而非相加。外部提交低于0.015秒先排除，再计数／选择编译器和比较内存；仅我方时间按0.015秒下限比较。优先当前编译器，无对手时明确记录同语言历史回退。不再要求其他语言第一，也不按30%改善收录。

早先的 PyPy 比较：Python 优化版：在该可比样本中，时间名次 33/50，内存名次 1/50。

## 解答

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2068_games.cpp](2068_games.cpp) | G++ 13.2 x64 | games | O(n) | AC | 0.015 s | 124 KB | 11294416 |
| [2068_games.go](2068_games.go) | Go 1.14 x64 | games | O(n) | AC | 0.031 s | 1108 KB | 11294420 |
| [2068_games.java](2068_games.java) | Java 1.8 | games | O(n) | AC | 0.109 s | 480 KB | 11304044 |
| [2068_games.py](2068_games.py) | Python 3.12 x64 | games | O(n) | AC | 0.093 s | 388 KB | 11304045 |
| [2068_games.rs](2068_games.rs) | Rust 1.75 x64 | games | O(n) | AC | 0.015 s | 256 KB | 11304046 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2068_games_optimized.py](2068_games_optimized.py) | Python 3.12 x64 | games | O(N) | AC | 0.078 s | 756 KB | 11338274 |
| [2068_games_optimized.java](2068_games_optimized.java) | Java 1.8 | games | O(N) time; O(1) space | AC | 0.093 s | 320 KB | 11338273 |
