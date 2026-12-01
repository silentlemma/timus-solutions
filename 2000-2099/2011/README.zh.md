# 2011. 是否至少有六种不同排列

[Timus 2011](https://acm.timus.ru/problem.aspx?space=1&num=2011) · 难度 103 · combinatorics

原题作者 Alexey Kungurtsev，出自 2013 年乌拉尔地区团体程序设计竞赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

给出 `n` 个符号，每个属于三种类型之一。用全部符号恰好组成一个长为 `n` 的词，相同符号不可区分。判断能否得到至少六个不同的词。每个给定符号必须恰好使用一次。

## 输入

第一行为 `n`，`1 ≤ n ≤ 100`。第二行为 `n` 个 1 到 3 的整数，表示类型。时间限制 0.5 秒，内存 64 MB。

## 输出

若至少有六个不同词，输出 `Yes`，否则输出 `No`。大小写必须一致，唯一答案按标记比较。

## 评测方式

按记号逐个比较输出。

## 样例

```
6
2 2 2 2 2 3
```

```
Yes
```

五个类型 2 的符号不可区分。唯一的类型 3 符号可放在六个位置中的任一个，恰有六个词，满足包含等号的门槛。增量方法直到最后一个符号才首次达到六。

## 解法

同一种类的碎片彼此相同，所以 k 个碎片（每种分别有 c₁、c₂、c₃ 个）能组成
k!/(c₁!·c₂!·c₃!) 个不同的单词。逐个读入碎片，并对已读部分维护这个数：读到第 k 个
碎片、它的种类现在出现 c 次时，把这个数乘以 k 再除以 c，总能整除。一旦这个数达到
6，答案就是 `Yes`：把剩下的碎片按固定顺序接在后面，单词仍然互不相同。如果始终
达不到 6，答案是 `No`。`O(n)`。

每一步之前这个数不超过 5，所以 5 · 100 在任何整数类型中都放得下；要先乘后除。

注意事项：

- 恰好六个单词就已经是 `Yes`；
- 不要计算完整的阶乘：会溢出。

## 优化解法

`2011_combinatorics_optimized.py` 的精确源码 CPython 3.12 x64 Accepted #11327046 为 0.078 秒／732 KB。2026 年 11 月 20 日保存的当前 Python 语言族组中，时间排名 1/52、内存 41/52。自身内存小于 1024 KB，故只要求时间，名次 1 达到统一标准，表行正确没有星号，不存在独立第一名目标。同一精确字节另有历史 PyPy 3.10 x64 Accepted #11325480：0.156 秒／264 KB。两组配对数据分开：表格选择 CPython，下方旧内存对比属于 PyPy。不增加 Python 副本或新算法，保留教学版本。

`2011_combinatorics_optimized.py`. 保留精确多项式递推 ways=ways*length/count[value]，达到六即停止。按 4096 字节块解析到三个频数，不在提前结束前先建立全部整数列表。追加元素不会减少排列数，未读后缀不能撤销成功。最坏 O(n) 时间，有界记号及块长 B 下 O(B) 空间。 Accepted 行标明实际评测运行时及成对时间/内存。先 flush 输出，再以 os._exit(0) 跳过解释器清理；实测内存收益属于该运行时，不代表渐近加速。

与 `2011_combinatorics.py` 相比：时间 0.109 s → 0.156 s；内存 516 KB → 264 KB。

`2011_combinatorics_optimized.java`. 保留增量多项式计数 ways=ways*length/count[newType]，达到六立即停止。增加符号不会减少排列数，故 Yes 后可忽略未读后缀。Java 保留原提前停止算法，只替换 Scanner。Rust 去掉完整输入 String 和解析值向量，直接消费符号类型。仅存三计数器，最坏时间 O(n)、辅助空间 O(1)。每次更新前 ways<=5、n<=100，乘积至多 500，普通整数足够，不需阶乘或大整数。保留 >=6 阈值及 Yes/No 大小写。

与 `2011_combinatorics.java` 相比：时间 0.125 s → 0.109 s；内存 1668 KB → 496 KB。

`2011_combinatorics_optimized.rs`. 保留增量多项式计数 ways=ways*length/count[newType]，达到六立即停止。增加符号不会减少排列数，故 Yes 后可忽略未读后缀。Java 保留原提前停止算法，只替换 Scanner。Rust 去掉完整输入 String 和解析值向量，直接消费符号类型。仅存三计数器，最坏时间 O(n)、辅助空间 O(1)。每次更新前 ways<=5、n<=100，乘积至多 500，普通整数足够，不需阶乘或大整数。保留 >=6 阈值及 Yes/No 大小写。

与 `2011_combinatorics.rs` 相比：时间 0.062 s → 0.046 s；内存 232 KB → 64 KB。

优化 C++ 使用 scanf 边读边计数，达到六即停止，代替基础版 iostream 和 n 元素向量。具名 Accepted 对为：基础 #11292493，0.031 秒／380 KB；优化 #11303791，0.015 秒／116 KB。显示时间相差一个计时刻度；单次配对观察并不证明稳定加速或新的渐近算法。

### 新的已通过版本

以下版本使用统一的[排名标准](../../RATING_CRITERIA.md)，并具有精确源码的 Accepted 证据。此前的性能讨论记录历史提交及快照，不构成另一套现行准入规则。有意义的简单版本及此前不同的实现均保留。

`2011_combinatorics_optimized.go`. 保留原有算法和边界处理，用数字及词元转换和可复用输出缓冲区替代 fmt。整个输入保存在字节缓冲区中，以存储输入的空间换取较少的通用输入输出开销。

Accepted #11328617 (Go 1.14 x64): **0.031 s / 964 KB**. 历史对照: `2011_combinatorics.go` (Go 1.14 x64) — 0.046 s / 1112 KB (#11292495).

## 各语言说明

五个语言族遵循统一[排名标准](../../RATING_CRITERIA.md)：通常前十或前 15%，精确编译器有 1–10 个对手时改用规定参考提交与刻度容差。自身内存小于 1024 KB 免比较。在计数、选组前排除快于 0.015 秒的对手，仅将自身更快时间归一化。没有独立第一名要求或按 30% 改进准入。保留有意义且正确的简单版。

优化 Java #11324782（0.109 秒／496 KB）保存的时间排名 8/127、内存 10/127，只需时间便达标。历史 PyPy #11325480（0.156 秒／264 KB）比较为时间 47/52、内存 1/52，不是上文选定的 CPython 配对。Go 有两个精确 Go 1.14 对手，第二个 #9192439（0.031 秒／1236 KB）给出时间上限 0.046 秒，需比内存时上限 1421.40 KB。基础 #11292495（0.046 秒／1112 KB）及优化 #11328617（0.031 秒／964 KB）均达标。

Rust 在当前及历史编译器均无合格外国提交，故数值排名未知，并非测得失败。审计另对优化 Rust #11324869 相对优化 C++ #11303791 及未变英文条件应用源码绑定的算法定性批准。原记录来自模型辅助评审与人工异常裁定，不声称独立逐项人工证明或数值名次。0.062 秒／232 KB → 0.046 秒／64 KB 是描述性测量，不是准入规则。缺少数值数据时保留已有 Rust 标记。优化 C++ 时间 1/114 而达标。

所有版本采用相同的精确前缀多项式递推，先乘再除，达到六即停止更新。C++／Go／Python／Rust 基础版先保存 n 个值；基础 Java 本已逐个读取并可提前停止。优化 C++／Java／Rust 流式读取词元、数值状态固定。Python 拆分 4096 字节块，停止消费词元前可能预读后缀；对有界词元与 B=4096 使用 O(B) 空间。优化 Go 仍整段读取字节并保存 n 个值，其变化是减少 fmt 开销，并非流式读取或新递推。对 I 个原始输入字节，解析需 O(I)；若空白填充无界，Python／Rust 基础版及优化 Go 在 O(n) 数值之外保留 O(I) 输入字节。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [2011_combinatorics.cpp](2011_combinatorics.cpp) | G++ 13.2 x64 | combinatorics | O(n) | AC | 0.031 s | 380 KB | 11292493 |
| [2011_combinatorics.go](2011_combinatorics.go) | Go 1.14 x64 | combinatorics | O(n) | AC | 0.046 s | 1112 KB | 11292495 |
| [2011_combinatorics.java](2011_combinatorics.java) | Java 1.8 | combinatorics | O(n) | AC | 0.125 s | 1668 KB | 11303363 |
| [2011_combinatorics.py](2011_combinatorics.py) | Python 3.12 x64 | combinatorics | O(n) | AC | 0.109 s | 516 KB | 11292497 |
| [2011_combinatorics.rs](2011_combinatorics.rs) | Rust 1.75 x64 | combinatorics | O(n) | AC | 0.062 s | 232 KB | 11292499 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [2011_combinatorics_optimized.cpp](2011_combinatorics_optimized.cpp) | G++ 13.2 x64 | combinatorics | O(n) | AC | 0.015 s | 116 KB | 11303791 |
| [2011_combinatorics_optimized.java](2011_combinatorics_optimized.java) | Java 1.8 | combinatorics | O(n) | AC | 0.109 s | 496 KB | 11324782 |
| [2011_combinatorics_optimized.rs](2011_combinatorics_optimized.rs) \* | Rust 1.75 x64 | combinatorics | O(n) | AC | 0.046 s | 64 KB | 11324869 |
| [2011_combinatorics_optimized.py](2011_combinatorics_optimized.py) | Python 3.12 x64 | combinatorics | O(n) time; O(B) space | AC | 0.078 s | 732 KB | 11327046 |
| [2011_combinatorics_optimized.go](2011_combinatorics_optimized.go) | Go 1.14 x64 | combinatorics | O(n) | AC | 0.031 s | 964 KB | 11328617 |

\* 已接受；这份 Rust 的数值排名未知，并非已测出的失败。审计另有算法定性批准，但它不代表数值名次。在缺少可比数值证据时保留原有标记。
