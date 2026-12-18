# 1885. 爬升速度超过阈值的时长

[Timus 1885](https://acm.timus.ru/problem.aspx?space=1&num=1885) · 难度 186 · math

原题作者 Denis Dublennykh，出自 NEERC 2011 东部分区赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

飞机从高度零出发，须在 t 秒内到达 h 米。竖直速度可在每秒 0 至 v 米之间瞬间变化。达到 h 后保持平飞。求爬升速度严格大于每秒 x 米的总时长的上下界。速度恰为 x 时不计入。限制为 1 秒和 64 MB。

## 输入

一行四个整数 h,t,v,x：5000≤h≤12000，50≤t≤1200，1≤x<v≤100，h≤t·v。高度单位米，时间秒，垂直速度米/秒。

## 输出

按顺序输出最短时间和时间上界，单位为秒。若 h ≤ tx，第二个值是不可达到的上确界。每个值的绝对或相对误差不得超过 10⁻⁶。

## 评测方式

本地检查要求按顺序输出两个有限数。对每个期望值 y，绝对误差上限为 10⁻⁶ · max(1, abs(y))。测试覆盖 h = tv、h = tx 以及比 tx 多或少一米的情况。

## 样例

### 样例 1

输入：

```
7500 300 60 15
```

输出：

```
66.666667 300.000000
```

## 解法

令 B 为速度严格超过 x 的总时长，Z 为这期间的高度。其余时间每秒最多升 x 米，故 h≤v·B+x·(t−B)，B≥max(0,h−t·x)/(v−x)。若 h≤t·x，以 h/t≤x 爬升使最小值为零；否则 B 秒用 v、其余 t−B 用 x 可达下界。允许瞬时变速保证此安排合法。

上界 B≤t，且 B>0 时 x·B<h，因为快速度严格大于 x。输出上端点 min(t,h/x)。若 h/t>x，全 t 秒以 h/t 爬升可达 t。若 h≤t·x，则只是上确界：以 x+ε≤v 爬升 h/(x+ε) 秒后平飞，ε→0+ 时逼近 h/x（含 h/x=t 的相等情况）但不达到。严格阈值不改变要求输出的数值端点。

自拟例 h−t·x=3000、v−x=45，最小200/3秒，样例舍入为66.666667。h/t=25 大于15、小于60，所以最大300可达到；恰为15不计堵耳。

## 优化解法

Java 使用固定字节缓冲区和长除法。保留十二位小数时，截断误差小于 10⁻¹²，代价是手动解析和输出十进制数。Rust 仍用浮点除法并输出六位小数，但通过 C 入口调用 scanf 和 printf。这些 unsafe 调用要求参数类型匹配且指针有效。两者的实测内存都比基础版低。Java 用时也更短，Rust 用时相同。

## 各语言说明

计算只需常数时间。读入 I 字节需要 O(I) 时间。基础版的空间上界为 O(I)，固定缓冲区版本为 O(1)。在给定数值范围内，基础版的浮点除法和六位小数输出满足精度要求。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1885_math.cpp](1885_math.cpp) | G++ 13.2 x64 | math | O(I) including input; O(I) space | AC | 0.015 s | 136 KB | 11341576 |
| [1885_math.go](1885_math.go) | Go 1.14 x64 | math | O(I) including input; O(I) space | AC | 0.031 s | 1080 KB | 11341573 |
| [1885_math.java](1885_math.java) | Java 1.8 | math | O(I) including input; O(I) space | AC | 0.109 s | 1792 KB | 11341571 |
| [1885_math.py](1885_math.py) | Python 3.12 x64 | math | O(I) including input; O(I) space | AC | 0.062 s | 340 KB | 11341572 |
| [1885_math.rs](1885_math.rs) | Rust 1.75 x64 | math | O(I) including input; O(I) space | AC | 0.046 s | 252 KB | 11341579 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1885_math_optimized.java](1885_math_optimized.java) | Java 1.8 | math | O(I) including input; O(1) space | AC | 0.093 s | 356 KB | 11341591 |
| [1885_math_optimized.rs](1885_math_optimized.rs) | Rust 1.75 x64 | math | O(I) including input; O(1) space | AC | 0.046 s | 104 KB | 11325115 |
