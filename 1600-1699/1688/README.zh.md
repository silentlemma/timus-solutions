# 1688. Team.GOV!

[Timus 1688](https://acm.timus.ru/problem.aspx?space=1&num=1688) · 难度 134 · implementation

原题作者 Alexander Ipatov，出自 2009 年 2 月 28 日第十届乌拉尔国立大学个人公开赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

三名队员点的东西一样，每次都由其中一人买单。另一名队员在别人替其支付的钱（每张账单的三分之一）超过 n 时即可退出。
按顺序给出账单，判断在第几次聚餐之后会发生这件事。

时间限制：0.5秒。内存限制：64MB。

## 输入

n 和 m（1 ≤ n ≤ 2 · 10⁹；0 ≤ m ≤ 3000），然后是 m 张账单，均为 1 到 2 · 10⁶ 之间的整数。

## 输出

对第一次满足条件的聚餐 x 输出 “Free after x times.”，若始终不满足则输出 “Team.GOV!”。

## 评测方式

清单为`judging: exact`，rstrip()后比较文本，只忽略末尾空白。两种答案的大小写、标点、内部空格仍有意义。展示自编样例，旧例留测试11/12。另行本地测试用每账单的精确有理数三分之一，独立验证首次严格超过。

## 样例

### 样例 1

输入：

```
3 4
3
3
3
1
```

输出：

```
Free after 4 times.
```

### 样例 2

输入：

```
4 4
3
3
3
1
```

输出：

```
Team.GOV!
```

## 解法

维护账单的累计和。份额 total / 3 超过 n 当且仅当 total > 3n，这样就不用处理分数；
在第一次满足该条件时停下。`O(m)`。

辅助空间取决于输入方式。教学C++/Go逐个读取账单，保存O(1)标量及固定stdio/Go4096字节缓冲。教学Java先保留整段StringBuilder和供StringTokenizer使用的String：输入长I时O(I)字符。教学Python全读分词，临时保存词元串和m+2整数列表；教学Rust保留输入String及m+2项Vec<i64>。两者O(I+m)存储，非恒定；提前得到答案不会消除初始全读分配。各版算术O(m)，含字符读取O(I+m)，答案长O(log(m+1)+1)。

Java替代版为固定4096字节解析缓冲及标量。Python替代版保留一行及其分词而非全部输入，最大行长L时额外O(L)，另有生成器/标量和I/O缓冲。一行一个有界账单时很小，但任意行打包/填充不保证O(1)。两版仍读取所有m张账单。Rust替代版经C I/O读取，首次超过即返回，标量及固定20字节数字缓冲，算法空间O(1)加运行时I/O。实测省内存不代表更快。

注意事项：

- 3n 可达 6 · 10⁹，累计和也一样：要用 64 位整数（测试 06）；
- 份额恰好等于 n 还不够，比较是严格的（测试 04 和 06）。

独立本地测试累加精确有理数份额，而非实现中的乘阈值比较。

## 优化解法

优化的 Java 解法从一个 4 KB 的缓冲区逐字节解析数字，缓冲区读完后再从 `System.in`
重新填充，而不是先把全部输入复制到 `StringBuilder`，再为分词复制成另一个字符串。
即使答案已经确定，它也会读完全部 m 张账单；总额和 3n 都可能达到 6 · 10⁹，所以都
用 `long` 保存：[1688_implementation_optimized.java](1688_implementation_optimized.java)。

优化的 Python 解法通过遍历 `sys.stdin.buffer` 的生成器逐行取出词元，而不是读入全
部输入再转换成最多 3002 个整数的列表；累计总额的方式与简单解法相同：
[1688_implementation_optimized.py](1688_implementation_optimized.py)。

### 实测改进

每个优化版本均已获 Accepted，且相对同语言的基础版本，时间或内存至少降低 30%。基础源代码均保留。负的降低比例表示开销增加。星号只表示尚未达到排名目标。

- `1688_implementation_optimized.java`: 时间降低 -60.26%; 内存降低 +62.20%; 基础版本: `1688_implementation.java`.

- `1688_implementation_optimized.py`: 时间降低 +0.00%; 内存降低 +44.67%; 基础版本: `1688_implementation.py`.

`1688_implementation_optimized.rs`. 直接累加每次金额，在第一个严格超过预算三倍的前缀处停止；相等时不触发答案。只保存累计值和位置，最坏时间 O(M)，额外空间 O(1)。 Rust 通过 C 运行库输入输出，避免完整的解码输入输出 String 和 Rust 格式化。简单且已通过评测的源代码保持不变。

与 `1688_implementation.rs` 相比：时间 0.015 s → 0.046 s；内存 232 KB → 52 KB。

## 各语言说明

按统一[排名规则](../../RATING_CRITERIA.md)，各语言简单文件已可覆盖，无需相同优化副本。仅Go达1024KB需比两项；唯一精确版对手#9178863（0.093 s /1220KB）给出限0.109 s /1403KB，我方0.015 s /1124KB合格。教学Java0.078 s /1016KB及两Python0.078 s只比时间；Java替代0.125 s /384KB未达时间，省内存也保留原星号。Rust当前无对手，同语言回退两个旧Rust1.9，两版普通排名合格。无空样本或提升30%准入。不同替代、成对Accepted指标和标记均保留。

## 解答

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1688_implementation.cpp](1688_implementation.cpp) | G++ 13.2 x64 | implementation | O(m) | AC | 0.015 s | 128 KB | 11304065 |
| [1688_implementation.go](1688_implementation.go) | Go 1.14 x64 | implementation | O(m) | AC | 0.015 s | 1124 KB | 11288883 |
| [1688_implementation.java](1688_implementation.java) | Java 1.8 | implementation | O(m) | AC | 0.078 s | 1016 KB | 11288886 |
| [1688_implementation.py](1688_implementation.py) | Python 3.12 x64 | implementation | O(m) | AC | 0.078 s | 788 KB | 11288885 |
| [1688_implementation.rs](1688_implementation.rs) | Rust 1.75 x64 | implementation | O(m) | AC | 0.015 s | 232 KB | 11304066 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1688_implementation_optimized.java](1688_implementation_optimized.java) \* | Java 1.8 | implementation | O(m) | AC | 0.125 s | 384 KB | 11304439 |
| [1688_implementation_optimized.py](1688_implementation_optimized.py) | Python 3.12 x64 | implementation | O(m) | AC | 0.078 s | 436 KB | 11304440 |
| [1688_implementation_optimized.rs](1688_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(M) | AC | 0.046 s | 52 KB | 11325143 |

\* Accepted；尚未达到排名目标，该版本仍有优化空间。
