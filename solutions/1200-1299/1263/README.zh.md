# 1263. 各候选人的得票比例

[Timus 1263](https://acm.timus.ru/problem.aspx?space=1&num=1263) · 难度 42 · implementation

原题作者 Den Raskovalov，出自 2003 年 10 月 11 日斯维尔德洛夫斯克州中学生公开团体程序设计竞赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

有 N 名候选人（1 ≤ N ≤ 10 000）和 M 名选民（1 ≤ M ≤ 10 000）；每名选民投给一名候选人。
对每名候选人，输出其得票占比的百分数，保留小数点后两位并带 `%` 号。

时间限制：1 秒。内存限制：64 MB。

## 输入

第一行是 N 和 M。接下来 M 行每行包含一个 1 到 N 之间的候选人编号。

## 输出

按候选人编号输出恰好N行：第i行对应候选人i（i=1..N），100·votes[i]/M，格式化为两位小数后紧跟`%`。零票也输出`0.00%`。每项独立舍入，打印总和不必恰好100%。

## 检查

`tests/tests.json` 使用 `exact`：读取实际与期望输出时先将 CRLF 和 CR 统一为 LF，再去掉每个完整文本末尾的空白，最后逐字符比较其余内容。内部换行、候选人顺序、两位小数、`%`均有意义，无数值容差。程序把100·count/M的精确binary 64值按半到偶舍入到两位，含已列半值测试。

测试 `binary64_above_half` 令 4000 票中的一票投给第一位候选人。精确比例是 0.025%，但 binary64 的值略高于中点，参考程序输出 0.03%。格式化的是存储的浮点值，并非直接对精确有理数应用中点取偶规则。

## 样例

### 样例 1

输入：

```
4 7
1
3
3
4
3
1
3
```

输出：

```
28.57%
0.00%
57.14%
14.29%
```

## 解法

统计每名候选人的票数，输出保留两位小数的 100 · 票数 / M。`O(N + M)`。

注意事项：

- 没有得票的候选人也要输出一行 `0.00%`（测试 03）；
- 占比可能恰好落在最后一位的一半上，例如 1/32 = 3.125%（测试 04、05）。这些解答像 C 的
  `printf` 一样把这种情况舍入到偶数：3.12%；
- N=10000时用缓冲输出。基础C++用stdio、Go缓冲writer，Java/Python/Rust构造输出；快速Python/Rust流式缓冲，不要求保存全部输出串。

I输入字节、L输出字符、D候选人的不同票数。基础C++/Go计数N+1及有界缓冲B：O(N+B)。Java计数/StringBuilder O(N+L+B)；Python全输入分词/计数/拼接输出O(I+M+N+L)；Rust输入/计数/输出String O(I+N+L)。快速Python计数、D缓存格式行及当前输入行J字节：O(N+D+J+B)，不保留全输入/输出。快速Rust N+1个u 16、有界locked stdin和1024输出缓冲，O(N+B)。快速C++无论N均固定W=10000全数组：10001个u 16、10001×9格式字节、10001长度，另两16384字节缓冲，O(W+B)。静态初始化另O(W)，表格O(N+M)概括计数输出。每候选人行长有界，L=O(N)；读入另消费字节线性时间。

## 优化解法

优化 Python 通过生成器逐行读取选票，而不是一次性拆分全部输入；每种不同票数只格式化一次百分比，相同票数共用已格式化的行。各行通过带缓冲的 `sys.stdout.write` 分别输出，不先拼成完整输出字符串。

C++ 版本使用各 16 KB 的输入、输出缓冲和定长 16 位计票数组。每种不同票数仅用 `snprintf` 格式化一次，保留原有浮点舍入方式。本版本比此前优化版提交使用更多内存；当前精确测量保留在解法表中。

优化 Rust 从加锁标准输入的字节中手工解析数字，不把完整输入存成字符串，用 16 位计数器计票，并通过 1 KB 缓冲写入器输出。

## 各语言说明

- C++、Go、Python 和 Rust 直接格式化 double；四者都对 double 的精确值按“半数取偶”舍入。
- Java 的 `String.format` 是“半数进位”，所以 Java 对同一个 double 取 `BigDecimal`，并用
  `HALF_EVEN` 舍入。

应用统一时间下限后的当前成对比较：C++: 记录时间和内存均更低; Python: 比较时间相同且记录内存更低; Rust: 比较时间相同且记录内存更低。这些是整个进程的测量，与上述渐近空间界不同，不能证明因果关系或普遍可重复的加速。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1263_implementation.cpp](1263_implementation.cpp) | G++ 13.2 x64 | implementation | O(N + M) | AC | 0.031 s | 252 KB | 11284152 |
| [1263_implementation.go](1263_implementation.go) | Go 1.14 x64 | implementation | O(N + M) | AC | 0.031 s | 1456 KB | 11284153 |
| [1263_implementation.java](1263_implementation.java) | Java 1.8 | implementation | O(N + M) | AC | 0.156 s | 5696 KB | 11284158 |
| [1263_implementation.py](1263_implementation.py) | Python 3.12 x64 | implementation | O(N + M) | AC | 0.078 s | 1948 KB | 11284154 |
| [1263_implementation.rs](1263_implementation.rs) | Rust 1.75 x64 | implementation | O(N + M) | AC | 0.015 s | 468 KB | 11284161 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1263_implementation_optimized.cpp](1263_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(N + M) | AC | 0.015 s | 160 KB | 11326634 |
| [1263_implementation_optimized.py](1263_implementation_optimized.py) | Python 3.12 x64 | implementation | O(N + M) | AC | 0.078 s | 856 KB | 11303586 |
| [1263_implementation_optimized.rs](1263_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(N + M) | AC | 0.015 s | 252 KB | 11303731 |
