# 1889. 机场广播

[Timus 1889](https://acm.timus.ru/problem.aspx?space=1&num=1889) · 难度 308 · bruteforce

原题作者 Denis Dublennykh，出自 NEERC 2011 东部分区赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

**当前源码验证。** 下方当前解法表已将修改后的文件与源码验证通过的Accepted提交关联。此前关于待提交或历史表项的审查记录描述重新提交前的阶段；其中等待Accepted的说明已由本次验证取代。每行的时间和内存均来自该行列出的同一次提交。独立简单版本为便于理解而保留，不作为优化目标。

## 任务

Igor 听到了一段广播的 n 句话，知道其中一些句子的语言，其余是 "unknown"。广播用几种语言播报，每种语言至多一次，每种语言的句数相同。广播可能用了几种语言？按递增顺序列出所有可能，若一种也没有则输出 "Igor is wrong."。

时间限制：1 秒。内存限制：64 MB。句子按时间排列，每种语言占一个连续块，所有块有相同的正长度。

## 输入

第一行是整数 n（2 ≤ n ≤ 1000）。接着 n 行，每行一个由 4–20 个小写拉丁字母构成的语言名，或保留记号 "unknown"。至少一句的语言已知。

## 输出

按递增顺序列出所有可能的语言数，或者 "Igor is wrong."。

## 评测方式

仓库测试精确比较输出记号，记号之间的空白分隔不影响结果。

## 样例

### 样例 1

输入：

```
8
unknown
unknown
sami
unknown
unknown
unknown
unknown
unknown
```

输出：

```
1 2 4 8
```

### 样例 2

输入：

```
6
sami
unknown
tamil
unknown
sami
unknown
```

输出：

```
Igor is wrong.
```

### 样例 3

输入：

```
4
tamil
unknown
tamil
tamil
```

输出：

```
1
```

## 解法

候选语言数 k 必须整除 n，于是连续块长为 n/k。每块最多含一个已知语言，同一已知语言不能跨块。这既必要又充分：完全未知的块各分配不同的新语言。仅四字母名字就超过 1000 种，足够使用。按递增 k 检查约数。

第一个自编例仅一句已知，故 8 的全部约数 1、2、4、8 均可。第二例中同一语言在另一已知语言后重复，不可能。第三例中同名重复覆盖整个公告，只允许一块。失败句保留原样及句点。

设 I 为输入字节数，d(n) 为约数个数，名字长度上限为 20。基础版本遍历 1..n，仅约数扫描全部短语。C++ 用有序集合，时间 O(I + n d(n) log n)；Go/Java/Python/Rust 用哈希结构，期望 O(I + n d(n))，不保证哈希最坏常数。短语及工作集合占 O(n)。Python 还保留完整输入、记号及切片，Rust 保留整个 String，合计 O(I+n)。计入库输入/记号缓冲时，C++/Go/Java 的保守总界也是 O(I+n)，算法数据自身为 O(n)。

独立验证逐对比较已知短语：同名当且仅当块号相同。所有由两种已知语言和 unknown 构成的小公告，另穷举未知语言的完整赋值，用最大同名连续段验证此判定。覆盖 20 字母名字、最大 n、穿过 unknown 的重复、哈希冲突、输入缓冲边界及十进制前导零。

## 优化解法

Java 将已知名字映射到正 ID，零代表 unknown。仍枚举约数并检查块，用代际 int 数组代替每轮新建字符串集合。ID 和代数不超过 n，int 足够。输入缓冲 256 字节，合法名字适合初始 32 字节记号缓冲。期望时间 O(I + n d(n))，有限名字和输出下空间 O(n)。Accepted #11325437 为 0.109 s / 708 KB，未改基础 #11291124 为 0.125 s / 684 KB：观测时间更小但内存略大，单次运行不能证明稳定的因果加速。

Go 忽略 unknown 形成连续已知语言组，保留原始首尾下标。某名字在另一已知名字之后再次出现时，所有 k 均无效。否则每组必须在一个块中，相邻不同组须在不同块中；块号不降，比较相邻组足够。未知块可分配新名。设组数 G，构建期望 O(I+n)，约数检查 O(n+G d(n))；线性探测碰撞最坏使构建 O(n²)。20 字节零补全名字精确比较，区分哈希碰撞和前缀。固定 1000 组、2048 槽，必有空槽。下标/ID 适合 uint16。输入 64 字节，输出从 128 字节开始并用 append；逐个检查 n ≤ 1000，全部约数含换行最多 96 字节，数字最多四位。紧凑 #11311147 为 0.031 s / 792 KB，原基础 #11291120 为 0.031 s / 1236 KB：显示时间相同、内存更低。

Rust 树版本用 BTreeMap 编号借用名字，枚举至 sqrt(n) 的约数对，排序后用整数轮次验证。时间 O(I + n log n + n d(n))，约数枚举/排序被此界吸收。保留完整输入及 O(n) ID、树、标记和约数，空间 O(I+n)。原生 I/O 的读块 4096 字节、写缓冲 8192；分块读取不意味着不保存全部输入。no_main 入口在经 C runtime 返回前完成输出刷新。Accepted #11329230 为 0.015 s / 136 KB，基础 #11325666 为 0.046 s / 448 KB；每对指标属于各自同一次 Accepted。

仅现有基础 C++、Python 已覆盖快速要求。基础 Java/Rust 未过当前时间标准，保留作教学版，与通过的优化版并存。紧凑 Go 通过；修改的基础解析器另待新 Accepted。不为 optimized 后缀复制相同文件。

## 各语言说明

所有语言用[统一规则](../../RATING_CRITERIA.md)。本方内存严格低于 1024 KB 时只比较时间，否则两项都比。先排除其他作者低于 0.015 s 的结果。精确编译器有 1–10 条对手时使用指定参考及较大的 15% 时间容差/一个显示时钟步长；旧版本回退须明确。没有单独第一名要求或 30% 改进豁免。

C++ 缓存排除 33 条低于 0.015 s 后有 31 条当前对手，时间 1/32。Java 有 21 条，紧凑时间 6/22 过前十，基础 11/22 未过。Python 当前族有 11 条，其中三条精确 CPython 3.12；第三 #11167434 为 0.078 s / 924 KB，允许 0.093 s，本方 0.078 s / 528 KB 只比时间通过。此精确小组规则替代普通名次。Rust 一条精确 #10836299 为 0.015 s / 404 KB，允许 0.031 s：紧凑 0.015 过，基础 0.046 未过；两者内存均不足 1024 KB，不比较。

Go 一条精确 #10234375 为 0.031 s / 1524 KB，时间上限 0.046 s，必要时内存上限 1752.60 KB。紧凑只比时间通过，原基础两项也通过。基础 Go 现读字符串后用 strconv.Atoi 十进制转换。表内 #11291120、0.031 s / 1236 KB 是此前字节的历史证据，不是当前修订的 Accepted。简单分块算法与注释保留，新字节等待自己的 Accepted。其余源码未改。

这些是保存的比较快照，不是新下载的实时名次：C++/Go/Python/Rust 缓存取得于 2026 年 11 月 4 日，Java 为 18 日。相同指标并列，不设提交 ID 或日期门槛。教学 Java/Rust 无星号不代表满足快速要求。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1889_bruteforce.cpp](1889_bruteforce.cpp) | G++ 13.2 x64 | bruteforce | O(I + n d(n) log n) time; O(I + n) total space | AC | 0.001 s | 512 KB | 11325660 |
| [1889_bruteforce.go](1889_bruteforce.go) | Go 1.14 x64 | bruteforce | O(I + n d(n)) expected time; O(I + n) total space | AC | 0.015 s | 1228 KB | 11333287 |
| [1889_bruteforce.java](1889_bruteforce.java) | Java 1.8 | bruteforce | O(I + n d(n)) expected time; O(I + n) total space | AC | 0.125 s | 684 KB | 11291124 |
| [1889_bruteforce.py](1889_bruteforce.py) | Python 3.12 x64 | bruteforce | O(I + n d(n)) expected time; O(I + n) total space | AC | 0.078 s | 528 KB | 11325663 |
| [1889_bruteforce.rs](1889_bruteforce.rs) | Rust 1.75 x64 | bruteforce | O(I + n d(n)) expected time; O(I + n) total space | AC | 0.046 s | 448 KB | 11325666 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1889_bruteforce_optimized.go](1889_bruteforce_optimized.go) | Go 1.14 x64 | bruteforce | O(I + n^2 + G d(n)) worst time; O(maxPhrases + tableSize) words | AC | 0.031 s | 792 KB | 11311147 |
| [1889_bruteforce_optimized.java](1889_bruteforce_optimized.java) | Java 1.8 | bruteforce | O(I + n d(n)) expected time; O(n) space | AC | 0.109 s | 708 KB | 11325437 |
| [1889_trees_parsing_optimized.rs](1889_trees_parsing_optimized.rs) | Rust 1.75 x64 | trees, parsing | O(I + n log n + n d(n)) time; O(I + n) total space | AC | 0.015 s | 136 KB | 11329230 |
