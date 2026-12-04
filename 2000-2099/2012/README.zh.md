# 2012. 在截止时间前完成十二项任务

[Timus 2012](https://acm.timus.ru/problem.aspx?space=1&num=2012) · 难度 17 · math

原题作者 Alexander Ipatov（由 Olga Soboleva 整理），出自 NEERC 2014 东部分区赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

五小时内共有十二项任务。第一小时完成恰好 `f` 项，即使提前做完，也必须等到完整一小时结束才能开始下一项。其余每项恰需 45 分钟，依次进行。判断能否在五小时结束前全部完成。

## 输入

一个整数 `f`，`1 ≤ f ≤ 11`。时间限制 1 秒，内存 64 MB。

## 输出

能按时完成输出大写 `YES`，否则输出 `NO`。唯一答案按标记比较。

## 评测方式

按记号逐个比较输出。

## 样例

```
8
```

```
YES
```

```
6
```

```
NO
```

自编样例使用 f=8 与 f=6。完成八项后剩四项，结束于 60+45+45+45+45=240 分钟，不超过 300；完成六项后剩六项，结束于 330 分钟，答案为 NO。测试独立验证每个合法 f=1..11，恰好各一次。

## 解法

第一个小时占 60 分钟，剩下的 12 − f 道题每道 45 分钟，依次完成。当
60 + 45 · (12 − f) ≤ 300，即 f ≥ 7 时，计划能按时完成。`O(1)`。

注意：即使前 f 道题提前完成，剩下的题也要等整整一个小时过去才开始。

## 优化解法

**Python。** 保留常数时间精确判定 60+(12−F)*45<=300。把 sys.stdin.buffer 中的十进制文本转成一个整数，输出相同 YES/NO，显式刷新 stdout 后调用 os._exit(0)，跳过解释器清理。改变的是输入输出和退出方式，不是数学算法，也不保证可移植的加速。

优化的 C++ 和 Java 解法检查同一个不等式。 C++ 用 `scanf` 读入、用 `puts` 输出，而 不是 `iostream`. Java 从 `System.in` 手工解析这 个数，而不是使用 `Scanner`.

优化的 Rust 解法用一次调用以字节输出答案，而不是使用 `println!`.

## 各语言说明

优化 Go 使用 64 字节 bufio.Reader 与直接十进制字节解析，代替 fmt.Fscan。

数学计算及数值状态为 O(1)。 对 I 个输入字节，解析仍需 O(I)；Python 读取整个字节串，Rust 读取整个 String，空白填充可使文本存储达到 O(I)。 C++／Java／Go 的格式化或字节读取器处理同一个有界十进制 f。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [2012_math.cpp](2012_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 380 KB | 11292500 |
| [2012_math.go](2012_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.015 s | 1080 KB | 11292501 |
| [2012_math.java](2012_math.java) | Java 1.8 | math | O(1) | AC | 0.125 s | 1532 KB | 11303528 |
| [2012_math.py](2012_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.078 s | 348 KB | 11292502 |
| [2012_math.rs](2012_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.046 s | 236 KB | 11292505 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [2012_math_optimized.cpp](2012_math_optimized.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 104 KB | 11334952 |
| [2012_math_optimized.java](2012_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.078 s | 432 KB | 11303529 |
| [2012_math_optimized.rs](2012_math_optimized.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 220 KB | 11303792 |
| [2012_math_optimized.go](2012_math_optimized.go) | Go 1.14 x64 | math | O(1) | AC | 0.015 s | 892 KB | 11333014 |
| [2012_math_optimized.py](2012_math_optimized.py) | Python 3.12 x64 | math | O(1) | AC | 0.062 s | 584 KB | 11333472 |
