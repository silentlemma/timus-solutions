# 2098. 付现金还是多付保险费

[Timus 2098](https://acm.timus.ru/problem.aspx?space=1&num=2098) · 难度 325 · math

原题作者 Denis Dublennykh，出自 2014 年乌拉尔联邦大学公开个人赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

发生小事故后，司机可以付 b 卢布现金私了，或者报案让保险公司赔付。保险现在价格为 c，每年上涨 d，所以接下来 k 年分别为 c + d、c + 2d、…、c + kd；报案后这 k 次付款都高 p%。判断哪种选择更便宜（相等时选 Insurance）以及便宜多少。时间限制 1 秒，内存限制 64 MB。

## 输入

五个量均为整数。第1行b，1≤b≤100000；第2行c d，1≤c,d≤10000；第3行k p，1≤k,p≤100。首个上涨付款在下一年，为c+d，不是当前c。

## 输出

仅在直接支付严格便宜时第一行输出`Cash`，否则输出`Insurance`，包含相等情况。第二行输出非负节省卢布数。原评测允许绝对或相对误差≤10^-6；仓库程序均精确输出两位小数。

## 评测方式

本地exact调用run_tests.same对完整实际／预期输出rstrip()后精确比较，不使用浮点容差或整数分词。只忽略整个输出末尾空白；标签大小写、标签与金额换行、开头空白、标点及两位标准小数均有意义。本地格式严于原题数值容差；整数分可精确表示所有可能金额。

## 样例

### 样例 1

输入：

```
160
275 25
3 17
```

输出：

```
Cash
5.75
```

### 样例 2

输入：

```
800
420 30
4 35
```

输出：

```
Insurance
107.00
```

## 解法

两种选择都要付接下来 k 年的普通保险费 S = k·c + d·k(k + 1)/2。现金多付 b，报案多付 S·p/100。比较 100·b 与 S·p 可以全用整数（至多约 5·10⁹），二者之差的绝对值除以 100 就是节省的金额，精确输出两位小数。

自编例1三次付款300、325、350总计975；报案附加165.75，现金160，所以Cash省5.75。例2四次付款450、480、510、540总1980；报案附加693，现金800，Insurance省107.00。消去的是共同普通保费，而非附加费。

I为输入字节，T为最长输入行／词元跨度。五整数算术在界内为O(1)时间／状态，实际读取O(I)。C++、简单Go、实际调用的Java FastInput.nextLong及优化Rust用有界缓冲，空间O(1)。简单Java Scanner保守缓冲界O(I)，普通短输入为常量。Python读取分词三行，峰值O(T)。简单Rust read_to_string及优化Go ioutil.ReadAll保留全部输入O(I)，不能由常数算术推出常数总空间。常规最大输入LF为27字节、CRLF为30。Rust的64字节输入能继续补充额外空白，32字节输出在有效范围至多用19字节。S≤51500000、S*p≤5150000000，Rust的rate*years*(2*cost+increase*(years+1))除以2前≤10300000000，故64位必要且足够。100*b≤10000000。

## 优化解法

Rust 比较 100b 与整数附加费用 p·k·(2c+d(k+1))/2，差的绝对值已是以百分之一为单位的节省额，因此直接输出整数部分和两位小数。相等时选择 Insurance。所有计算均用 64 位整数，无需浮点格式化。固定字节缓冲区保存输入和完整输出。Rust 通过 C 运行库读写。

与表中的基础版本相比，本次记录有以下差异。相差一个计时刻度不能证明稳定加速。

- **Rust** — 耗时更短，内存更少。
- **Java** — 耗时更短，内存更少。
- **Go** — 耗时更短，内存更少。

## 各语言说明

Go 将输入读入字节缓冲区并直接转换数字。Java 使用 1024 字节的可重填缓冲区，以 String.format 格式化小数部分。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [2098_math.cpp](2098_math.cpp) | G++ 13.2 x64 | math | O(I) input + O(1) arithmetic; O(1) space | AC | 0.015 s | 136 KB | 11294670 |
| [2098_math.go](2098_math.go) | Go 1.14 x64 | math | O(I) input + O(1) arithmetic; O(1) space | AC | 0.031 s | 1080 KB | 11294672 |
| [2098_math.java](2098_math.java) | Java 1.8 | math | O(I) input + O(1) arithmetic; O(I) space | AC | 0.125 s | 1716 KB | 11325556 |
| [2098_math.py](2098_math.py) | Python 3.12 x64 | math | O(I) input + O(1) arithmetic; O(T) space | AC | 0.078 s | 424 KB | 11294673 |
| [2098_math.rs](2098_math.rs) | Rust 1.75 x64 | math | O(I) input + O(1) arithmetic; O(I) space | AC | 0.046 s | 228 KB | 11294676 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [2098_math_optimized.rs](2098_math_optimized.rs) | Rust 1.75 x64 | math | O(I) input + O(1) arithmetic; O(1) space | AC | 0.015 s | 60 KB | 11311232 |
| [2098_math_optimized.java](2098_math_optimized.java) | Java 1.8 | math | O(I) input + O(1) arithmetic; O(1) space | AC | 0.093 s | 904 KB | 11324795 |
| [2098_math_optimized.go](2098_math_optimized.go) | Go 1.14 x64 | math | O(I) input + O(1) arithmetic; O(I) space | AC | 0.015 s | 968 KB | 11344112 |
