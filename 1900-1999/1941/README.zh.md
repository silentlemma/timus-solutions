# 1941. 统计多重集合相同的窗口

[Timus 1941](https://acm.timus.ru/problem.aspx?space=1&num=1941) · difficulty 432 · two_pointers

Original problem from Open Ural FU Personal Contest 2012 | by Andrey Demidov (prepared by Alex Samsonov).

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

**当前源码验证。** 下方当前解法表已将修改后的文件与源码验证通过的Accepted提交关联。此前关于待提交或历史表项的审查记录描述重新提交前的阶段；其中等待Accepted的说明已由本次验证取代。每行的时间和内存均来自该行列出的同一次提交。独立简单版本为便于理解而保留，不作为优化目标。

## 任务

每个字母由三个有序ASCII符号组成，每个码值在33至122之间，
共有90³=729000种字母。给定非空模式串m≤8000字母和非空文本
n≤500000字母，统计连续窗口中字母多重集合等于模式串的个数。
重复次数必须相同，字母内部符号顺序有意义，窗口允许重叠。
时限1秒，内存64 MB。

## 输入

第一行模式串，第二行文本。每个字母恰好三个相邻符号，字母之间
用空白分隔。第一行的边界决定模式长度，不单独给出m、n。

## 输出

一个整数：匹配窗口数。若m>n，输出0。

## 评测方式

比较一个整数标记，空白不影响结果。

## 样例

```
a!z a!z z!a Q7?
### a!z z!a a!z Q7? a!z a!z z!a Q7? a!z ###
```

```
5
```

## 解法

将三元组(a,b,c)编码为((a−33)·90+(b−33))·90+(c−33)。各位在
0..89，得到0..728999的双射，不是哈希。建729000项有符号缺额
数组D，初值为模式频率；另建m个编码的环形缓冲区，missing=m。

每次输入新字母，若缓冲区满，先移除最旧的x：修改前D[x]≥0
则missing加一，再将D[x]加一。插入y时，修改前D[y]>0则missing
减一，再将D[y]减一。覆盖环形位置并循环前进。missing为零时
统计一个窗口；尚未插满m个时，不可能满足m个所需出现，故不会误计。

不变量为D[x]=模式次数[x]−当前窗口次数[x]，且missing等于所有
正缺额之和。移除恰在原D[x]≥0时增加缺额；插入恰在原D[y]>0时
填补缺额，更新保持不变量。满窗口两边总次数相等，所以没有正
缺额等价于全部缺额为零，也即多重集合相等。每个长度m窗口恰访问一次。

设U=729000，时间O(U+m+n)，计数核心空间O(U+m)。C++、Java流式
读文本；Python、Go、Rust保存输入，完整程序总空间O(U+m+n)。
答案至多max(0, n−m+1)≤500000，有符号32位足够。

一个字母是三元组，不是单个ASCII字符；三元组内部重排会改变字母。
集合不能代替多重次数。移除看≥0，插入看>0，均在修改前判断。
计入重叠及最后窗口，不移动整个缓冲区，也不在每步扫描全字母表。
当m>n时没有窗口（测试03），因此上界必须取与零的较大值。

## 优化解法

`1941_two_pointers_optimized.py`. 保留精确 90 进制三元组编码和缺失次数滑窗不变量。729000 项差值及环形队列使用 Python 列表替代压缩 array 单元，避免每次更新的转换。文本经 16 KiB split 缓冲流式分词，不保留整段文本。更新前删除检查 deficit>=0，插入检查 deficit>0。时间 O(U+m+n)，状态 O(U+m) 加有界词缓冲，U=90^3。这是精确表示与输入输出权衡，并非哈希或新窗口算法；保留教学版。

历史 PyPy 3.10 x64 Accepted #11326701 测量旧优化 Python 源文件，指标为 0.234 s / 17756 KB。在保存的当前 Python 语言族编译器比较中，时间和内存均为 2/16。17756 KB 要求比较两项指标；两项都符合统一的前十名规则。不存在单独的第一名目标，该行没有星号。当前源文件只修正解释性注释中的一个词，仍需取得自身精确字节的 Accepted；表中保留历史编号及配对指标。更早的优化 CPython #11314998（0.89 s / 8604 KB）与未修改的简单 CPython #11327563（0.781 s / 33640 KB）是不同解释器上的独立配对结果。不能混合最小值，也不能把全部耗时差归因于算法。无需复制源文件。

仅格式化后的自身 Accepted：`1941_two_pointers.py` #11327563。保留基础算法及其余源文件。

新 Go、Python、Rust 保留精确的 90 进制三元组编码及缺失次数不变量。Go、Rust 中模式与窗口频数在 0..m、m≤8000，用压缩有符号 16 位差值将 729000 项表降至 1458000 字节；其环形缓冲用 32 位精确编码。Go、Rust 用有界缓冲流式读入，总空间 O(U+m)。Python 以整数列表保存差值和环形队列，以更大存储换更快更新；文本词经有界 16 KiB 缓冲流式输入，状态 O(U+m) 加有界输入空间。修改前，删除检查 ≥0，插入检查 >0。第一换行仍区分模式与文本，包括 CRLF。保留全部简单版；C++、Java 复用合格基础版覆盖快速集合。

保留的 Accepted 基础版 [1941_two_pointers.cpp](1941_two_pointers.cpp), [1941_two_pointers.java](1941_two_pointers.java) 也覆盖快速版本，无需复制文件。在保存的快照中，C++ 时间排名为 9/45、内存排名为 2/45，Java 分别为 4/21 和 1/21。按照[统一规则](../../RATING_CRITERIA.md)，两份程序的两项必需指标都满足通常的前十名要求。因此 Java 行不带星号。源文件证据及配对指标不变，不把速度变化归功于格式化。

## 各语言说明

以下说明针对基础实现。

缺额需有符号，过量字母产生负值。Python用紧凑signed int数组；
Go用int32与字节字段；Java直接解析三元组，不为每个字母分配String。
Rust只保存一次输入并迭代切片。不使用概率指纹或字典，比较完全精确。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1941_two_pointers.cpp](1941_two_pointers.cpp) | G++ 13.2 x64 | two_pointers | O(U+m+n) | AC | 0.046 s | 2996 KB | 11291874 |
| [1941_two_pointers.go](1941_two_pointers.go) | Go 1.14 x64 | two_pointers | O(U+m+n) | AC | 0.062 s | 21096 KB | 11291875 |
| [1941_two_pointers.java](1941_two_pointers.java) | Java 1.8 | two_pointers | O(U+m+n) | AC | 0.187 s | 3336 KB | 11291879 |
| [1941_two_pointers.py](1941_two_pointers.py) | Python 3.12 x64 | two_pointers | O(U+m+n) | AC | 0.781 s | 33640 KB | 11327563 |
| [1941_two_pointers.rs](1941_two_pointers.rs) | Rust 1.75 x64 | two_pointers | O(U+m+n) | AC | 0.031 s | 6000 KB | 11291881 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1941_two_pointers_optimized.go](1941_two_pointers_optimized.go) | Go 1.14 x64 | two_pointers | O(U+m+n) | AC | 0.031 s | 1864 KB | 11315003 |
| [1941_two_pointers_optimized.py](1941_two_pointers_optimized.py) | PyPy 3.10 x64 | two_pointers | O(U+m+n) time; O(U+m) space plus bounded input | AC | 0.218 s | 17832 KB | 11333971 |
| [1941_two_pointers_optimized.rs](1941_two_pointers_optimized.rs) \* | Rust 1.75 x64 | two_pointers | O(U+m+n) | AC | 0.015 s | 1364 KB | 11315010 |

\* Rust 已接受，但没有其他作者的 Rust 提交，旧编译器上也没有，因此数值比较未知。现有定性认可绑定到优化 Rust 源文件。星号表示缺少数值比较，不表示已测得失败或另有第一名目标。
