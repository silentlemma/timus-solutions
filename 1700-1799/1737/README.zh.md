# 1737. 助记符与回文 3

[Timus 1737](https://acm.timus.ru/problem.aspx?space=1&num=1737) · 难度 254 · strings

原题作者 Alexander Ipatov，出自第十四届乌拉尔国立大学公开团体程序设计锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

时间限制：1.0 秒。内存限制：64 MB。

按字母序列出由字母 a、b、c 组成、长度为 n、且不含长度至少为 2 的回文子串的所有单词。若它们总长度超过 100 000 个字母，输出 `TOO LONG`。

## 输入

n（1 ≤ n ≤ 20 000）。

## 输出

每行一个单词，或者 `TOO LONG`。

## 评测方式

清单选择 exact，运行器比较 output.rstrip()==expected.rstrip()：忽略整个输出末尾空白，内部空格、换行、单词顺序、缺词和大小写仍重要。因此按字典序每行一词。换行不计入 100000 字母上限：n=16666 有 99996 字母，加六个 LF 是 100002 输出字节，仍需列出；n=16667 输出 TOO LONG。

## 样例

### 样例 1

输入：

```
8
```

输出：

```
abcabcab
acbacbac
bacbacba
bcabcabc
cabcabca
cbacbacb
```

## 解法

长度至少为 2 的回文中间必有长度为 2 或 3 的回文，所以只需相邻字母不同、相隔一个的字母也不同。
于是任意连续三个字母都是 a、b、c 的某种排列，每个字母都重复三位之前的字母：单词是 a、b、c 六种排列之一的重复。
因此 n = 1 时有三个单词，更大的 n 都有六个；当 6n > 100 000，即从 n = 16 667 起，答案是 `TOO LONG`。`O(n)`。

五种简单实现都先构造并保留至多六个长度 n 的字符串，再检查上限；时间和额外空间 O(n)，TOO LONG 分支也如此。字符串个数常数不等于字节数常数。集合/映射处理 n=1 去重和顺序，Java 还构造完整 StringBuilder。优化版先判断上限。Go/Java/Rust 用 3072 字节周期对齐块和 4096 字节输出缓冲，输出状态常数；Go/Rust 及两个优化 Python 版另全读物理 I 字节输入，输入峰值空间 O(I)。C++ 保留固定 100006 字节完整答案数组及 257 字节哨兵输入数组，不是小块流式输出。文本 Python 保留一个长 n 的词，输出峰值 O(n)；二进制 Python 保留六个字节串及连接块，O(输出大小)，以空间换一次写出及独立进程 flush/os._exit。启动及一个刻度不保证可移植加速；下列百分比仍是历史测量。二进制 0.062 s/736 KB 比文本 0.093 s/444 KB 多用 292 KB。

自编 n=8 样例把每个三字母排列重复两遍，再取前两个字母。六个结果互异、有序，总计 48 字母。

注意事项：

- n = 1 时六种排列只给出三个不同的单词；
- 限制针对总长度，而不是单词个数。

对 n 不超过 9，列表与逐一检查所有由 a、b、c 组成的单词的结果一致。

## 优化解法

`1737_strings_optimized.cpp`. 保留 n>=2 时六个周期三单词的字典序生成，n=1 单独输出三个，6*n>100000 输出 TOO LONG。每对不同首两字母先放至多三个字节，再用 memcpy 倍增已生成前缀。需要再次重复的前缀长度都被三整除，最后短复制无需再重复；take<=filled 保证两区域不重叠。六词及换行全部保存在固定 100006 字节缓冲，一次写出；n=16666 时用 100002 字节。此版保留有界完整输出，不是流式输出块。时间 O(输出大小)，固定 O(100006) 缓冲。256 字节哨兵读取替代格式化输入。独立枚举至长度九及输出长度边界已检查，保留教学生成法。

精确源码 G++ 13.2 x64 Accepted #11327410 为 0.015 s/172 KB。保存的 2026-11-20 比较记录时间 1/50、内存 2/50，仅为历史快照。当前按所有语言统一规则准入，低于 1024 KB 只看时间，此版达标无星；没有独立 C++ 目标。旧 #11308823 的 0.031 s/112 KB 仍是独立历史提交，不是当前源码测量。教学源码不变。

- `1737_strings_optimized.cpp`: 0.015 s / 172 KB; 保留教学基础版 `1737_strings.cpp`: 0.031 s / 232 KB.

长度至少为二时，前两个不同字母唯一确定合法周期串。按字母序枚举字母对，即可直接按字典序输出六个串，无需集合、去重或排序。单字母情况单独输出三个串。构造前先判断输出是否过长。Go、Java 和 Rust 分块输出，Python 逐词输出；当前 C++ 保存有界完整输出，详见上文。

- `1737_strings_optimized.go`: 0.015 s / 964 KB; 基础版 `1737_strings.go`: 0.031 s / 1448 KB; 相对基础版的变化: 时间 -51.6%, 内存 -33.4%.
- `1737_strings_optimized.java`: 0.093 s / 388 KB; 基础版 `1737_strings.java`: 0.109 s / 3016 KB; 相对基础版的变化: 时间 -14.7%, 内存 -87.1%.
- `1737_strings_optimized.py`: 0.093 s / 444 KB; 基础版 `1737_strings.py`: 0.109 s / 980 KB; 相对基础版的变化: 时间 -14.7%, 内存 -54.7%.
- `1737_strings_optimized.rs`: 0.015 s / 196 KB; 基础版 `1737_strings.rs`: 0.015 s / 328 KB; 相对基础版的变化: 时间 -0.0%, 内存 -40.2%.

### 新的已通过版本

以下版本使用统一的[排名标准](../../RATING_CRITERIA.md)，并具有精确源码的 Accepted 证据。此前的性能讨论记录历史提交及快照，不构成另一套现行准入规则。有意义的简单版本及此前不同的实现均保留。

`1737_strings_implementation_optimized.py`. 运行时按索引生成字节排列，再以单个二进制块输出。源码没有保存预计算答案表。 独立程序先刷新两个输出流，再调用 os._exit(0)，在完整答案写出后跳过解释器清理。这只改变进程结束方式，不改变数学算法；简单版本仍保留。

Accepted #11329036 (Python 3.12 x64): **0.062 s / 736 KB**. 历史对照: `1737_strings_optimized.py` (Python 3.12 x64) — 0.093 s / 444 KB (#11308821).

## 语言说明

使用统一[标准](../../RATING_CRITERIA.md)：适用指标前 10 或前 15%，本方内存低于 1024 KB 时只看时间。精确编译器有 1–10 名对手时用稀疏参考替代排名。排除外部低于 0.015 s 时间；无对手不能证明形式覆盖。合格基础版无需复制；教学及不同版均保留。

缓存当前样本中 C++ 有 48 个对手：基础时间 42/49 未达，紧凑 1/49 达标，两版均低于 1024 KB。Java 有 17 个对手：基础时间 5/18 达、内存 15/18 未达；紧凑 388 KB 只看时间 1/18 达。CPython 有九个精确对手，不是全部 19 个当前 Python/PyPy 记录。第三 #11195186（0.078 s/732 KB）给出时间上限 0.093 s。本方 Python 均低于 1024 KB：基础 0.109 s 未达，普通 7/20 不绕过小样本；文本紧凑 0.093 s 和二进制 0.062 s 达标。

Go 当前无对手，但全版本同语言回退后有两个 Go 1.3：基础时间 1/3、内存 2/3 均达；紧凑 964 KB 仅时间 1/3 达。Rust 同样回退到一个 Rust 1.45，两版低于 1024 KB、时间 1/2 均达。两者都不是完全无对手，不需要逐个定性例外。Accepted 编号、成对时间/内存、源码及表格标记不变。

## 解答

简单表包含优先教学源码和保留的 Accepted 替代实现。各语言族的优先基础版见语言说明。

### 简单版本

| 解法 | 语言 | 方法 | 复杂度 | 结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1737_strings.cpp](1737_strings.cpp) | G++ 13.2 x64 | strings | O(n) | AC | 0.031 s | 232 KB | 11308913 |
| [1737_strings.go](1737_strings.go) | Go 1.14 x64 | strings | O(n) | AC | 0.031 s | 1448 KB | 11289457 |
| [1737_strings.java](1737_strings.java) | Java 1.8 | strings | O(n) | AC | 0.109 s | 3016 KB | 11308916 |
| [1737_strings.py](1737_strings.py) | Python 3.12 x64 | strings | O(n) | AC | 0.109 s | 980 KB | 11308917 |
| [1737_strings.rs](1737_strings.rs) | Rust 1.75 x64 | strings | O(n) | AC | 0.015 s | 328 KB | 11289460 |

### 优化版本

| 解法 | 语言 | 方法 | 复杂度 | 结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1737_strings_optimized.cpp](1737_strings_optimized.cpp) | G++ 13.2 x64 | strings | O(output size) time; fixed 100006-byte output buffer | AC | 0.015 s | 172 KB | 11327410 |
| [1737_strings_optimized.go](1737_strings_optimized.go) | Go 1.14 x64 | strings | O(output size) | AC | 0.015 s | 964 KB | 11308824 |
| [1737_strings_optimized.java](1737_strings_optimized.java) | Java 1.8 | strings | O(output size) | AC | 0.093 s | 388 KB | 11308825 |
| [1737_strings_optimized.py](1737_strings_optimized.py) | Python 3.12 x64 | strings | O(output size) | AC | 0.093 s | 444 KB | 11308821 |
| [1737_strings_optimized.rs](1737_strings_optimized.rs) | Rust 1.75 x64 | strings | O(output size) | AC | 0.015 s | 196 KB | 11308826 |
| [1737_strings_implementation_optimized.py](1737_strings_implementation_optimized.py) | Python 3.12 x64 | strings, implementation | O(output size) | AC | 0.062 s | 736 KB | 11329036 |
