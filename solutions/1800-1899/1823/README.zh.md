# 1823. 求气体状态方程中的未知量

[Timus 1823](https://acm.timus.ru/problem.aspx?space=1&num=1823) · 难度 348 · math

原题作者署名为 Benoît Paul Émile Clapeyron 和 Dmitri Mendeleev，出自 2011 年 3 月 19 日第十二届乌拉尔国立大学公开个人赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

理想气体状态方程 pV = nRT 联系压强 p、物质的量 n、体积 V 和温度 T，其中 R = 8.314。给出四个量中的三个，求第四个。
体积和温度必须为正。若数据矛盾输出 "error"，若该值不能唯一确定则输出 "undefined"。

时间限制：0.5 秒。内存限制：64 MB。

## 输入

三行 "X = value"，X 是 p、n、V、T 中三个不同的量，每个值都是不超过 1000 的非负整数。给出的 V 和 T 为正。

单位：p 为 Pa，n 为 mol，V 为 m³，T 为 K；题目指定 R = 8.314 J/(mol·K)。

## 输出

"X = value"，绝对或相对误差不超过 10⁻⁶；或者 "error"；或者 "undefined"。

## 评测方式

仓库测试按 |实际值-参考值| <= 1e-6·max(1,|参考值|) 比较数值记号，拒绝非有限值，并精确比较非数值记号。

## 样例

### 样例 1

输入：

```
T = 3
V = 4
n = 2
```

输出：

```
p = 12.471000
```

## 解法

从 pV = nRT 中解出缺少的量；给出的值都是整数，所以所有判零都是精确的。

- p = nRT/V 和 n = pV/(RT)：V 和 T 已给出且为正，结果总是确定的，可能为 0。
- V = nRT/p：若 p = 0，方程变成 0 = nRT，当 n = 0 时对任意 V 成立（"undefined"），当 n > 0 时对任何 V 都不成立（"error"）。若 p > 0 且 n = 0，V 将为 0，这不允许（"error"）。
- T = pV/(nR) 同理，把 p 换成 n。

使用 R = 8314/1000，将结果保留为精确的整数分数 a/b。用整数运算将其舍入到小数点后六位，恰好一半时向上舍入，再用固定的小数点输出整数部分和六位小数部分。Java 使用 `Locale.ROOT` 格式化数字。绝对舍入误差不超过 0.0000005；在输入范围内，所有中间值都可用有符号 64 位整数表示。

设输入有 I 字节，读取为 O(I)，有界整数运算为 O(1)。Python 和两个 Rust 程序均保留 O(I) 输入。C++、Go、Java 逐步读取，状态 O(1)：映射至多含三个量，缓冲区大小固定。标准三行输入长度有界。缩放分子至多 8.314·10¹⁵，加半个分母后仍在有符号 64 位范围内。

本仓库自编样例中，p = 2·8.314·3/4 = 12.471，输出 12.471000。

注意事项：

- 压强为零或气体量为零是允许的，当未知量是 p 或 n 时是合法的答案；
- 算出的体积或温度为零是错误，而不是答案；
- 各行的顺序任意；
- 测试 15 只检查零压强的普通格式，并未强制区域设置。教学 Java 已使用 `Locale.ROOT` 及含字面点号的整数格式 `%d.%06d`，紧凑版直接输出数字。过去声称此测试揭示默认区域设置错误，缺乏依据。

## 优化解法

Go 和 Rust 把教学版映射换为按 p,V,n,T 排列的四个槽。存在标记与数值分开，零不是缺失。在 1000pV = 8314nT 中，索引 XOR 1 找同侧另一因子，XOR 2 找另一侧。分子分母均零为 undefined；分母零或被迫为零的 V/T 为 error；其余用整数半上舍入到六位。Go 用 64 字节输入、40 字节输出、20 字节数字缓冲替代 fmt/映射；合法答案最多 19 字节。Rust 去掉 HashMap，但仍保留完整输入 String。所选测量对：Go 0.015 s/1116 KB → 0.015 s/776 KB；Rust 0.031 s/424 KB → 0.031 s/208 KB。显示时间持平，内存下降。

与表中的基础版本相比，本次记录有以下差异。相差一个计时刻度不能证明稳定加速。

- **Go** — 时间相同，内存更少。
- **Rust** — 时间相同，内存更少。
- **Java** — 耗时更短，内存更少。

## 各语言说明

Java 使用四个 long 变量，缺失量记作 −1。数字直接写入有界缓冲区，整数舍入与其他优化版相同。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1823_math.cpp](1823_math.cpp) | G++ 13.2 x64 | math | O(I) input; O(1) arithmetic; O(1) state | AC | 0.015 s | 384 KB | 11325589 |
| [1823_math.go](1823_math.go) | Go 1.14 x64 | math | O(I) input; O(1) arithmetic; O(1) state | AC | 0.015 s | 1116 KB | 11298046 |
| [1823_math.java](1823_math.java) | Java 1.8 | math | O(I) input; O(1) arithmetic; O(1) state | AC | 0.093 s | 1736 KB | 11298047 |
| [1823_math.py](1823_math.py) | Python 3.12 x64 | math | O(I) input; O(1) arithmetic; O(I) space | AC | 0.078 s | 572 KB | 11298048 |
| [1823_math.rs](1823_math.rs) | Rust 1.75 x64 | math | O(I) input; O(1) arithmetic; O(I) space | AC | 0.031 s | 424 KB | 11325613 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1823_math_optimized.go](1823_math_optimized.go) | Go 1.14 x64 | math | O(I) input; O(1) arithmetic; O(1) state | AC | 0.015 s | 776 KB | 11311181 |
| [1823_math_optimized.rs](1823_math_optimized.rs) | Rust 1.75 x64 | math | O(I) input; O(1) arithmetic; O(I) space | AC | 0.031 s | 208 KB | 11310736 |
| [1823_math_optimized.java](1823_math_optimized.java) | Java 1.8 | math | O(I) input; O(1) arithmetic; O(1) state | AC | 0.078 s | 504 KB | 11325039 |
