# 1104. 使数能被“基数减一”整除的最小基数

[Timus 1104](https://acm.timus.ru/problem.aspx?space=1&num=1104) · 难度 95 · number_theory

原题作者 Igor Goldberg，出自 2001 年 5 月 Tetrahedron Team Contest。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

**当前源码验证。** 下方当前解法表已将修改后的文件与源码验证通过的Accepted提交关联。此前关于待提交或历史表项的审查记录描述重新提交前的阶段；其中等待Accepted的说明已由本次验证取代。每行的时间和内存均来自该行列出的同一次提交。独立简单版本为便于理解而保留，不作为优化目标。

## 任务

一个数用数字 `0`–`9` 和字母 `A`–`Z`（`A` = 10，…，`Z` = 35）写成，至多 `10^6` 位。求最小的基数
`k`（`2 ≤ k ≤ 36`），使这个字符串在 `k` 进制下是合法的数并且能被 `k − 1` 整除。如果不存在，输出 `No solution.`

时间限制：1 秒。内存限制：64 MB。

## 输入

一行数字。

## 输出

十进制的 `k`，或 `No solution.`

## 评测方式

输出按记号逐个比较；多余的空白字符无关紧要。

## 样例

### 样例 1

输入：

```
A1A
```

输出：

```
22
```

## 解法

因为 `k ≡ 1 (mod k − 1)`，`k` 的任何次幂模 `k − 1` 都余 1，所以 `k` 进制的数与其各位数字之和同余，这和十进制中被 9
整除的判别法是同一个道理。于是只需一次算出数字和 `S` 与最大数字 `m`，再让 `k` 从 `max(m + 1, 2)` 试到 36，输出第一个使
`k − 1` 整除 `S` 的值。对 `L` 位数字为 `O(L)`。

简单版保留 O(L) 个输入字符，Python/Rust 还建立 O(L) 个数字值。
求和及搜索进制本身只用 O(1) 个算术字。优化流式版用固定 4-KB
缓冲（Python 为 64-KB 块），故按 L 计辅助空间 O(1)。Python
translate/sum 可建另一块大小的临时对象，不复制整个数；输出
只有有界进制或固定文本。

当前 1104_number_theory_optimized.go 仅修正注释：记号扫描计算
非负数字和，有符号数的模处理属于 writeNumber。部分写入说明
移到缓冲写出旁。Accepted #11328265（0.031 s / 812 KB）属于
前一注释修订，当前源码等待自己的精确源码 Accepted。算法及
简单版保留。

注意事项：

- 基数必须大于每一位数字，所以从 `m + 1` 开始尝试；
- 在 2 进制下任何数都能被 1 整除，所以只由 0 和 1 组成的数答案总是 2，单独的 `0` 也是如此；
- 数字和至多 `35 · 10^6`，32 位整数放得下。

答案经过验证：用 Python 的大整数把整个字符串按每个基数转换，再直接取余数。

## 优化解法

`1104_number_theory_optimized.go`. 保留数字和整除判定：b 进制数模 b-1 等于数字和。单遍扫描记号，累计和及最大数字，最大值初始一，保证候选进制至少二。递增检查 greatest+1..36，输出首个可用进制，否则精确输出 No solution.。两个新版本均流式读字节、不保存数字串；Rust 还去掉数字向量。L<=10^6 使和至多35·10^6，安全容于有符号32位。时间 O(L+36)，额外状态 O(1) 加固定运行缓冲。 可移植的 os.Stdin.Read/os.Stdout.Write 与直接整数转换使用各 4096 字节的固定输入输出缓冲区。重复使用输出缓冲区前会处理部分写入。保留原有简单 Accepted 版本。

与 `1104_number_theory.go` 相比：时间 0.031 s → 0.031 s；内存 6608 KB → 812 KB。

`1104_number_theory_optimized.rs`. 保留数字和整除判定：b 进制数模 b-1 等于数字和。单遍扫描记号，累计和及最大数字，最大值初始一，保证候选进制至少二。递增检查 greatest+1..36，输出首个可用进制，否则精确输出 No solution.。两个新版本均流式读字节、不保存数字串；Rust 还去掉数字向量。L<=10^6 使和至多35·10^6，安全容于有符号32位。时间 O(L+36)，额外状态 O(1) 加固定运行缓冲。 Rust 版本通过 C 运行库读写，不保留解码后的输入 String，也不构造格式化的输出 String。保留简单版本及其 Accepted。

与 `1104_number_theory.rs` 相比：时间 0.015 s → 0.031 s；内存 7048 KB → 60 KB。

优化解法（C++、Java、Python）根本不保存长达 `10^6` 位的那一行：它们按 4 KB
（Python 为 64 KB）的块读取输入，边读边累加各位数字，因此无论长度多少都只需
很少的内存。Python 用 `bytes.translate` 一次把整块转换成数字值，再用 `sum`
求和，不需要用 Python 代码逐个字符循环。C++：0.015 s，而不是 0.093 s；
96 KB，而不是 2640 KB。Java：372 KB，而不是 5448 KB，时间不变。Python：
0.109 s，而不是 0.265 s；588 KB，而不是 17808 KB。

## 语言说明

2026 年 11 月 18 日记录描述历史快照。当前比较在选组前排除低于
0.015 s 的对手，而本方更低时间只在比较时抬到下限。Accepted
配对测量仍为原始数据，采用当前统一规则。

`1104_number_theory_optimized.go` 的当前缓存有合格对手，确认前一
Accepted 源码低于 1 MiB、按普通时间名次准入。内存收益是测量，
不是另一准入规则；当前注释修订仍需自己的 Accepted。

`1104_number_theory_optimized.rs` 现有合格对手，确认低于 1 MiB
的普通时间名次准入。内存减少不构成独立准入条件。

当前准入使用统一[排名标准](../../RATING_CRITERIA.md)：普通前十/前
15%，或适用时精确编译器小样本参考；低于 1 MiB 只比时间。改善
30% 或单独语言第一名不构成准入条件。保留有意义的教学版本，
不添加优化目标星号。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1104_number_theory.cpp](1104_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(L) | AC | 0.093 s | 2640 KB | 11279172 |
| [1104_number_theory.go](1104_number_theory.go) | Go 1.14 x64 | number_theory | O(L) | AC | 0.031 s | 6608 KB | 11279173 |
| [1104_number_theory.java](1104_number_theory.java) | Java 1.8 | number_theory | O(L) | AC | 0.109 s | 5448 KB | 11279175 |
| [1104_number_theory.py](1104_number_theory.py) | Python 3.12 x64 | number_theory | O(L) | AC | 0.265 s | 17808 KB | 11279174 |
| [1104_number_theory.rs](1104_number_theory.rs) | Rust 1.75 x64 | number_theory | O(L) | AC | 0.015 s | 7048 KB | 11279176 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1104_number_theory_optimized.cpp](1104_number_theory_optimized.cpp) | G++ 13.2 x64 | number_theory | O(L) | AC | 0.015 s | 96 KB | 11303551 |
| [1104_number_theory_optimized.java](1104_number_theory_optimized.java) | Java 1.8 | number_theory | O(L) | AC | 0.109 s | 372 KB | 11303552 |
| [1104_number_theory_optimized.py](1104_number_theory_optimized.py) | Python 3.12 x64 | number_theory | O(L) | AC | 0.109 s | 588 KB | 11303553 |
| [1104_number_theory_optimized.go](1104_number_theory_optimized.go) | Go 1.14 x64 | number_theory | O(L+36) | AC | 0.031 s | 808 KB | 11330995 |
| [1104_number_theory_optimized.rs](1104_number_theory_optimized.rs) | Rust 1.75 x64 | number_theory | O(L+36) | AC | 0.031 s | 60 KB | 11325127 |
