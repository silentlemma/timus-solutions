# 1688. 首次超过分摊预算的账单

[Timus 1688](https://acm.timus.ru/problem.aspx?space=1&num=1688) · 难度 134 · implementation

原题作者 Alexander Ipatov，出自 2009 年 2 月 28 日第十届乌拉尔国立大学个人公开赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

三名队员点的东西一样，每次都由其中一人买单。另一名队员在别人替其支付的钱（每张账单的三分之一）超过 n 时即可退出。
按顺序给出账单，判断在第几次聚餐之后会发生这件事。

时间限制：0.5秒。内存限制：64MB。

## 输入

第一行包含 n 和 m（1 ≤ n ≤ 2 · 10⁹；0 ≤ m ≤ 3000），接下来 m 行各含一张账单金额，均为 1 到 2 · 10⁶ 之间的整数。

## 输出

对第一次满足条件的聚餐 x 输出 “Free after x times.”，若始终不满足则输出 “Team.GOV!”。

## 评测方式

清单选择精确文本比较：读取时将 CRLF 和 CR 统一为 LF，随后去掉各份完整输出末尾的空白并比较其余文本。两种回复的大小写、标点及内部空格仍有意义。展示的是仓库独立选择的示例。已注册的存储案例及固定种子生成案例均列于清单；生成案例的期望回复由易读 C++ 参考产生。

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

Python替代版保留一行及其分词而非全部输入，最大行长L时额外O(L)，另有生成器、标量和I/O缓冲。一行一个有界账单时很小，但任意行打包或填充不保证O(1)。此替代版仍读取所有m张账单。实测省内存不代表更快。

注意事项：

- 3n 可达 6 · 10⁹，累计和也一样：要用 64 位整数（测试 06）；
- 份额恰好等于 n 还不够，比较是严格的（测试 04 和 06）。

独立本地测试累加精确有理数份额，而非实现中的乘阈值比较。

## 优化解法

Python替代版通过遍历 `sys.stdin.buffer` 的生成器逐行取得词元，而不是读取全部输入并转换成最多3002个整数的列表。累计总额的判定条件与易读基础版相同。

保留的两个Python实现记录时间相同。流式版本减少输入存储，但其较小的实测内存低于统一规则比较内存的阈值。它是另一种已获Accepted的流式实现，不代表已证明加速，也不是独立的百分比准入规则。

## 各语言说明

按统一[排名规则](../../RATING_CRITERIA.md)，易读基础实现已覆盖每个语言族。只有Go使用至少1024KB，需要同时比较时间和内存；保留的C++、Java、Python和Rust行只比较时间。Rust覆盖采用审计记录中有效的同语言其他编译器版本回退。已获Accepted的流式Python替代版与易读的输入列表版本一同保留。覆盖Java和Rust语言族不需要额外优化文件。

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
| [1688_implementation_optimized.py](1688_implementation_optimized.py) | Python 3.12 x64 | implementation | O(m) | AC | 0.078 s | 436 KB | 11304440 |
