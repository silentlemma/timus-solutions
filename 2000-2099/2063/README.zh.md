# 2063. 看不见也能找到同色

[Timus 2063](https://acm.timus.ru/problem.aspx?space=1&num=2063) · 难度 432 · constructive

原题作者 Alexey Danilyuk，出自 2015 年乌拉尔地区团体程序设计竞赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

一排有 n 个黑色或白色的球，排列未知。询问 `? v u`：若位置 v 是黑球、位置 u 是白球，就交换这两个球，否则什么也不做；程序不会得知结果。在任意次询问之后，程序给出一次断言 `! v u`：此时两个位置上的球颜色相同。

一个测试包含若干局游戏，第 i 局 n = i + 1。除第一个测试外，每个测试都有 99 局（n = 2, …, 100），至少要赢 80 局；测试事先固定，不会针对程序调整。第一个测试就是样例，只检查格式。每个测试最多输出 500 000 行。时间限制 1 秒，内存限制 64 MB。

## 输入

先给出游戏数 m（首个测试外均为99），然后给出初始排列。首个测试明文展示，其他测试编码。禁止尝试解码这些排列；读取原始字节是允许但非必需的。这些程序读取并哈希每个字节，不解释排列。

## 输出

m 局游戏的描述：每局若干行 `? v u`，最后一行 `! v u`，其中 1 ≤ v, u ≤ n 且 v ≠ u。

## 评测方式

检查器模拟每一局。99 局时至少 80 个断言必须正确；样例只检查格式。

## 样例

### 样例 1

输入：

```
2
10
011
```

输出：

```
? 1 2
! 1 2
? 3 1
? 2 3
! 1 3
```

## 解法

在看不见的情况下给球排序。对相邻位置的询问 `? i i+1` 会把白球移到黑球左边，所以冒泡排序的询问——对从 n − 1 到 1 的每个终点 end，依次询问 (1, 2), (2, 3), …, (end, end + 1)——无论初始如何都会把所有白球排到所有黑球之前。每局需要 n (n − 1) / 2 次询问，n = 2, …, 100 合计 166 650 次询问，加上 99 次断言共输出 166 749 行，在限制之内。

此时这一排是若干白球后接若干黑球。相邻两个位置 (j, j + 1) 只有在唯一的颜色分界处才不同；若整排同色，则根本没有分界。因此对任意固定的排列，随机均匀地选一对相邻位置作断言，失败概率至多 1 / (n − 1)。若 99 局中的选择相互独立且均匀，失败次数的期望至多为 1/1 + 1/2 + … + 1/99 ≈ 5.2，而失败 20 次或以上的概率至多约为 2.6·10⁻⁹。

一个陷阱是总断言 (1, 2)：测试 gen9 中每排只有首位是白球，因此会每局都输。总断言 (n − 1, n) 同样无法通过测试 gen10。程序使用 splitmix64 生成器改变所选位置对，以整个输入的 FNV-1a 哈希作为种子，编码的排列从不解码。对于固定输入，结果是确定的。由输入导出种子并不能保证选择独立且均匀，因此上述概率界只适用于理想的随机模型，并非这些程序的保证。

测试 01 虽然只检查格式，命令仍须恰好是 `?` 或 `!`；必须拒绝无效命令 `?!`。

自编例子只展示格式：第一局10经交换变为01，声明(1,2)错误。第二局011→110→101，位置1、3均为黑球，非相邻声明正确。这个两局演示仅要求格式。

## 优化解法

`2063_constructive_sorting.py`. Python 也提供带填充的 Batcher 奇偶归并网络，与两种冒泡版并存。省略右端为虚拟黑填充的比较，真实前缀仍精确排序。完整原始输入 FNV 哈希及相同 splitmix64 相邻声明不变，固定输入上的结果相同；不声称独立随机或逐局必胜。读 4096 字节块，输出 bytearray 达 4096 阈值刷新，不保存每个大小的冒泡查询表。I 输入字节、各局 nᵢ<=100 下工作 O(I+Σ nᵢ log² nᵢ)，辅助空间 O(B+log n_max)，B=4096；这些界保证十进制宽度有界。保留旧冒泡源代码与各自指标。

精确源代码 CPython 3.12 Accepted #11326665：0.14 s / 1008 KB。2026-11-20 保存的当前语言族编译器组比较：时间排名 1/46，内存排名 6/46。低于 1024 KB，严格收录只看时间。

- `2063_constructive_sorting.py`: 0.14 s / 1008 KB; 保留的教学基础版 `2063_constructive.py` (Python 3.12 x64): 0.125 s / 8008 KB; 时间变化 +12.0%; 内存变化 -87.4%.

`2063_constructive_sorting.java`. Java 也新增带填充的 Batcher 奇偶归并网络，保留易读与紧凑冒泡版本。省略右端落在虚拟黑色填充的比较，真实前缀仍完全排序。保留每个原始字节的 FNV 种子及相同无符号 splitmix64 相邻声明，固定输入上的结果与原冒泡策略相同。概率限制仍在，并非逐局必胜保证。输入按 1024 字节分块哈希，命令通过 16384 字节缓冲流式输出。时间 O(I+Σ nᵢ log² nᵢ)，辅助空间 O(log n_max) 递归加固定缓冲；下标<=100 的十进制宽度有界。保留冒泡文件与指标。

精确源代码 Java 1.8 Accepted #11326597：0.109 s / 604 KB。2026-11-20 保存的当前 Java 比较：时间排名 1/25，内存排名 1/25。内存低于 1024 KB，严格收录只看时间。

- `2063_constructive_sorting.java`: 0.109 s / 604 KB; 保留的教学基础版 `2063_constructive.java`: 0.14 s / 9992 KB; 时间变化 -22.1%; 内存变化 -94.0%.

`2063_constructive_sorting.cpp`. C++ 将原 Batcher 网络的命令流写入固定 16 KiB 输出缓冲。输入按 16 KiB 分块读取，每个原始字节更新相同的 FNV-1a 种子，仅解析开头的游戏数。同一原始输入下，splitmix64、比较器次序和相邻对声明完全相同。不再保留完整输入和增长的输出文本；不改变以输入为种子的概率策略，也不声称独立随机性。I 个输入字节、各局大小 nᵢ 时，时间 O(I+Σ nᵢ log² nᵢ)，辅助空间 O(log n_max) 递归加固定缓冲，输出直接流式写出。保留冒泡教学版本。 本题下标至多为 100，因此每条比较器命令的十进制位数有固定上限。

精确源代码 Accepted #11326647：0.015 s / 124 KB。2026-11-20 保存的当前 C/C++ 编译器组：时间排名 1/56，内存排名 1/56。

`2063_constructive_optimized.java`. 保留原概率策略及由输入确定的种子。流式对全部 I 字节做同样 FNV-1a 更新，只解析开头游戏数，不解码布局。Splitmix64 和完整冒泡比较交换网络不变，因此相同输入字节产生与旧版相同的相邻对断言。排序后至多一个异色相邻边界，但断言仍可能失败，并非每局确定成功。99局评测要求至少80次成功。尺寸2..100 共166650次询问加99次断言，低于500000行。时间 O(I+Σ nᵢ²)，空间为 O(1) 固定输入输出缓冲，不复制全部输入或构造增长答案。

与 `2063_constructive.java` 相比：时间 0.14 s → 0.156 s；内存 9 992 KB → 580 KB。

`2063_constructive_optimized.py`. 保留原冒泡命令网络、对每个原始输入字节的相同 FNV-1a 哈希及每局同一 splitmix64 声明。以 4096 字节块哈希，只解析局数，不解码编码排列。仅存一局相邻查询的字节串，用有界缓冲流式输出，不存全部命令列表。m 局输出工作 O(m³ log(m+2))、哈希 O(I)、空间 O(B+m log(m+2))。查询/声明序列及固定输入胜负不变，保留确定性种子的限制，不声称独立随机。

与 `2063_constructive.py` 相比：时间 0.125 s → 0.187 s；内存 8008 KB → 2 776 KB。

C++、Go、Rust 用 [Batcher 奇偶归并排序网络](https://doi.org/10.1145/1468075.1468121) 代替冒泡比较。补虚拟黑球到下一个二次幂，省略右端在虚拟区的比较。所有比较均从较小下标指向较大下标，任何实值与右侧黑色填充比较都不改变填充，因此真实前缀与完整网络一样排序。递归归并奇数、偶数子序列，再比较交错的相邻对，每局 O(n log² n) 条命令而非 O(n²)。保留基于全部原始输入字节的 FNV 种子与每局一次 splitmix64 声明选择。两种网络得到相同排序结果与声明，故固定输入上的胜负完全不变；输入哈希仍不意味着独立随机性。Go 分块哈希输入，以固定输出缓冲格式化命令，不逐命令分配字符串；C++ 按上述方式流式输出同一网络；Rust 仍保存较小的命令文本。保留冒泡基础版，Java、Python 现有下述独立紧凑版本。

通过评测的 Rust 1.75 x64 版本耗时 0.046 秒，基础版为 0.031 秒，内存为 1 124 KB，基础版为 3208 KB。

保留现有 Java、Python 基础文件供教学，下述独立新版本各有自身 Accepted 行，不建立相同副本。

## 各语言说明

2026-11-18 的比较是无 ID／日期截断的历史快照。当前收录及标记遵循统一[评级规则](../../RATING_CRITERIA.md)：所有语言前十或前15%，内存>=1024 KB 时查两项，低于1024 KB 只查时间。精确编译器对手1–10个时，以第 min(3,count) 个参考替代名次比较；允许15%，时间至少容许一个显示计时刻度，两种时间上限取较大值而非相加。外部提交低于0.015秒先排除，仅我方时间按0.015秒下限比较。优先当前编译器，无对手时明确回退到同语言历史版本。不再以其他语言必须第一或30%改善作为收录路线。保留教学文件及各自成对 Accepted 指标。

`2063_constructive_optimized.java`：在该可比样本中，时间名次 13/25，内存名次 1/25。

`2063_constructive_optimized.py`：在该可比样本中，时间名次 3/46，内存名次 22/46。

I 是全部输入字节，n_i 为各局大小，Q_b=Σ n_i²，Q_s=Σ n_i log² n_i。原题 n_i<=100，每个下标最多三位，一条命令的文本长度有常数界。所有基础文件全程序时间 O(I+Q_b)，不只是单局 O(n²) 次询问。基础 C++、Java、Python、Rust 保留输入和全部输出，辅助空间 O(I+Q_b)；Python 还保存各大小的查询字符串及输出列表引用。基础 Go 保留输入／分词结果，但固定缓冲流式输出，空间 O(I)。Rust sorting 保留输入和全部网络命令，含递归的时间／空间 O(I+Q_s)。Go sorting 输入输出均流式，时间 O(I+Q_s)，递归 O(log n_max) 加固定缓冲。上文流式 C++／Java／Python 界已计入哈希和输出。紧凑 Java 冒泡描述中 I 为输入长度；紧凑 Python 中 B 是固定4096字节块，log(m+2) 界还容许变化的十进制宽度。

当前保存的 C++／Java／Python 覆盖使用 sorting 文件；Java sorting604 KB、Python sorting1008 KB 仅查时间并通过。紧凑 Java 冒泡580 KB 时间13/25失败；紧凑 PyPy2776 KB 时间3/46但内存22/46失败。Go 无当前编译器对手，回退到一个 Go1.3 结果，使用普通时间名次；两文件均低于1024 KB 且通过。Rust 即使回退仍无合格对手；未修改的简单文件对 C++ sorting 有源码绑定定性批准，而非数值名次。删除简单 Java／Python 标记，因为它们仅供教学而非优化目标。保留 Rust sorting 的未知标记及紧凑 Java／Python 的已知失败标记。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [2063_constructive.cpp](2063_constructive.cpp) | G++ 13.2 x64 | constructive | O(I+Q_b) time; O(I+Q_b) space | AC | 0.046 s | 3084 KB | 11325591 |
| [2063_constructive.go](2063_constructive.go) | Go 1.14 x64 | constructive | O(I+Q_b) time; O(I) space | AC | 0.046 s | 980 KB | 11294278 |
| [2063_constructive.java](2063_constructive.java) | Java 1.8 | constructive | O(I+Q_b) time; O(I+Q_b) space | AC | 0.14 s | 9992 KB | 11325570 |
| [2063_constructive.py](2063_constructive.py) | Python 3.12 x64 | constructive | O(I+Q_b) time; O(I+Q_b) space | AC | 0.125 s | 8008 KB | 11294295 |
| [2063_constructive.rs](2063_constructive.rs) | Rust 1.75 x64 | constructive | O(I+Q_b) time; O(I+Q_b) space | AC | 0.031 s | 3208 KB | 11325615 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [2063_constructive_sorting.cpp](2063_constructive_sorting.cpp) | G++ 13.2 x64 | constructive, sorting | O(I+Σ nᵢ log² nᵢ) time; O(log n_max) space | AC | 0.015 s | 124 KB | 11326647 |
| [2063_constructive_sorting.rs](2063_constructive_sorting.rs) \* | Rust 1.75 x64 | constructive, sorting | O(I+Q_s) time; O(I+Q_s) space | AC | 0.046 s | 1124 KB | 11315037 |
| [2063_constructive_sorting.go](2063_constructive_sorting.go) | Go 1.14 x64 | constructive, sorting | O(I+Q_s) time; O(log n_max) space | AC | 0.031 s | 300 KB | 11315319 |
| [2063_constructive_sorting.java](2063_constructive_sorting.java) | Java 1.8 | constructive, sorting | O(I+Σ nᵢ log² nᵢ) time; O(log n_max) space | AC | 0.109 s | 604 KB | 11326597 |
| [2063_constructive_optimized.java](2063_constructive_optimized.java) \* | Java 1.8 | constructive | O(I+Q_b) time; O(1) space | AC | 0.156 s | 580 KB | 11325124 |
| [2063_constructive_sorting.py](2063_constructive_sorting.py) | Python 3.12 x64 | constructive, sorting | O(I+Σ nᵢ log² nᵢ) time; O(B+log n_max) space | AC | 0.14 s | 1008 KB | 11326665 |
| [2063_constructive_optimized.py](2063_constructive_optimized.py) \* | PyPy 3.10 x64 | constructive | O(I+m³ log(m+2)) time; O(B+m log(m+2)) space | AC | 0.187 s | 2776 KB | 11325494 |

\* Accepted。紧凑 Java／Python 未达到适用数值门槛；Rust sorting 因回退后仍无对手，数值名次未知，不因此增删标记。未修改的简单 Rust 通过相对 C++ sorting 的明确算法审查覆盖该语言，不赋予数值名次。简单教学文件不是优化目标。
