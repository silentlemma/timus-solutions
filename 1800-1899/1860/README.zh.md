# 1860. 斐波阶乘

[Timus 1860](https://acm.timus.ru/problem.aspx?space=1&num=1860) · 难度 469 · number_theory

原题作者 Denis Dublennykh（创意来自 Grigoriy Nazarov），出自 2011 年 8 月彼得罗扎沃茨克夏季集训的 Ural SU Team.GOV Contest。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

**当前源码验证。** 下方当前解法表已将修改后的文件与源码验证通过的Accepted提交关联。此前关于待提交或历史表项的审查记录描述重新提交前的阶段；其中等待Accepted的说明已由本次验证取代。每行的时间和内存均来自该行列出的同一次提交。独立简单版本为便于理解而保留，不作为优化目标。

## 任务

设 F₀ = F₁ = 1，Fᵢ = i·Fᵢ₋₁·Fᵢ₋₂。求 Fₙ 的约数个数模 10⁹ + 7。

时间限制：0.5 秒。内存限制：64 MB。

## 输入

n（1 ≤ n ≤ 10⁶）。

## 输出

Fₙ 的约数个数模 10⁹ + 7。

## 评测方式

仓库测试精确比较输出记号，记号之间的空白分隔不影响结果。

## 样例

### 样例 1

输入：

```
5
```

输出：

```
36
```

## 解法

设 f(0)=0、f(1)=1 为普通斐波那契数。k≥2 时，因子 k 在 F_k、F_(k+1) 中各出现一次，以后按斐波那契递推。因此 F_n=product(k^f(n-k+1), k=1..n)，k=1 不贡献质因子。对质数 p，e_p=sum(v_p(k) f(n-k+1))。v_p(k) 等于整除 k 的质数幂 p^a 的个数，故遍历每个质数幂的倍数并累加权重。约数个数为 product(e_p+1) modulo M=10^9+7。后面只有加法和乘法，所以指数也可对 M 取模。

筛质数、计算斐波那契余数、累加各等差数列，总项数 sum_p sum_a floor(n/p^a)=O(n log log n)，预处理同阶。很小 n 时将 log log 下界视为常数。所有版本时间 O(n log log n)、辅助空间 O(n)。简单 C++/Go/Java/Rust 保留两个64位数组和筛标记；简单 Python 保留两个整数引用列表、bytearray 和临时等差切片。切片峰值空间 O(n)，不是 O(1)。读 I 字节另需 O(I) 时间；整读输入的 Python/Rust 还需 O(I) 空间。标准输入只有一个至多七位整数。

自制样例 F_2=2、F_3=6、F_4=48、F_5=1440=2^5·3^2·5，约数有6·3·2=36个。n=1 时空质数乘积为1。质数幂超过 n 必须安全退出，所有界均在64位域内。Python Accepted 使用 PyPy3.10，并不保证相同 CPython 性能。

## 优化解法

C++、Go、Rust 只保留一个 uint32 斐波那契数组，weight(k)=fib[n-k+1]。两余数和至多2(M-1)=2000000012<2^31，一次条件减法即可。奇数 p 的位索引是 p/2，字节 (p/2)/8、位 (p/2)%8。单独处理2，只从 p² 按2p标记奇倍数。字节数 floor((floor(n/2)+8)/8) 覆盖最后下标，约 n/16 字节。

固定质数 p，所有幂总共累加 sum_a floor(n/p^a)≤n/(p-1)≤n 项。每权重小于 M，未取模的 uint64 指数小于 nM≤1000000007000000<2^63，因此每质数只取模一次安全。答案乘积至多(M-1)M<2^63。乘幂前检查 power>n/p，筛检查 p≤n/p。这证明压缩和推迟取模安全；时间 O(n log log n)、空间 O(n)。

紧凑 Java 同样只存一个 int[]，但使用完整 boolean[] 筛，不是奇数位筛；long 指数每个质数幂后取模。紧凑 Python 用 array("I")，原地反转后移除最后的零，仍有 weight[k]=f(n-k+1)。bytearray 和临时切片仍为 O(n)，余数适合 Accepted x64 环境的 unsigned int。两份 Python 数学算法相同。紧凑独立进程先刷新 stdout/stderr，再 os._exit(0)；省略解释器清理不等于已证明加速。

历史配对：C++0.031s/15492KB→0.031s/3700KB；Go0.046s/18860KB→0.031s/4800KB；Rust0.046s/16684KB→0.046s/3888KB；Java0.187s/18412KB→0.125s/8368KB；PyPy0.171s/34140KB→0.218s/14116KB。Python 内存更小但本次更慢，C++、Rust 时间持平。简单版本保留。三份紧凑 C++/Go/Rust 只新增解释注释，可执行记号未变；表格仍是旧 Accepted 的历史配对，最终字节需要新的 Accepted。

## 各语言说明

所有语言遵守统一[排名规则](../../RATING_CRITERIA.md)：前十或前15%，自身内存低于1024KB时只比较时间。精确编译器有1–10个有效对手时，按规定选第一/第二/第三作参考，以15%及至少一个显示时间刻度代替名次。选择样本前剔除快于0.015s的他人记录；回退旧编译器要注明。没有另设第一名或改进30%规则。

保存的现代 C++ 样本有45个对手：简单时间1/46、内存31/46，未达快速目标；紧凑历史1/46、2/46达标。Java 有15个对手，简单3/16时间、14/16内存未达标；紧凑3/16、5/16达标。保留简单 Java 是为了清楚，不能说其覆盖快速集合。PyPy 有两个精确对手，第二参考10598544为0.406s/18108KB，界0.46690s/20824.20KB。简单0.171s/34140KB内存失败，紧凑0.218s/14116KB两项通过。这里所有内存都大于1024KB，均须比较。

Go 无现代对手，回退一份 Go1.3，两个版本均在普通前十。Rust 回退两份 Rust1.58 x64，两个版本也在前十。旧编译器对照不是现代速度证明。注释后的紧凑 C++/Go/Rust 等待最终字节 Accepted；未变的简单 Go/Rust、紧凑 Java/Python 保留已证实覆盖。提交编号、同次时间内存配对不变，不把旧指标转给新字节。

紧凑 Go 使用32字节输入及64字节输出缓冲，七位输入、至多十位答案均能容纳，补充读取处理空白。紧凑 Rust 使用 getchar/putchar，正常返回刷新 C 输出，保留安全注释。Java 的1024字节读取器只读一个整数，main 不调用通用输出辅助类。两份 Python 与简单 Rust 整读输入，所有版本空间均由数组主导。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1860_number_theory.cpp](1860_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(n log log n) time; O(n) space | AC | 0.031 s | 15492 KB | 11325590 |
| [1860_number_theory.go](1860_number_theory.go) | Go 1.14 x64 | number_theory | O(n log log n) time; O(n) space | AC | 0.046 s | 18860 KB | 11290853 |
| [1860_number_theory.java](1860_number_theory.java) | Java 1.8 | number_theory | O(n log log n) time; O(n) space | AC | 0.187 s | 18412 KB | 11325560 |
| [1860_number_theory.py](1860_number_theory.py) | PyPy 3.10 x64 | number_theory | O(n log log n) time; O(n+I) space | AC | 0.171 s | 34140 KB | 11325600 |
| [1860_number_theory.rs](1860_number_theory.rs) | Rust 1.75 x64 | number_theory | O(n log log n) time; O(n+I) space | AC | 0.046 s | 16684 KB | 11325614 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1860_number_theory_optimized.cpp](1860_number_theory_optimized.cpp) | G++ 13.2 x64 | number_theory | O(n log log n) time; O(n) space | AC | 0.015 s | 3708 KB | 11333978 |
| [1860_number_theory_optimized.go](1860_number_theory_optimized.go) | Go 1.14 x64 | number_theory | O(n log log n) time; O(n) space | AC | 0.031 s | 4836 KB | 11333372 |
| [1860_number_theory_optimized.rs](1860_number_theory_optimized.rs) | Rust 1.75 x64 | number_theory | O(n log log n) time; O(n) space | AC | 0.015 s | 3884 KB | 11333980 |
| [1860_number_theory_optimized.java](1860_number_theory_optimized.java) | Java 1.8 | number_theory | O(n log log n) time; O(n) space | AC | 0.125 s | 8368 KB | 11325040 |
| [1860_number_theory_optimized.py](1860_number_theory_optimized.py) | PyPy 3.10 x64 | number_theory | O(n log log n) time; O(n+I) space | AC | 0.218 s | 14116 KB | 11328686 |
