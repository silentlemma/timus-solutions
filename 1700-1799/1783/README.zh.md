# 1783. 核军备竞赛

[Timus 1783](https://acm.timus.ru/problem.aspx?space=1&num=1783) · 难度 473 · simulation

原题作者 Pavel Atnashev，出自第十五届乌拉尔国立大学公开团体程序设计锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

一个国家计划在第 i 个月末恰好拥有 aᵢ 枚弹头。其对手从零开始，在第 i 个月初得知计划 aᵢ、…、aᵢ₊ₘ₋₁ 后，
选择最小的整数变化量 xᵢ，使得在接下来 m 个月中每月都把库存改变 xᵢ 时，每个月末都不低于计划。只执行本月的变化；下个月重新选择。输出 x₁、…、xₙ。

时间限制：0.5 秒。内存限制：64 MB。

## 输入

n 和 m（1 ≤ n ≤ 10000，1 ≤ m ≤ 50），然后是 a₁、…、aₙ₊ₘ₋₁（0 ≤ aᵢ ≤ 10⁵）。

## 输出

按月份顺序输出恰好 n 个带符号整数命令 x₁..xₙ，以空格分隔。负值表示销毁，只真正执行当前月。

## 评测方式

精确词元比较：要求唯一的 n 个最小整数命令序列，不是任意可行计划。忽略空白；允许标准负数写法，前导零、显式加号、分数、错误值和多余/缺少词元与期望不同则拒绝，无数值容差。

## 样例

### 样例 1

输入：

```
5 3
4 0 9 0 0 1 0
```

输出：

```
4 3 2 -2 -2
```

## 解法

月 i 实际库存 s，假定恒定命令 x 须满足全部 t = 1..m 的 s+t·x≥aᵢ₊ₜ₋₁，每项要求 x≥ceil((aᵢ₊ₜ₋₁−s)/t)。最大值既可行又唯一最小。仅真正更新 s←s+x，下月重算，不执行旧假设的 m 次。

delta≥0用(delta+t−1)/t；负数时 C++/Go 向零截断已是 ceil，不能盲用正数公式。Java −floorDiv(s−target,t)，Python −((s−target)//t)，Rust −(s−target).div_euclid(t)，t为正，均不靠浮点。

实际库存归纳保持0..100000：x≥aᵢ−s使 s+x≥0；每个ceil候选≤非负可行上界100000−s，故 s+x≤100000。命令/delta在−100000..100000；此界仅针对实际月库存，不针对全部假定未来库存。时间O(nm)，至多500000候选计算。C++/Go基础保留 n+m−1计划并流式输出，O(n+m)计划加固定缓冲；Java/Python/Rust还保留O(n)输出，完整文本/词元另加O(I)物理输入。Python还有词元/整数列表，Rust答案字符串/拼接，Java输入/输出StringBuilder；基础均非仅O(m)空间。

自编例命令4,3,2,−2,−2，实际库存4,7,9,7,5，末尾负ceil正确向上。独立单调搜索最小可行x并证明x−1不可行，不复用ceil公式。测试含最大n/m、m=1、负半数、末端前瞻、零/平台/尖峰与最大有符号输出宽度。

## 优化解法

三个紧凑源码只保留m窗口。先读m目标，执行月i后仅仍需下月输出时替换最旧槽并移头，共读m+n−1目标。C++/Go用回绕索引，Rust先plan[first..]再plan[..first]保持时间顺序。时间O(nm)，计划O(m)加有界I/O，不保留完整输入/答案。

C++以t=1初始化best，t≥2仅delta>best·t才除。best为整数时等价ceil(delta/t)>best，含负数。|best|≤100000,t≤50故|best·t|≤5000000容signed 32-bit integers，正数分子≤100049。Go计算所有ceil。C++输入/输出各16KiB，Go各8192字节，写有符号数及分隔前预留8；模≤100000需6位加可选负号与分隔，总≤8。Rust输入4096、输出8192、20位模临时区，处理部分原生写入与Windows二进制模式。流式输出≤8n字节。

仅格式化的Accepted基础修订Java#11327472/C++#11327473/Python#11327474/Rust#11327475各保留自己表中成对指标，不归因加速。紧凑C++#11326998为0.015s/104KB，旧#11315303为0.031s/88KB，独立历史对、旧内存更低；当前教学C++#11327473为0.031s/264KB。Go紧凑#11315305为0.031s/300KB对基础0.031s/1384KB；Rust紧凑#11329204为0.015s/72KB对基础#11327475为0.031s/828KB。全部简单源码保留。

## 各语言说明

统一[标准](../../RATING_CRITERIA.md)：前十或前15%，低于1024KB仅时间，1–10精确编译器对手用稀疏参考，时间取相对/一刻度较大限，排除低于0.015s外部时间。无独立第一名或30%改进目标。

缓存C++42，264KB基础时间25/43不达，104KB紧凑仅时间1/43达；教学基础不作快速覆盖。Java15，2388KB基础时间7/16内存4/16两项达。CPython两份精确，第二#11125404(0.203s/2516KB)限0.23345s/2893.40KB，基础0.187s/2584KB两项达，非简单家庭前十。Rust一精确#11251266(0.015s/928KB)，一显示刻度限0.031s：828KB基础0.031s与72KB紧凑0.015s均仅时间达。

Go全语言回退后无外部提交。未变紧凑源码对精确Accepted紧凑C++逐份复核有符号ceil、环、受界工作/库存/缓冲写入；是定性准入，不虚构名次或数值失败。旧模型复核逐字保留于新个人复核下，删除旧星及多余脚注；简单Go保留自己的Accepted与O(n+m)计划存储。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1783_simulation.cpp](1783_simulation.cpp) | G++ 13.2 x64 | simulation | O(n m) | AC | 0.031 s | 264 KB | 11327473 |
| [1783_simulation.go](1783_simulation.go) | Go 1.14 x64 | simulation | O(n m) | AC | 0.031 s | 1384 KB | 11289783 |
| [1783_simulation.java](1783_simulation.java) | Java 1.8 | simulation | O(n m) | AC | 0.14 s | 2388 KB | 11327472 |
| [1783_simulation.py](1783_simulation.py) | Python 3.12 x64 | simulation | O(n m) | AC | 0.187 s | 2584 KB | 11327474 |
| [1783_simulation.rs](1783_simulation.rs) | Rust 1.75 x64 | simulation | O(n m) | AC | 0.031 s | 828 KB | 11327475 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1783_simulation_optimized.cpp](1783_simulation_optimized.cpp) | G++ 13.2 x64 | simulation | O(n·m) | AC | 0.015 s | 104 KB | 11326998 |
| [1783_simulation_optimized.go](1783_simulation_optimized.go) | Go 1.14 x64 | simulation | O(n·m) | AC | 0.031 s | 300 KB | 11315305 |
| [1783_implementation_parsing_optimized.rs](1783_implementation_parsing_optimized.rs) | Rust 1.75 x64 | implementation, parsing | O(nm) time; O(m) space + bounded I/O buffers | AC | 0.015 s | 72 KB | 11329204 |
