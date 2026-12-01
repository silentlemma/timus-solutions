# 1723. 桑德罗之书

[Timus 1723](https://acm.timus.ru/problem.aspx?space=1&num=1723) · 难度 62 · strings

原题作者 Ivan Burmistrov（由 Olga Soboleva 准备），出自 2009 年乌拉尔地区团体程序设计竞赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

时间限制：0.5 秒。内存限制：64 MB。

给定单词的每个子串都是一个咒语，其威力是它在单词中出现的次数（重叠的也计入）。输出一个威力最大的咒语。

## 输入

一个非空单词，由不超过 50 个小写拉丁字母组成。

## 输出

任意一个威力最大的咒语。

## 检查

清单用自定义检查器。恰好输出一个非空单词词元且为输入子串。检查器逐起点计出现次数，含重叠，与参考子串次数相等即可。任意并列最强子串均可，不限单字母；忽略首尾空白，多词元拒绝，无数值误差。检查器信任参考子串强度，不独立证明最优；另用穷举所有子串验证参考强度及程序输出。

## 样例

### 样例 1

输入：

```
pqrpqrpqr
```

输出：

```
pqr
```

## 解法

非空子串的每次出现都始于首字母的一次不同出现，故频次不超过该字母；最高频字母达到全部子串的最大值。计 26 字母并任选最大。重叠不破坏映射：`abababa` 有三个 `aba`，却有四个 `a`。自编例中 `pqr` 出现三次，与 `p`、`q`、`r` 并列，也合法最强。

n≤50 为词长，A=26 固定字母表，I 为物理输入。教学计数时间 O(n+A)，表中 O(n) 视 A 常数及紧凑输入 I=O(n)。C++/Go 存词和 A 计数，空间 O(n+A)。Java Scanner 存词并在 toCharArray() 创建临时 n 字符数组，峰值算法空间 O(n+A)，另库/运行时缓冲。Python Counter 从临时输入串建立并存至多 A 项，most_common(1) 只选一个最大而非全排序；含输入 O(n+A)，计数器本身 O(A)。Rust 保留全部输入 String 及 A 计数，O(I+A)。单字母加换行输出为常数空间。这些载荷界不是评测 RSS 预测。

## 优化解法

C++ 用 getchar() 边读边计，不存词：O(I+A) 时间、O(A) 辅助空间，另固定标准 I/O 缓冲。Java 同样用 System.in.read() 在线维护最大并输出两字节；26 个有符号 byte 计数安全，每项≤50<128。O(I+A) 时间、O(A) 空间，无 Scanner、存词或 toCharArray()。Python 保留 strip 后输入字节，对 26 字母各做 word.count：O(I+An) 时间，含 read/strip 的峰值 O(I+n+A)，紧凑输入和固定 A 时 O(n)。用 C 字节扫描代替 Counter 分配，不是流式常数空间。max 选字母序首个最大，其他版本可选不同并列答案。

成对 Accepted 不变：C++#11303504（0.015 s /352 KB）对 #11303635（0.015 s /84 KB），节省 268 KB、时间相同；Java 基础 #11303505（0.125 s /1556 KB）对精确快版 #11327830（0.109 s /308 KB），节省 1248 KB；Python#11289349（0.078 s /404 KB）对 #11302183（0.078 s /392 KB），节省 12 KB、时间相同。Java 差一刻度不足以单独证明算法加速。早期 Java#11303774（0.14 s /348 KB）是独立历史指标对，非当前快版测量。保留全部有实质区别的教学文件。

## 语言说明

C++/Go 普通词输入，Java 基础用 Scanner 和临时字符数组；Python 基础 Counter，快版字节计数；Rust 存 stdin 并去首尾换行。流式 C++/Java 忽略非字母分隔。在合法小写 ASCII 单词及 CRLF/EOF 下等价，索引安全。并列答案可为长子串，虽然各程序输出一字母。现有 Go/Rust 教学文件已合格，无需相同快版副本。

按统一[标准](../../RATING_CRITERIA.md)，无额外第一名目标。缓存中两 C++ 低于 1024 KB 仅比时间 1/186，两 Python 仅比时间 6/162。快版 Java 308 KB 仅比时间：36/246≤ceil(15%×246)=37，通过且无星号。教学 Java 为清晰保留，时间 143/246、内存 117/246 未达标，由快版覆盖语言。Go 四精确版本对手取第三 #9156510（0.031 s /972 KB），限 0.046 s、1117.80 KB，本方 0.031 s /1068 KB 两项通过。Rust 两精确对手取第二 #11261410（0.031 s /508 KB），本方 228 KB 仅比时间，限 0.046 s。全部语言覆盖，指标与表标记不改。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1723_strings.cpp](1723_strings.cpp) | G++ 13.2 x64 | strings | O(n) | AC | 0.015 s | 352 KB | 11303504 |
| [1723_strings.go](1723_strings.go) | Go 1.14 x64 | strings | O(n) | AC | 0.031 s | 1068 KB | 11289348 |
| [1723_strings.java](1723_strings.java) | Java 1.8 | strings | O(n) | AC | 0.125 s | 1556 KB | 11303505 |
| [1723_strings.py](1723_strings.py) | Python 3.12 x64 | strings | O(n) | AC | 0.078 s | 404 KB | 11289349 |
| [1723_strings.rs](1723_strings.rs) | Rust 1.75 x64 | strings | O(n) | AC | 0.031 s | 228 KB | 11289353 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1723_strings_optimized.cpp](1723_strings_optimized.cpp) | G++ 13.2 x64 | strings | O(n) | AC | 0.015 s | 84 KB | 11303635 |
| [1723_strings_optimized.java](1723_strings_optimized.java) | Java 1.8 | strings | O(N) time; 26 byte counters | AC | 0.109 s | 308 KB | 11327830 |
| [1723_strings_optimized.py](1723_strings_optimized.py) | Python 3.12 x64 | strings | O(n) | AC | 0.078 s | 392 KB | 11302183 |
