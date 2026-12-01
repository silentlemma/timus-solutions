# 1073. 总价恰为 N 的最少正方形地块数

[Timus 1073](https://acm.timus.ru/problem.aspx?space=1&num=1073) · 难度 140 · number_theory

原题作者 Stanislav Vasiliev，出自 2001 年 2 月 Ural State University Personal Contest Online（Students Session）。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

边长为 `a` 的正方形地块价格为 `a²`。要恰好花掉 `N`（`1 ≤ N ≤ 60000`）并买尽可能少的地块，也就是把 `N`
写成个数最少的正整数平方之和。输出需要多少块地。

时间限制：1 秒。内存限制：64 MB。

## 输入

`N`。

## 输出

最少的平方数个数。

## 评测方式

按记号逐个比较输出；多余的空白不影响结果。

## 样例

### 样例 1

输入：

```
344
```

输出：

```
3
```

## 题解

答案不会超过 4：由拉格朗日四平方和定理，每个正整数都是四个平方数之和。其余情况很容易区分。

- 若 `N` 是完全平方数，答案为 1。
- 若对某个 `1 ≤ a < √N`，`N − a²` 是完全平方数，答案为 2；最多检查 244 次。
- 若 `N = 4^a (8b + 7)`，答案为 4：由勒让德三平方和定理，恰好是这些数不能表示为三个平方数之和。能被 4
  整除时就一直除以 4，再看除以 8 的余数。
- 其他情况答案为 3。

`O(√N)`。

所有仓库内的定理版只用 O(1) 个辅助算术字：平方检测、扫描及去掉
四的幂不建表、不递归。通用输入输出缓冲另计。下面提到的可选动态
规划另需 O(N) 个表项；它是备选方法，不是仓库内的实现。

对所有金额做动态规划 `best[v] = 1 + min best[v − a²]`，复杂度 `O(N√N)`，约 1000 万步，在编译型语言中也能
通过，但在 Python 中很慢，而上面的定理让它变得不必要。

注意事项：

- 因子 `4^a` 很重要：28 = 4 · 7 也需要四个平方数，所以只检查 `N mod 8 = 7` 是不够的；
- 浮点数平方根要先取整再平方回去，这样像 `6.9999…` 这样的结果不会漏掉完全平方数。

公式与动态规划的结果对 60000 以内的每个 `N` 都做了核对。

## 优化解法

`1073_number_theory_optimized.java`. 保留平方数定理：先判一个平方，去掉 4 的幂，再用勒让德 8b+7 情形判四个。两个平方改用单调双指针，从 1 与 floor(sqrt(n)) 开始，不再为每个候选开根。和太小增左端，太大减右端；无解则三个。去掉 4 的幂不改变最少个数。O(sqrt(N)) 时间、O(1) 空间；N<=60000，乘积适合 int。单个整数逐字节读取，不用 Scanner。保留教学源码。实际 Java count 函数对所有 1..60000 输入与独立动态规划比较。

精确源代码 Java 1.8 Accepted #11327336：0.093 s / 344 KB。2026-11-20 保存的编译器组比较：时间 2/210、内存 2/210。低于 1024 KB 时严格收录只看时间：前十或前 15%，相同指标共享名次，百分比名额向上取整。缓存审计确认仅按时间合格，与无星号 Java 行一致，不设单独第一名目标。此前记录的优化运行 #11304462 为 0.125 s / 352 KB，是独立历史指标对，并非本源代码的当前测量。保留教学版不变。

- `1073_number_theory_optimized.java`: 0.093 s / 344 KB; 保留教学基础版 `1073_number_theory.java`: 0.109 s / 1596 KB.

### 实测改进

当前 Java Accepted 的内存从 1596 KB 降至 344 KB，约减少 78.4%。
这是测得的收益，并非独立准入条件。当前使用统一
[排名标准](../../RATING_CRITERIA.md)；优化 Java 低于 1 MiB，
仅按时间合格。保留教学源码，不要求单独的第一名。

## 各语言说明

下面列表属于 2026-10-31 的历史快照，并非当前合格源码的完整清单。
当前缓存审计也确认简单 Python 仅按时间合格。低于 1 MiB 的
C++/Rust 仅比较时间；Go 基础版比较小样本参考的两项指标。
合格基础版直接复用，不建相同的优化副本。

- [1073_number_theory.cpp](1073_number_theory.cpp).
- [1073_number_theory.go](1073_number_theory.go).
- [1073_number_theory.rs](1073_number_theory.rs).

- Python 使用精确的 `math.isqrt`；其他语言对浮点平方根取整，对这么小的数是精确的。

## 题解代码

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1073_number_theory.cpp](1073_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(√N) | AC | 0.015 s | 132 KB | 11278937 |
| [1073_number_theory.go](1073_number_theory.go) | Go 1.14 x64 | number_theory | O(√N) | AC | 0.031 s | 1076 KB | 11278938 |
| [1073_number_theory.java](1073_number_theory.java) | Java 1.8 | number_theory | O(√N) | AC | 0.109 s | 1596 KB | 11278942 |
| [1073_number_theory.py](1073_number_theory.py) | Python 3.12 x64 | number_theory | O(√N) | AC | 0.078 s | 440 KB | 11278940 |
| [1073_number_theory.rs](1073_number_theory.rs) | Rust 1.75 x64 | number_theory | O(√N) | AC | 0.015 s | 228 KB | 11278944 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1073_number_theory_optimized.java](1073_number_theory_optimized.java) | Java 1.8 | number_theory | O(sqrt(N)) time; O(1) storage | AC | 0.093 s | 344 KB | 11327336 |
