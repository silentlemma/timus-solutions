# 1139. 沿对角线飞越街道网格时经过的街区数

[Timus 1139](https://acm.timus.ru/problem.aspx?space=1&num=1139) · 难度 78 · number_theory

原题出自 2001 年 10 月 17–18 日在雷宾斯克举行的俄罗斯中部赛区四分之一决赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

**当前注释修订的 Accepted。** `1139_number_theory_optimized.java` — #11335810, 0.093 s / 336 KB. 可执行算法未改变。每组时间与内存来自对应精确源码的同一次提交；下方此前的比较仅作历史记录。

## 任务

`N` 条大道和 `M` 条街道（`1 < N, M < 32000`）把城市分成正方形街区。直升机
从西南角沿直线飞到东北角。求它飞越的街区数；街区是其正方形的开内部，
所以只碰到角不算。

时间限制：1 秒。内存限制：64 MB。

## 输入

`N` 和 `M`。

## 输出

街区数。

## 评测方式

仓库测试精确比较输出记号，记号之间的空白分隔不影响结果。

## 样例

### 样例 1

输入：

```
5 7
```

输出：

```
8
```

### 样例 2

输入：

```
4 4
```

输出：

```
3
```

## 解法

街区构成 `a × b` 的网格，`a = N − 1`，`b = M − 1`，飞行路线是它的对角线。
它先进入第一个街区，每穿过一条网格线就进入一个新街区。它穿过 `a − 1`
条内部竖线和 `b − 1` 条内部横线，但在网格的内部角点处会同时穿过各一条，
只进入一个新街区。对角线经过点 `(k·a/g, k·b/g)`，所以恰好遇到 `g − 1` 个
内部角点，其中 `g = gcd(a, b)`。总数为
`1 + (a − 1) + (b − 1) − (g − 1) = a + b − gcd(a, b)`。

按余数计算的欧几里得算法需要 O(1+log min(a,b)) 次有界机器字操作。C++ 表项使用 G++ 13.2 libstdc++ 的 `std::gcd`：其二进制 GCD 对奇数操作数做减法，再移除二的幂，机器字操作界为 O(1+log max(a,b))。例如 a=1、b=2^k-1 时，即使 a 始终为一，也需要 k 轮减法。在题目限制下，操作数位宽有界。

公式保存固定个有界整数字。C++/Go/Python 的 gcd 数值工作状态
为常数；简单 Java/Rust 递归调用 gcd，占 O(log min(a,b)) 帧，
不假定编译器消除尾递归。迭代优化版去掉该调用栈。另外简单
Rust 保留 I 字节输入，Python 保留输入行，优化 Python 读全部
原始输入；读取/split 峰值为 O(I)。读 I 字节另加 O(I) 时间。
优化原生直接输入输出状态有界；答案是一个有界整数。

注意事项：

- 输入给的是线的条数而不是街区数，各减一；
- 在正方形网格中，对角线经过沿途所有角点，只穿过 `a` 个街区；
- 只有一行或一列时，飞行会经过其中每个街区。

答案已对所有 `N, M ≤ 40` 以及所有测试，与按列精确取整统计对角线下街区数的
结果比对。

## 优化解法

`1139_number_theory_optimized.py`. 保留网格穿越公式 a+b-gcd(a,b)，a=N-1、b=M-1。用迭代欧几里得余数循环求 gcd，保留角点修正。O(log min(N,M)) 次有界整数步骤，额外状态 O(1)，不是新的几何算法。 内联 gcd 循环而不导入 math.gcd，直接解析两个字节记号。实测收益为评测内存更低，并不声称 Python 循环快于原生库。 独立评测程序在 os._exit(0) 前显式刷新 stdout，跳过常规解释器清理。其自身 Accepted 记录证明内存收益。单独改变退出方式不改进渐近复杂度，运行环境收益也不保证跨平台成立。简单版本保持不变。

与 `1139_number_theory.py` 相比：时间 0.078 s → 0.125 s；内存 400 KB → 220 KB。

`1139_number_theory_optimized.rs`. 保留网格穿越公式 a+b-gcd(a,b)，a=N-1、b=M-1。用迭代欧几里得余数循环求 gcd，保留角点修正。O(log min(N,M)) 次有界整数步骤，额外状态 O(1)，不是新的几何算法。 迭代循环替代递归 gcd，直接数字输入输出去掉保留的输入 String。 Rust 版本通过 C 运行库读写，不保留解码后的输入 String，也不构造格式化的输出 String。保留简单版本及其 Accepted。

与 `1139_number_theory.rs` 相比：时间 0.015 s → 0.031 s；内存 248 KB → 56 KB。

**仅修改注释并重新提交之前的历史测量。** 优化 Java 保留公式，以逐字节 System.in.read 替换 Scanner，
以循环替换递归 gcd。精确配对 Accepted：基础版
0.109 s / 1592 KB，优化版 0.093 s / 360 KB。记录时间减少一个
刻度，并非记录时间相同，也不保证可靠加速。

## 各语言说明

2026 年 11 月 18 日记录描述历史快照。当前比较在选组前排除低于
0.015 s 的对手，而本方更低时间只在比较时抬到下限。Accepted
配对测量仍为原始数据，采用当前统一规则。

`1139_number_theory_optimized.py`：在该可比样本中，时间名次 47/57，内存名次 1/57。 这是 2026 年 11 月 18 日历史快照。

`1139_number_theory_optimized.rs` 的当前精确源码缓存有合格
对手，确认 56 KB 时通过普通时间名次。内存减少是配对测量，
不是准入豁免。简单 Rust/C++/Python 低于 1 MiB 仅按时间合格，
简单 Go 通过小样本两项。简单 Java 未过目标，由优化版按时间
覆盖。PyPy 备选仍未过时间，保留星号；CPython 基础版覆盖 Python。

当前准入使用统一[排名标准](../../RATING_CRITERIA.md)：普通前十/前
15%，或适用时精确编译器小样本参考；低于 1 MiB 只比时间。改善
30% 或单独语言第一名不构成准入条件。保留有意义的教学版本，
不添加优化目标星号。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1139_number_theory.cpp](1139_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(1 + log max(N, M)) | AC | 0.015 s | 128 KB | 11279432 |
| [1139_number_theory.go](1139_number_theory.go) | Go 1.14 x64 | number_theory | O(log min(N, M)) | AC | 0.015 s | 1060 KB | 11279433 |
| [1139_number_theory.java](1139_number_theory.java) | Java 1.8 | number_theory | O(log min(N, M)) | AC | 0.109 s | 1592 KB | 11279436 |
| [1139_number_theory.py](1139_number_theory.py) | Python 3.12 x64 | number_theory | O(log min(N, M)) | AC | 0.078 s | 400 KB | 11279435 |
| [1139_number_theory.rs](1139_number_theory.rs) | Rust 1.75 x64 | number_theory | O(log min(N, M)) | AC | 0.015 s | 248 KB | 11279438 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1139_number_theory_optimized.java](1139_number_theory_optimized.java) | Java 1.8 | number_theory | O(log min(N, M)) | AC | 0.093 s | 336 KB | 11335810 |
| [1139_number_theory_optimized.py](1139_number_theory_optimized.py) \* | PyPy 3.10 x64 | number_theory | O(log min(N,M)) | AC | 0.125 s | 220 KB | 11324847 |
| [1139_number_theory_optimized.rs](1139_number_theory_optimized.rs) | Rust 1.75 x64 | number_theory | O(log min(N,M)) | AC | 0.031 s | 56 KB | 11324856 |

\* Accepted；尚未达到排名目标，该版本仍有优化空间。
