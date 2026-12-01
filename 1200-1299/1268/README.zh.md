# 1268. 小楚

[Timus 1268](https://acm.timus.ru/problem.aspx?space=1&num=1268) · 难度 722 · number_theory

原题作者 Pavel Atnashev，出自 2003 年 10 月 25 日乌拉尔国立大学锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

T个素数N，1≤T≤6553、2<N<65536，每项选择整数1≤K≤N。让K, K², K³,…模N的值在首次重复前有尽可能多的不同值，再取满足条件的最大K，以推迟绝对时间上的重复。每查询输出一个K。

时间限制：0.25 秒。内存限制：64 MB。

## 输入

首行T，1≤T≤6553；随后T行各一个素数N，2<N<65536。允许重复，保持查询顺序。

## 输出

每个 N 对应的 K，每行一个。

## 检查

`tests/tests.json`用精确`tokens`：恰好T个十进制答案且按查询顺序。忽略间隔空白/换行，额外token、重排、不同数字写法失败。任一本原根均达N−1个不同值，但期望最大本原根。

## 样例

### 样例 1

输入：

```
5
13
17
19
23
13
```

输出：

```
11
14
15
21
11
```

## 解法

模素数N时序列周期是K的乘法阶，本原根阶最大为N−1。对N−1的每个不同素因子q要求g^((N−1)/q)≠1 mod N，排除阶的所有真因子。降序候选得到最大本原根；重复模数缓存。

U为不同查询素数，kᵢ为Nᵢ候选数，ωᵢ为Nᵢ−1不同素因子数。筛分解除法O(log Nᵢ)，每候选至多ωᵢ次二进制幂，每次O(log Nᵢ)有界机器字模乘。总O(L log log L + I + T + Σᵤ kᵢ·ωᵢ·log Nᵢ)，I消费输入字节，L实际筛界。不能假定kᵢ常量，kᵢ≤Nᵢ−2；此处ωᵢ≤6，因前七素数乘积大于65535。本地及基础Python L=65536，快速Python用max N。先试除判断≤√L的小素数另至多O(L^(3/4))，已被筛界涵盖。

基础C++/Go全SPF/答案O(L+B)；Java另O(T)输出，Rust全表及输入/输出O(L+I+T)，Python分词输入、盒装SPF、查询/输出和U缓存，共O(I+L+T+U)。快速本地版L/2因子字节、L/2无符号16位根，O(L+B)，Java另O(T)输出、Rust另O(I)输入。快速C++两个16384字节I/O块。旧快速Python全输入、整数查询、临时set及答案/输出O(I+L+T+U)。Parsing Python用两字节unsigned-short数组T、U缓存字符串、T输出引用/拼接及奇因子字节、4096输入块：O(L+T+U+B)，不留全输入。根判据不变。

注意取最大根（N=17取14而非3），重复项保留位置，奇余数为1仍测试素因子2，模乘需足够位宽。此范围余数乘积适合unsigned 32，常规有符号版本用更宽整数。

## 各语言说明

基础程序全SPF，快速程序用上述奇数表示；缓存/空间按语言不同。旧快速Python 2368 KB未过必需指标，parsing Python 1824 KB历史对通过，≥1024 KB需两项。[统一标准](../../RATING_CRITERIA.md)适用，教学文件保留。

结构检查发现 `1268_number_theory_parsing_optimized.py` 未命名空白分隔值；现用 `SPACE_BYTE=ord(" ")`，仍恰好32，算法/分隔值/旧注释不变。表格保留历史 Accepted #11328772 的0.125 s / 1824 KB成对指标；修改哈希等待新精确 Accepted。

## 优化解法

`1268_number_theory_optimized.cpp`. 保留只处理奇数的因子筛、原根的素因子检验与答案缓存。对 a, b<p<65536，a*b 在 32 位内。预先计算 floor(2^32/p)，取乘积再乘该值的高 32 位所得商最多小一，一次条件减法即可得到精确余数。反复模乘无需除法、浮点数或概率检验。输入输出使用 16 KiB 块，搜索条件和渐近工作量不变。

精确源代码 Accepted #11326994：0.015 s / 196 KB。2026-11-20 保存的 G++ 13.2 样本：时间排名 1/43，内存排名 2/43。教学源代码保留。

优化版本只筛选奇数，并单独处理质因数 2。遇到相同的模数时直接使用缓存的答案。

Python 3.12 x 64（提交 11322010）的运行时间从 0.156 秒变为 0.125 秒，内存从 4400 KB 变为 2368 KB。

Rust 1.75 x 64（提交 11322011）的运行时间从 0.031 秒变为 0.031 秒，内存从 1420 KB 变为 312 KB。

Go 1.14 x 64（提交 11322012）的运行时间从 0.015 秒变为 0.031 秒，内存从 2420 KB 变为 1004 KB。

G++ 13.2 x 64（提交 11326994）相较保留的基础版本：时间 0.031 → 0.015 秒；内存 692 → 196 KB。

Java 1.8（提交 11322014）的运行时间从 0.109 秒变为 0.078 秒，内存从 2928 KB 变为 920 KB。

**简单版本的 Timus 提交记录**

G++ 13.2 x 64 №11322241 · Go 1.14 x 64 №11322242 · Java 1.8 №11322243 · Python 3.12 x 64 №11322244 · Rust 1.75 x 64 №11322245.

### 新的已通过版本

以下版本使用统一的[排名标准](../../RATING_CRITERIA.md)，并具有精确源码的 Accepted 证据。此前的性能讨论记录历史提交及快照，不构成另一套现行准入规则。有意义的简单版本及此前不同的实现均保留。

`1268_number_theory_parsing_optimized.py`. 将素数查询流式存入紧凑的无符号短整数数组，并在首次计算时缓存答案，避免临时集合；分解和求根搜索不变。 独立程序先刷新两个输出流，再调用 os._exit(0)，在完整答案写出后跳过解释器清理。这只改变进程结束方式，不改变数学算法；简单版本仍保留。

Accepted #11328772 (Python 3.12 x 64): **0.125 s / 1824 KB**. 历史对照: `1268_number_theory_optimized.py` (Python 3.12 x 64) — 0.125 s / 2368 KB (#11322010).

## 解答

已按当前文档中的约束和检查规则，逐项对照 `1268_number_theory_optimized.cpp` 重新验证 `1268_number_theory.go` 的既有定性批准。两份 Accepted 源码的哈希均未变，候选与参考均通过仓库当前测试。更新后的题意绑定保存在私有复核记录中。这是该源码的定性证据，不赋予数值名次，也不批准所有不同实现。

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|----|----|----|-----|------|----|----|---|
| [1268_number_theory.cpp](1268_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(L log log L + I + T + Σᵤ kᵢ·ωᵢ·log Nᵢ) | AC | 0.031 s | 692 KB | 11322241 |
| [1268_number_theory.go](1268_number_theory.go) | Go 1.14 x64 | number_theory | O(L log log L + I + T + Σᵤ kᵢ·ωᵢ·log Nᵢ) | AC | 0.015 s | 2420 KB | 11322242 |
| [1268_number_theory.java](1268_number_theory.java) | Java 1.8 | number_theory | O(L log log L + I + T + Σᵤ kᵢ·ωᵢ·log Nᵢ) | AC | 0.109 s | 2928 KB | 11322243 |
| [1268_number_theory.py](1268_number_theory.py) | Python 3.12 x64 | number_theory | O(L log log L + I + T + Σᵤ kᵢ·ωᵢ·log Nᵢ) | AC | 0.156 s | 4400 KB | 11322244 |
| [1268_number_theory.rs](1268_number_theory.rs) | Rust 1.75 x64 | number_theory | O(L log log L + I + T + Σᵤ kᵢ·ωᵢ·log Nᵢ) | AC | 0.031 s | 1420 KB | 11322245 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|----|----|----|-----|------|----|----|---|
| [1268_number_theory_optimized.py](1268_number_theory_optimized.py) \* | Python 3.12 x64 | number_theory | O(L log log L + I + T + Σᵤ kᵢ·ωᵢ·log Nᵢ) | AC | 0.125 s | 2368 KB | 11322010 |
| [1268_number_theory_optimized.rs](1268_number_theory_optimized.rs) | Rust 1.75 x64 | number_theory | O(L log log L + I + T + Σᵤ kᵢ·ωᵢ·log Nᵢ) | AC | 0.031 s | 312 KB | 11322011 |
| [1268_number_theory_optimized.go](1268_number_theory_optimized.go) \* | Go 1.14 x64 | number_theory | O(L log log L + I + T + Σᵤ kᵢ·ωᵢ·log Nᵢ) | AC | 0.031 s | 1004 KB | 11322012 |
| [1268_number_theory_optimized.cpp](1268_number_theory_optimized.cpp) | G++ 13.2 x64 | number_theory | O(L log log L + I + T + Σᵤ kᵢ·ωᵢ·log Nᵢ) | AC | 0.015 s | 196 KB | 11326994 |
| [1268_number_theory_optimized.java](1268_number_theory_optimized.java) | Java 1.8 | number_theory | O(L log log L + I + T + Σᵤ kᵢ·ωᵢ·log Nᵢ) | AC | 0.078 s | 920 KB | 11322014 |
| [1268_number_theory_parsing_optimized.py](1268_number_theory_parsing_optimized.py) | Python 3.12 x64 | number_theory, parsing | O(L log log L + I + T + Σᵤ kᵢ·ωᵢ·log Nᵢ) | AC | 0.109 s | 1884 KB | 11331092 |

\* 旧Python未过必需排名比较。
