# 1055. 二项式系数的不同素因子个数

[Timus 1055](https://acm.timus.ru/problem.aspx?space=1&num=1055) · 难度 424 · number_theory

原题出自雷宾斯克国立航空学院。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

给定 `1 ≤ M < N ≤ 50000`，求能整除二项式系数 `C(N, M) = N! / (M! · (N − M)!)` 的不同素数的个数。

时间限制：1 秒。内存限制：64 MB。

## 输入

`N` 和 `M`。

## 输出

`C(N, M)` 的不同素因子个数。

## 评测方式

按记号逐一比较输出，多余的空白字符不影响结果。

## 样例

### 样例 1

输入：

```
5 3
```

输出：

```
2
```

### 样例 2

输入：

```
10 5
```

输出：

```
3
```

## 题解

`C(N, M)` 有几万位，所以根本不去计算它。能整除它的只可能是不超过 `N` 的素数，而素数 `p` 在 `x!` 中的指数由
勒让德公式给出：

```text
e_p(x!) = ⌊x/p⌋ + ⌊x/p²⌋ + ⌊x/p³⌋ + …
```

所以 `p` 整除 `C(N, M)` 当且仅当 `e_p(N!) − e_p(M!) − e_p((N − M)!) > 0`。用埃拉托斯特尼筛法列出不超过 `N` 的
素数，每个素数需要 `O(log N)` 次除法：总计 `O(N log log N)`。

简单筛保存 O(N) 个合数标记；指数和计数循环只需常数状态。Python
切片赋值还会构造 O(N) 的临时标记串，总辅助空间仍为 O(N)。优化
Go 奇数位筛为上限 50000 预留 391 个字（3128 字节），不再逐值占字节。

注意事项：

- 阶乘本身立刻就会溢出：只处理指数；
- 必须检查所有不超过 `N` 的素数，包括大于 `N / 2` 的；
- `M = N − 1` 时 `C = N`，其素因子就是 `N` 的素因子。

等价的判断是库默尔定理：`p` 整除 `C(N, M)` 当且仅当在 `p` 进制下计算 `M` 加 `N − M` 时产生进位。测试用它核对过，
`N ≤ 3000` 时还通过分解精确的系数核对过。

## 优化解法

新 Go 版保留筛法与勒让德阶乘指数比较。单独处理素数 2，每个奇数只存一位合数标记，从 p² 开始以 2p 为步长标记。N≤50000，固定 391 个机器字共 3128 字节。奇数 x 对应位下标 x/2。若素数在 N! 中的指数大于在 M! 与 (N−M)! 中指数之和，就计一次。时间仍为 O(N log log N)，标准句柄代替 fmt 而不改变数学。保留全部原始版本，其他四种语言的合格基础版也覆盖快速集合。

Go 配对 Accepted 均为 0.015 s，内存从 1112 降至 352 KB（减少
68.3%）。这是同记录时间下的内存节省，不是测得的加速。

统一[排名标准](../../RATING_CRITERIA.md)下，当前缓存审计确认
C++、Python、Rust 基础版低于 1 MiB，只按时间通过。Rust 使用精确
编译器小样本参考，C++/Python 使用普通名次。简单 Java 未通过所需
两项；独立优化 Java 为 520 KB，仅按时间通过。Go 基础版及位筛版
均使用精确编译器小样本规则。

`1055_number_theory_optimized.java`. Java 保留简单版本所述的算法和数据结构。固定字节缓冲区与 FastInput 替代 Scanner 及其正则表达式、区域设置处理。整数记号直接解析；需要字符串时仍进行 UTF-8 解码，十进制记号仍显式转换为数值。仅在需要前瞻时保存一个记号，输出算法不变。这样减少通用解析开销；表中列出算法工作量，输入扫描与字节数成正比，并使用有界输入缓冲区。

与 `1055_number_theory.java` 相比：时间 0.093 s → 0.109 s；内存 1680 KB → 520 KB。

## 各语言说明

以下说明针对基础实现。

- 各语言都用同样的筛法；Python 用一次 `bytearray` 切片赋值标记一个素数的所有倍数。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1055_number_theory.cpp](1055_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(N log log N) | AC | 0.015 s | 184 KB | 11278720 |
| [1055_number_theory.go](1055_number_theory.go) | Go 1.14 x64 | number_theory | O(N log log N) | AC | 0.015 s | 1112 KB | 11278721 |
| [1055_number_theory.java](1055_number_theory.java) | Java 1.8 | number_theory | O(N log log N) | AC | 0.093 s | 1680 KB | 11278729 |
| [1055_number_theory.py](1055_number_theory.py) | Python 3.12 x64 | number_theory | O(N log log N) | AC | 0.078 s | 580 KB | 11278723 |
| [1055_number_theory.rs](1055_number_theory.rs) | Rust 1.75 x64 | number_theory | O(N log log N) | AC | 0.031 s | 268 KB | 11278731 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1055_number_theory_optimized.go](1055_number_theory_optimized.go) | Go 1.14 x64 | number_theory | O(N log log N) | AC | 0.015 s | 352 KB | 11314956 |
| [1055_number_theory_optimized.java](1055_number_theory_optimized.java) | Java 1.8 | number_theory | O(N log log N) | AC | 0.109 s | 520 KB | 11324817 |
