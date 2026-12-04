# 2100. 统计宾客并避开十三

[Timus 2100](https://acm.timus.ru/problem.aspx?space=1&num=2100) · 难度 29 · implementation

原题作者 Alexey Danilyuk，出自 2016 年乌拉尔联邦大学青少年锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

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

## 解法

从两位主人开始，以 `+one` 结尾的回复加 2，否则加 1，把 13 变成 14，再乘以 100。

第一个自编样例有四位不带伴侣的朋友及两位主人，费用600。第二个有八位朋友、三位伴侣及两位主人：加假人前13人，之后付14个座位的钱，即1400。

设I为输入字节数，T为最长行／词元跨度。各版本读取O(I)，回复长度有界时为O(n)，人数状态为常数。简单Rust用read_to_string保存全部输入，额外空间O(I)。两份Python逐行读取，O(T)；简单C++和Go只保存当前词元，O(T)。简单Java的Scanner保守缓冲界为O(I)，普通短输入时为常数。优化C++／Go／Java／Rust使用固定缓冲，额外空间O(1)。规范回复≤24字符时逐行／词元空间为常数。最多42个收费座位、4200；假人只把13变14，不提高最大值。

## 优化解法

优化的 C++ 解法用 `scanf` 代替 `iostream`，把回复读入 25 字节的缓冲区，并统计含 有 `+` 的回复，因为只有以 `+one` 结尾的回复才含有它.

优化的 Java 解法按 1 KB 分块读入，并和 C++ 解法一样逐字节统计回复中的 `+`，而不 是使用 `Scanner` 和字符串.

逐字节扫描邀请名单，每遇到加号就多计一位来宾。

**Python。** 从字节缓冲逐行读取邀请，根据每行后缀统计同行人数，不保留全部回复。

**Rust。** 以有界字节流读取邀请，仅保留识别 +one 所需的四字节后缀。 不保存完整输入或邀请字符串，人数规则不变。 在当前输入块内遍历连续数字，游标保持为局部变量，直到词元或块边界才更新共享位置，从而避免逐位调用字节读取函数。负值累积支持有符号最小值，无须逐位判断符号；保留 EOF 和可选符号处理。

Go 优化版逐字节扫描邀请记号并统计加号。名字只含拉丁字母且不允许其他后缀，因此数加号等价于检查 +one。

## 各语言说明

C++数组25字节包含终止零，scanf %24s；只有名字为拉丁字母且唯一可选后缀为+one时，数加号才等价。 Go以256字节bufio.Reader扫描n个词元；Java补充1024字节缓冲。 Python用buffered readline及惰性后缀测试生成器，不保存全部回复列表。 Rust使用4096字节native-read缓冲、4字节环形后缀和64字节输出缓冲；费用最多4位加换行。 EOF结束最后词元，native-write循环写完剩余部分（短写／错误分支仅通过代码阅读验证，未注入I/O故障）。 最大规范输入为503字节LF或524字节CRLF，流式读取仍支持补充缓冲。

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
