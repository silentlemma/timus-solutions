# 1430. 罪与罚

[Timus 1430](https://acm.timus.ru/problem.aspx?space=1&num=1430) · 难度 461 · number_theory

原题作者 Nikita Rybak、Ilya Grebnov 与 Dmitry Kovalioff，出自 Timus Top Coders: First Challenge。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

商品单价为 A 或 B，每种可以买任意多件，可花的钱为 N（1 ≤ A, B, N ≤ 2·10⁹）。求
x 和 y，使 x·A + y·B ≤ N 且尽量大；任何最优的一对都可以。

时间限制：0.5 秒。内存限制：64 MB。

## 输入

A、B 和 N。

## 输出

x 和 y。

## 评测方式

仓库使用语义检查器，接受满足以下条件的任意输出。 按原价格顺序输出两个非负数量，总价不得超过 N，且必须等于可达到的最大花费；并列最优对均有效。

## 样例

### 样例 1

输入:

```
8 5 22
```

输出:

```
2 1
```

## 解法

设 A ≥ B（否则交换两者，最后再把答案换回来）。若 x ≥ B，则可以把 B 件单价 A 的
商品换成 A 件单价 B 的商品，总价不变，所以存在 x < B 的最优答案；又由 x·A ≤ N
得 x ≤ N / A。于是 x 从 0 取到 min(N / A, B − 1)，对每个 x，剩下的钱买
y = (N − x·A) / B 件单价 B 的商品。因为 A ≥ B，要么 B ≤ √N，要么 N / A < √N，所以
x 至多约 44 722 个值；一旦恰好花完 N，循环立即停止。`O(√N)`。

注意事项：

- x·A 这样的乘积可用 32 位有符号整数表示（测试 03、06）；
- 若两个价格都大于 N，就什么也不买（测试 12）；
- 答案不唯一，所以测试使用检查器（测试 02）。

## 优化解法

新的 C++、Go、Rust 保留有界购买枚举。令 A≥B、g=gcd(A,B)，B/g 件 A 价商品可等价替换为 A/g 件 B 价商品，因此只需 0≤x≤min(floor(N/A),B/g−1)。未花金额 r=(N−xA) mod B 从 N mod B 开始，每步减 A mod B，负时加 B，循环内无除法。保存最小余数，最后一次恢复 y。所有花费均为 g 的倍数，N mod g 是余数下界，可据此提前结束。最坏枚举仍 O(√N)，另加欧几里得算法；改进算术常数。Go 有界句柄输入输出及 Rust C runtime 也减少运行时存储。保留简单源码；Python 复用基础版，Java 使用 FastInput 替代版。

Python 复用合格简单源代码，Java 使用独立 FastInput 版。简单 Java 保留教学，内存 15/17 不通过；优化版 492 KB 时间 6/17 通过。Python 468 KB 时间 6/19 通过且忽略内存。移除两个简单行星号：Java 不是独立优化目标，Python 已通过。无需相同副本。

`1430_number_theory_optimized.java`. Java 保留简单版本所述的算法和数据结构。固定字节缓冲区与 FastInput 替代 Scanner 及其正则表达式、区域设置处理。整数记号直接解析；需要字符串时仍进行 UTF-8 解码，十进制记号仍显式转换为数值。仅在需要前瞻时保存一个记号，输出算法不变。这样减少通用解析开销；表中列出算法工作量，输入扫描与字节数成正比，并使用有界输入缓冲区。

与 `1430_number_theory.java` 相比：时间 0.109 s → 0.109 s；内存 1684 KB → 492 KB。

## 各语言说明

各版算术状态 O(1)，仅存计数、余数和 gcd 标量，无预算大小表。完整读取的 Python/简单 Rust 另保留 I 输入字节，有界 Go/Rust 替代版仅固定缓冲。基础时间 O(√N)，gcd/余数版另需 O(log min(A,B)) 欧几里得工作。C++ 用 long long、优化 Go 用 int64、Rust 用 u64 存中间值；滚动余数临时和不保证适合有符号 32 位，即使最终花费≤N。

统一[标准](../../RATING_CRITERIA.md) 仅严格低于 1024 KB 时忽略内存，排除快于 0.015 s 的对手，仅自己的时间设下限。缓存优化 C++ 时间 1/45 通过，基础 29/45 不通过。优化 Java、简单 Python 如上通过。Rust 无当前编译器对手，同语言回退用一个合格 Rust 1.45，两版时间 2/2 通过。Go 无合格对手排名，优化星号表示数值未知而非测得失败。

优化 C++/Go/Rust 的三个注释修订均已在 160 文件批次取得精确源码的新 Accepted。执行代码和简单版本保留。私有 Go 批准已绑定候选和 C++ 参照的新哈希与 Accepted；下述自身历史比较用于定性准入，不赋数值排名。

完整 Go 排名没有其他作者，因此比较自己的 Accepted：可执行算法未变，新结果 #11331030 为 0.015 秒 / 324 KB，旧结果 #11315184 为 0.031 秒 / 292 KB。当前 C++ 参照为 #11331149，0.015 秒 / 112 KB。私有审计器保存绑定源码的定性批准，不据此赋予数值名次。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1430_number_theory.cpp](1430_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(sqrt N) | AC | 0.031 s | 128 KB | 11286201 |
| [1430_number_theory.go](1430_number_theory.go) | Go 1.14 x64 | number_theory | O(sqrt N) | AC | 0.031 s | 1068 KB | 11286202 |
| [1430_number_theory.java](1430_number_theory.java) | Java 1.8 | number_theory | O(sqrt N) | AC | 0.109 s | 1684 KB | 11286204 |
| [1430_number_theory.py](1430_number_theory.py) | Python 3.12 x64 | number_theory | O(sqrt N) | AC | 0.109 s | 468 KB | 11286203 |
| [1430_number_theory.rs](1430_number_theory.rs) | Rust 1.75 x64 | number_theory | O(sqrt N) | AC | 0.062 s | 220 KB | 11286205 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1430_number_theory_optimized.cpp](1430_number_theory_optimized.cpp) | G++ 13.2 x64 | number_theory | O(sqrt N + log min(A,B)) | AC | 0.015 s | 112 KB | 11331149 |
| [1430_number_theory_optimized.go](1430_number_theory_optimized.go) \* | Go 1.14 x64 | number_theory | O(sqrt N + log min(A,B)) | AC | 0.015 s | 324 KB | 11331030 |
| [1430_number_theory_optimized.rs](1430_number_theory_optimized.rs) | Rust 1.75 x64 | number_theory | O(sqrt N + log min(A,B)) | AC | 0.031 s | 56 KB | 11331127 |
| [1430_number_theory_optimized.java](1430_number_theory_optimized.java) | Java 1.8 | number_theory | O(sqrt N) | AC | 0.109 s | 492 KB | 11324975 |

\* Accepted；优化 Go 无合格对手排名。旧候选/参考审查需重新验证哈希，并非测得性能失败。
