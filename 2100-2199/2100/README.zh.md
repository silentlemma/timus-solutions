# 2100. 统计宾客并避开十三

[Timus 2100](https://acm.timus.ru/problem.aspx?space=1&num=2100) · 难度 29 · implementation

原题作者 Alexey Danilyuk，出自 2016 年乌拉尔联邦大学青少年锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

**当前已验证的 Accepted。** 修改后的文件已有各自源码匹配的 Accepted：`2100_implementation_optimized.go` — #11334929, 0.031 s / 900 KB; `2100_parsing_optimized.rs` — #11334940, 0.031 s / 48 KB。表格中的时间和内存均取自同一次列明的提交。下方标为历史的比较与排名属于旧提交，不能覆盖当前表格。易读的基础版本均保留。

**当前排名检查（保存的榜单）。** 已覆盖语言：cpp, go, java, python, rust。低于 1024 KB 时不比较内存；达到或超过该值时同时检查时间和内存。若其他源码覆盖该语言，教学基础版无论速度如何均保留。

## 任务

一对新人邀请了 n 位朋友；回复 `name+one` 表示这位朋友带一位伴侣来。所有人与新人坐在同一张桌子旁，如果恰好有 13 人，就加一个假人。每个座位 100 美元。输出晚宴的花费。时间限制 1 秒，内存限制 64 MB。

## 输入

首行是整数n，1 ≤ n ≤ 20。接下来的n行各有一条回复`name[+one]`：名字最多20个拉丁字母，可附加小写字面后缀`+one`。两位主人另计；伴侣不属于原来邀请的朋友。最长回复24字符。

## 输出

以美元计的花费。

## 评测方式

本地采用精确比较：run_tests.same对完整实际与期望文本执行rstrip()后比较，仅忽略整个输出末尾空白。开头空白、额外输出、内部空格及不同整数表示仍有区别。输出一个整数费用；没有浮点容差。

## 样例

### 样例 1

输入：

```
4
Ada
Boris
Cleo
Drew
```

输出：

```
600
```

### 样例 2

输入：

```
8
Eve+one
Faye
Gale+one
Hale
Ira
Juno
Kira+one
Liam
```

输出：

```
1400
```

## 已接受提交更新

更新的文件：[2100_parsing_optimized.rs](2100_parsing_optimized.rs)。解答表列出了与当前源文件完全对应的新 Accepted 结果。这些文件此前的比较测量和排名属于旧源文件版本，作为历史数据保留。缓存审计确认该题所有可用语言均有达标实现。保留教学版本以保持清晰；若同一源文件同时承担快速版本的角色，它也必须满足性能标准。

## 解法

从两位主人开始，以 `+one` 结尾的回复加 2，否则加 1，把 13 变成 14，再乘以 100。

第一个自编样例有四位不带伴侣的朋友及两位主人，费用600。第二个有八位朋友、三位伴侣及两位主人：加假人前13人，之后付14个座位的钱，即1400。

设I为输入字节数，T为最长行／词元跨度。各版本读取O(I)，回复长度有界时为O(n)，人数状态为常数。简单Rust用read_to_string保存全部输入，额外空间O(I)。两份Python逐行读取，O(T)；简单C++和Go只保存当前词元，O(T)。简单Java的Scanner保守缓冲界为O(I)，普通短输入时为常数。优化C++／Go／Java／Rust使用固定缓冲，额外空间O(1)。规范回复≤24字符时逐行／词元空间为常数。最多42个收费座位、4200；假人只把13变14，不提高最大值。

## 优化解法

优化的 C++ 解法用 `scanf` 代替 `iostream`，把回复读入 25 字节的缓冲区，并统计含
有 `+` 的回复，因为只有以 `+one` 结尾的回复才含有它：128 KB，而不是 396 KB，记录时间0.015 s而非0.031 s。这是单次成对测量，不保证可重复提速。

优化的 Java 解法按 1 KB 分块读入，并和 C++ 解法一样逐字节统计回复中的 `+`，而不
是使用 `Scanner` 和字符串：0.093 s，而不是 0.140 s；364 KB，而不是 1572 KB。

**历史测量。** 逐字节扫描邀请名单，每遇到加号就多计一位来宾。通过的提交 11301849 用时 0.031 秒、占用 924 KB；简单版用时 0.031 秒、占用 1076 KB。

从字节缓冲区读取邀请名单，根据每行后缀统计同行人数。通过的提交 11324260 用时 0.125 秒、占用 264 KB；简单版用时 0.078 秒、占用 420 KB。记录的运行时间高于简单版。

### 新的已通过版本

以下版本使用统一的[排名标准](../../RATING_CRITERIA.md)，并具有精确源码的 Accepted 证据。此前的性能讨论记录历史提交及快照，不构成另一套现行准入规则。有意义的简单版本及此前不同的实现均保留。

`2100_parsing_optimized.rs`. 以有界字节流读取邀请，仅保留识别 +one 所需的四字节后缀。不保存完整输入或邀请字符串，人数规则不变。 在当前输入块内转换完整数字段，仅在词元或块边界提交局部游标。负值累积支持有符号最小值，去掉逐位符号分支或读取调用，保留 EOF 和可选符号。

**历史测量。** 历史源码快照：Accepted #11329207 (Rust 1.75 x64): **0.015 s / 56 KB**. 历史对照: `2100_implementation.rs` (Rust 1.75 x64) — 0.046 s / 236 KB (#11294714)。此前精确源码#11330238为0.031 s / 48 KB，与表一致；旧时间不属于此前字节。

## 各语言说明

C++数组25字节包含终止零，scanf %24s；只有名字为拉丁字母且唯一可选后缀为+one时，数加号才等价。Go以256字节bufio.Reader扫描n个词元；Java补充1024字节缓冲。Python用buffered readline及惰性后缀测试生成器，不保存全部回复列表。Rust使用4096字节native-read缓冲、4字节环形后缀和64字节输出缓冲；费用最多4位加换行。EOF结束最后词元，native-write循环写完剩余部分（短写／错误分支仅通过代码阅读验证，未注入I/O故障）。最大规范输入为503字节LF或524字节CRLF，流式读取仍支持补充缓冲。

**历史测量。** 统一[排名标准](../../RATING_CRITERIA.md)：普通top10或top15%；精确编译器有1–10对手时改用第1／2／3参考、15%余量且至少一个计时刻度。我方内存<1024KB免比内存，否则两项都要通过。选择群体前排除自己及外部低于0.015s的记录，我方更快值提升到下限。无独立第一名、改善百分比或ID截断规则。缓存：优化C++时间1/455通过；Go时间6/13且924KB免内存，通过（基础1076KB需内存11/13，失败）。优化Java时间11/611通过top15%而非top10；基础时间393/611、内存227/611失败，保留教学。Python基础时间6/549、420KB已覆盖语言；优化PyPy时间506/549、264KB仍慢，保留星号。Rust精确1.75有4对手，第3名#11193289为0.015s/472KB，时间上限0.031s。当时优化0.031s/48KB通过；基础0.046s/236KB即使表面排名5/5也不满足替代的稀疏规则。不需要定性批准或虚构排名。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [2100_implementation.cpp](2100_implementation.cpp) | G++ 13.2 x64 | implementation | O(I) time; O(T) space | AC | 0.031 s | 396 KB | 11303533 |
| [2100_implementation.go](2100_implementation.go) | Go 1.14 x64 | implementation | O(I) time; O(T) space | AC | 0.031 s | 1076 KB | 11294707 |
| [2100_implementation.java](2100_implementation.java) | Java 1.8 | implementation | O(I) time; O(I) space | AC | 0.140 s | 1572 KB | 11303534 |
| [2100_implementation.py](2100_implementation.py) | Python 3.12 x64 | implementation | O(I) time; O(T) space | AC | 0.078 s | 420 KB | 11294708 |
| [2100_implementation.rs](2100_implementation.rs) | Rust 1.75 x64 | implementation | O(I) time; O(I) space | AC | 0.046 s | 236 KB | 11294714 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [2100_implementation_optimized.cpp](2100_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(I) time; O(1) space | AC | 0.015 s | 128 KB | 11303968 |
| [2100_implementation_optimized.java](2100_implementation_optimized.java) | Java 1.8 | implementation | O(I) time; O(1) space | AC | 0.093 s | 364 KB | 11303969 |
| [2100_implementation_optimized.go](2100_implementation_optimized.go) | Go 1.14 x64 | implementation | O(I) time; O(1) space | AC | 0.031 s | 900 KB | 11334929 |
| [2100_implementation_optimized.py](2100_implementation_optimized.py) \* | PyPy 3.10 x64 | implementation | O(I) time; O(T) space | AC | 0.125 s | 264 KB | 11324260 |
| [2100_parsing_optimized.rs](2100_parsing_optimized.rs) | Rust 1.75 x64 | parsing | O(I) time; O(1) space | AC | 0.031 s | 48 KB | 11334940 |

\* Accepted；尚未达到 [RATING_CRITERIA.md](../../RATING_CRITERIA.md) 中的排名目标，可继续优化。
