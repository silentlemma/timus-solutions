# 1079. Stern 序列到 n 为止的最大项

[Timus 1079](https://acm.timus.ru/problem.aspx?space=1&num=1079) · 难度 112 · dp

原题作者 Emil Kelevedzhiev，出自 2001 年瓦尔纳冬季数学节信息学锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

数列定义为 `a₀ = 0`，`a₁ = 1`，当 `i ≥ 1` 时 `a₂ᵢ = aᵢ`，`a₂ᵢ₊₁ = aᵢ + aᵢ₊₁`。对每个给定的 `n`
（`1 ≤ n ≤ 99 999`），输出 `a₀, a₁, …, aₙ` 中的最大值。

时间限制：2 秒。内存限制：64 MB。

## 输入

最多十行，每行一个 `n`，然后另有一行 0。

## 输出

每个 `n` 对应的最大值，每行一个。

## 评测方式

按记号逐个比较输出；多余的空白不影响结果。

## 样例

### 样例 1

输入：

```
7
17
0
```

输出：

```
3
5
```

## 题解

每一项只引用下标更小的项，所以从 2 到 99 999 扫一遍就能填满整张表，再用前缀最大值
`best[i] = max(best[i − 1], aᵢ)` 一次性回答所有询问。建表 `O(N)`，每次询问 `O(1)`。

设 Nmax 为最大支持下标。教学 DP 用 O(Nmax) 项及前缀最大值；压缩 DP
虽只保留一半项，仍占 O(Nmax) 单元。数论 Java/Python 则存
O(log Nmax) 个 Fibonacci 系数（此处 19 个），每次查询仅 O(1)
个算术字。保留的输入与答案文本另计。

这就是 Stern 双原子数列。部分纪录值是斐波那契数，出现在整数下标 `n = (2^k ± 1)/3` 处；99 999 以内的最大值是 2584，
所以 32 位整数绰绰有余。

注意事项：

- 询问的顺序是任意的，以 0 结束，而 0 不是询问；
- 奇数下标的递推式用到 `aᵢ₊₁`，它的下标仍然小于 `2i + 1`，所以扫描的顺序是正确的。

存储及生成用例覆盖查询顺序、边界及终止零，生成答案采用易读 C++ 参考程序。此外，`tests/check_prefix.py` 加载真实的对数 Python 函数，将全部 99999 个合法正查询与定义递推的独立 DP 比较。精确 Java 源码的 Java 8 验证也在同一完整范围核验其对数函数。这些直接函数检查与完整评测输入输出格式测试分开。

## 优化解法

Java 优化版. 以 Stern 序列二进制前缀搜索替代整段 DP。相邻值 (a,b) 遇零变 (a,a+b)，遇一变 (a+b,b)。较小前缀分支用 Fibonacci 系数求余位最大值，也包含最终精确前缀。17 位上界仅需十九个 Fibonacci 数，并非答案表。每查询 O(log N) 算术，O(log Nmax) 小型预处理及 4096 字节有界输入输出。保留旧 DP。

两份对数实现中，(a,b) 是当前二进制前缀的相邻 Stern 值。n 的某位为一时，较小的零分支从 (a,a+b) 开始，剩余 r 位可任意选择。r=0 时最大值为 a，否则为 F[r+1]·(a+b)+F[r]·a，其中 F[0]=0、F[1]=1。r>0 时最后选一可取两分量之和；此前每步保留较大分量可最大化该和。初始 a≤a+b，这些选择产生 Fibonacci 系数。实际前缀遇一更新为 (a+b,b)，遇零为 (a,a+b)，最后还计入精确端点。因此覆盖全部 ≤n 的前缀，包括前导零。例如 n=20 某个较小分支的父状态为 (1,2)，r=2，最大值 2·3+1·1=7。

Python 优化版. 独立数论算法以 O(log n) 求 Stern 前缀最大值，不建 100000 项 DP。沿 n 的二进制前缀跟踪相邻 Stern 数；遇到一位时，较小的零分支不再受约束，其最大值是相邻数的 Fibonacci 加权组合。继续一分支用 a+=b，零位用 b+=a；末位后包括精确端点。n<=99999 只需按递推生成 19 个 Fibonacci 数，并非答案表；查询输入输出存储另计。保留易读的 DP 基础版与 Go 压缩替代版。

优化的 Go 解法只保存下标不超过 50 000 的项，因为下标不超过 99 999 的递推式不会用
到更靠后的项；项和前缀最大值都用 `uint16` 存储，这就够了，因为 99 999 以内没有超
过 2584 的项；询问则逐字节读取，而不是用 `fmt.Fscan`。

## 各语言说明

- 教学与压缩 DP 在读取查询前建立两个数组。独立数论 Java/Python
  仅预备 Fibonacci 系数，再遍历查询的二进制前缀，不建立两张
  前缀规模的 DP 表。

易读基础实现已为 C++, Rust 提供满足标准且源代码已验证的语言族覆盖，因此这些语言族不需要额外快速文件。表格保留每个剩余实现自己的Accepted及成对测量。

## 题解代码

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1079_dp.cpp](1079_dp.cpp) | G++ 13.2 x64 | dp | O(N) | AC | 0.015 s | 960 KB | 11278996 |
| [1079_dp.go](1079_dp.go) | Go 1.14 x64 | dp | O(N) | AC | 0.031 s | 2764 KB | 11278997 |
| [1079_dp.java](1079_dp.java) | Java 1.8 | dp | O(N) | AC | 0.125 s | 2364 KB | 11278999 |
| [1079_dp.py](1079_dp.py) | Python 3.12 x64 | dp | O(N) | AC | 0.125 s | 3280 KB | 11278998 |
| [1079_dp.rs](1079_dp.rs) | Rust 1.75 x64 | dp | O(N) | AC | 0.015 s | 1004 KB | 11279000 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1079_dp_optimized.go](1079_dp_optimized.go) | Go 1.14 x64 | dp | O(N) | AC | 0.031 s | 1224 KB | 11304026 |
| [1079_number_theory_optimized.java](1079_number_theory_optimized.java) | Java 1.8 | number_theory | O(log N) per query; O(log Nmax) precomputation | AC | 0.093 s | 408 KB | 11327743 |
| [1079_number_theory_optimized.py](1079_number_theory_optimized.py) | Python 3.12 x64 | number_theory | O(log n) per query; O(log max n) algorithm state | AC | 0.062 s | 456 KB | 11326678 |
