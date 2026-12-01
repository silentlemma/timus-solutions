# 2117. 两个平方根之和等于给定的根

[Timus 2117](https://acm.timus.ru/problem.aspx?space=1&num=2117) · 难度 544 · number_theory

原题作者 Pavel Klimov，出自 2019 年大学学术信息学奥林匹克。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

对整数 C，统计满足 √A + √B = √C 的非负整数对 A ≤ B 的个数。时间限制 1 秒，内存限制 256 MB。

## 输入

C（0 ≤ C ≤ 10¹⁸）。

## 输出

数对个数。

## 评测方式

仓库测试比较完整输出文本，仅忽略末尾空白。应保留有意义的空格、换行、大小写及标点。

## 样例

### 样例 1

输入：

```
28
```

输出：

```
2
```

### 样例 2

输入：

```
42
```

输出：

```
1
```

## 解法

记 C = s² q，q 无平方因子。把 √A = √C − √B 平方可知 √(BC) 是整数，进而 A 和 B 为 a² q 和 b² q，且 a + b = s；反之每种这样的拆分都成立。所以答案是满足 a + b = s 的 a ≤ b 的对数，即 ⌊s/2⌋ + 1（C = 0 只有 0, 0 一对）。

求整除C的最大平方数之根s。基础程序仅当d≤10⁶且d²≤递减余数R同时成立才试除；每除d²将s乘d，再除可能剩余一次d。若用完固定上限，剩余素因子都超过上限且计重至多两个。若因d²>R提前停止，R为1或素数，可能远低于上限：C=6除2后R=3。两种情况都仅当余数本身是非平凡平方时贡献整数根，不能声称所有余素数都大于10⁶。

设I为输入字节,D=1+min(10⁶,isqrt(C)),K=1+floor(cuberoot(C)),L=1+floor(log2(max(1,C)))。基础保守全时间O(I+D+L)，含零／一及重复因子删除。算术O(1)有界字。基础Python解析时临时分配整行，峰值O(W)，W最长行字节；Rust留全String O(I)。C++／Go／Java本题十进制字段有界缓冲。通常一数最多19位，所有基础额外空间均O(1)。轮式全时间O(I+K+L)，常数个有界整数，但Python open().read()解析时临时分配O(I)输入字节。这是C≤10¹⁸固定字模型，非任意精度单位操作。

自编例1，28=2²·7，s=2，数对(0,28)、(7,7)。例2为平方自由42=2·3·7，s=1，仅(0,42)。C=0另有唯一(0,0)。

## 优化解法

`2117_number_theory_optimized.py`. 仍提取 C 的平方部分，但 d³ 超过不断减小的余数即停止试除。完整去掉每个素因子的指数，根因子乘 d^(exponent//2)。测试 2 和 3 后只访问 6k±1。余数最多含两个计重素因子，一次精确 isqrt 平方测试即可取出唯一可能的平方因子。保留 C=0 答案与 root//2+1。至多 O(C^(1/3)) 次试除、常数个有界整数，保留原直观扫描版。

与 `2117_number_theory.py` 相比：时间 0.531 s → 0.218 s；内存 464 KB → 752 KB。

新 C++/Go 保留 C=s²q（q 无平方因子）及答案 floor(s/2)+1。C>0 时，将 √A = √C − √B 平方得到 2√(BC) = B + C − A。右侧的平方被四整除，所以右侧为偶数，BC 是平方。B>0 时，B 与 C 的素因子指数奇偶性相同，故 B=b²q、A=(s−b)²q。因此只需考虑 s 的整数拆分，包括 A=0。

完全平方数（含零）直接取 s=sqrt(C)。否则移除2、3的成对因子和剩余奇数次因子，再只试6k±1。当 d³ 超过不断缩小的余数 R 时停止：剩余素因子均≥d，计重数最多两个，只有 R 本身为平方才再贡献平方因子。浮点平方根估计经精确整数乘法校正，C≤10^18及首个失败立方均适合 uint64。相较逐整数到固定10^6，轮式枚举减少除法，自适应边界常更早结束。最坏 O(C^(1/3)) 时间、O(1) 额外空间。Go 通过标准句柄读入 64 字节缓冲。答案至多 500,000,001，九位数字加换行符只需十字节。所有基础均保留，当前覆盖另述。

当前表中指标使用已验证的源码证据。五份修订基础源码和更新native Rust均有精确字节的新Accepted；未变C++轮保留其归档源码确认。此前基础/native Rust的0.062秒/232KB和0.031秒/72KB为历史观察；保留基础实现，不要求另行达到优化排名。

### 新的已通过版本

`2117_number_theory_math_optimized.py`. 先去除小素因子并提前检测完全平方数，再用模 210 轮筛枚举至当前余数的立方根。此后余数至多含两个素因子，精确平方判定提取其平方贡献。原配对计数公式保持整数运算。 独立程序先刷新标准输出，再调用 os._exit(0)，在完整答案写出后跳过解释器清理。这只改变进程结束方式，不改变数学算法；简单版本仍保留。

Accepted #11328682 (Python 3.12 x64): **0.109 s / 976 KB**. 历史对照: `2117_number_theory_optimized.py` (Python 3.12 x64) — 0.218 s / 752 KB (#11325465).

`2117_number_theory_parsing_optimized.rs`保留精确平方部分公式、12个确定性Miller-Rabin底数及批量Brent/Pollard分解。奇数模采用基数2^64的Montgomery算术，以乘法和移位替代重复模乘中的除法。模数小于10^18<2^60，归约和可容纳于u128。Montgomery单位与模互素，因此批量gcd测试仍正确。保留有界native输入输出及_exit前完整写出。改进算术常数，不声称确定性最坏Pollard时间界。

更新native Rust的Accepted为#11334128：0.046秒/64KB，符合统一标准。历史#11329541仍为0.031秒/72KB，不将此前测量分配给新的Montgomery源码。



## 各语言说明

所有语言使用统一标准。保存的同编译器Rust参考允许0.046秒，新native结果达标且内存低于1024KB。独立基础版本只需正确，无需再优化。Go没有合格外部对手，应采用独立源码绑定的定性审查，不虚构数值排名。当前成对指标见表。 [RATING_CRITERIA.md](../../RATING_CRITERIA.md).

五份基础修订仅澄清残余退出解释，算术保持不变。native优化Rust还改变了上文所述的模乘；安全注释和有界输入输出保留。当前源码证据与历史指标分别记录。

Native Rust用12素数基与精确u128模乘。[Sorenson–Webster定理1.1](https://arxiv.org/html/1509.00864v1)中首次通过12基的合数大于10¹⁸，支持素性判定，不保证Pollard最坏时间。批量Brent/Pollard及重试时间仍启发式。最多59个计重素因子，递归／列表O(L)字；描述符输入／输出各256字节。负向累积适合i64，模乘适合u128。

C++／Go浮点sqrt估计以整数乘法修正，根≤10⁹及下一个平方适合64位，首个失败立方也适合。Go输入64字节、输出10字节，答案≤500000001即最多9位加换行。Rust写完native输出再_exit；Python轮仅刷新标准输出再os._exit(0)，非两个输出流。结束方式不改变数学／算法。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [2117_number_theory.cpp](2117_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(I+D+L) | AC | 0.031 s | 116 KB | 11333982 |
| [2117_number_theory.go](2117_number_theory.go) | Go 1.14 x64 | number_theory | O(I+D+L) | AC | 0.046 s | 1116 KB | 11333397 |
| [2117_number_theory.java](2117_number_theory.java) | Java 1.8 | number_theory | O(I+D+L) | AC | 0.125 s | 1584 KB | 11333983 |
| [2117_number_theory.py](2117_number_theory.py) | Python 3.12 x64 | number_theory | O(I+D+L) | AC | 0.484 s | 484 KB | 11333514 |
| [2117_number_theory.rs](2117_number_theory.rs) | Rust 1.75 x64 | number_theory | O(I+D+L) | AC | 0.046 s | 216 KB | 11333990 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [2117_number_theory_optimized.cpp](2117_number_theory_optimized.cpp) | G++ 13.2 x64 | number_theory | O(I+K+L) | AC | 0.015 s | 112 KB | 11315748 |
| [2117_number_theory_optimized.go](2117_number_theory_optimized.go) \* | Go 1.14 x64 | number_theory | O(I+K+L) | AC | 0.046 s | 276 KB | 11315923 |
| [2117_number_theory_optimized.py](2117_number_theory_optimized.py) \* | Python 3.12 x64 | number_theory | O(I+K+L) | AC | 0.218 s | 752 KB | 11325465 |
| [2117_number_theory_math_optimized.py](2117_number_theory_math_optimized.py) | Python 3.12 x64 | number_theory, math | O(I+K+L) | AC | 0.109 s | 976 KB | 11328682 |
| [2117_number_theory_parsing_optimized.rs](2117_number_theory_parsing_optimized.rs) | Rust 1.75 x64 | number_theory, parsing | Heuristic factoring + O(I); O(L) words | AC | 0.046 s | 64 KB | 11334128 |

\* 旧Python轮未达当前时间门限。Go无数字比较群体，保留现有未知排名标记，独立定性审查可批准算法。星号非Accepted判定；新字节证据另记。
