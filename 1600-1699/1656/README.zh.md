# 1656. 远方王国的军队

[Timus 1656](https://acm.timus.ru/problem.aspx?space=1&num=1656) · 难度 206 · constructive

原题作者 Vladimir Yakovlev（创意来自 Magaz Asanov），出自 NEERC 2008 东部分区四分之一决赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

把 n² 名给定身高的士兵排成 n × n 的方阵，使每一行、每一列最高的人站在中间，从中间到两端身高都不增加。

时间限制：1秒。内存限制：64MB。

## 输入

首行奇整数n，3≤n≤9。随后n²行各一个170至200的整数身高，允许相同值。

## 输出

方阵，n 行，每行 n 个身高。任何合法排列都被接受。

## 评测方式

仓库使用`judging: checker`：接受与输入多重集完全一致且满足行列不等式的任意布局。检查器把输出拆成恰好n²个仅数字的整数词元，按行优先分组，不强制实际换行。int转换接受前导零，但数字检查拒绝正负号及小数点。空、额外、缺失或改动身高均失败。可有相等值，镜像位置不必相等：每侧分别随距该行/列中心增大不增加。参考输出参数未使用。展示一个合法布局，原发布样例保留为09。

## 样例

### 样例 1

输入：

```
3
178
170
177
171
176
172
175
173
174
```

输出：

```
173 177 172
176 178 175
171 174 170
```

## 解法

按格子到中心行和中心列距离的二元组（较小者，较大者）给格子排序，把最高的士兵分给排名最靠前的格子。
在距中心为 a 的一行中，距离为 b 的格子排名在 b < a 时为 (b, a)，之后为 (a, b)：无论哪种情况排名都随 b
增大而增大，所以在中间两侧身高都向外不增加。列由对称性同理。排名相同的格子互为镜像，不会位于同一条线的
同一侧。`O(n² log n)`；Go 的稳定排序：`O(n² log² n)`。

易错点：

- “向两端不增加”允许身高相等（测试 02）；
- 合法排列很多，所以检查器验证规则和身高集合。

以多重集相等及每个行列外向射线的全部可比格对独立检查，不复用分配顺序。两份Python构造及实际checker均测试小身高多重集穷举和随机输入，覆盖全部允许边长。

## 优化解法

C++ `1656_constructive_optimized.cpp`与Java `1656_constructive_optimized.java`计数H=31种身高，直接枚举教学版相同的字典序(near,far)距离键，不是曼哈顿层。每键填符号镜像，near≠far时再填转置偏移；跳过零偏移重复符号与相等偏移转置，每格恰填一次。同键格不在同一行/列同一外向射线的不同距离，故键内可任意分配高度。高度指针总计下降至多H次，时间O(n²+H)。C++固定int counts[31]和grid[9][9]，n=3也有448元素字节，不含标量/stdio。Java为counts[31]及实际n×n int网格，加对象头/I/O/输出StringBuilder。

仅Python `1656_constructive_optimized.py`用曼哈顿层r=|row-mid|+|column-mid|。向外一步增大r，故每层消费递减身高区间也正确。层大小：r=0为1；1≤r≤mid为4r；之后4(n−r)。前缀偏移分割n²身高。保留n²字节身高bytearray、H整数计数和n偏移，逐行打印无完整网格；输入每行一身高。时间O(n²+H)、空间O(n²+H+n)记录/字节，不要求与C++/Java网格相同。

Rust `1656_constructive_sorting.rs`也用(near,far)，但每个O(n²)键扫描全部n²格，时间O(n⁴+H)，不同于C++/Java直接填。固定31个u8计数及81个u8网格，共112元素字节，另有20数字字节及C I/O。频数≤81、身高≤200适合u8。n≤9时至多15键、1215格测试。保留简单比较排序。原Rust指标对仍为0.031秒/220KB→0.001秒/44KB。

新Go `1656_constructive_parsing_optimized.go`仍稳定排序坐标，仅专用int解析/输出，不改曼哈顿顺序或渐近算法。与教学fmt输入不同，fastScan经ioutil.ReadAll保留完整原始输入。#11328887为0.015秒/980KB，对教学#11288581的0.031秒/1152KB。实质注释和教学版均保留。

- `1656_constructive_optimized.cpp`: 0.001 s / 108 KB; 基础版 `1656_constructive.cpp`: 0.001 s / 180 KB; 相对基础版的变化: 时间 -0.0%, 内存 -40.0%.
- `1656_constructive_optimized.java`: 0.078 s / 472 KB; 基础版 `1656_constructive.java`: 0.156 s / 4188 KB; 相对基础版的变化: 时间 -50.0%, 内存 -88.7%.
- `1656_constructive_optimized.py`: 0.109 s / 268 KB; 基础版 `1656_constructive.py`: 0.046 s / 436 KB; 相对基础版的变化: 时间 +137.0%, 内存 -38.5%.

## 语言说明

当前覆盖遵循统一[排名规则](../../RATING_CRITERIA.md)：严格低于1024KB只比时间、精确编译器小样本参考及计时刻度，无单独第一名或提升30%准入；空对手不证明名次。表中原Accepted低于0.015秒的值保留，审计把我方时间下限置0.015并排除更快对手。以下快照是历史政策/测量，不是当前决定。

当前覆盖：C++教学`1656_constructive.cpp`（计数替代也达标）；Go `1656_constructive_parsing_optimized.go`；Java `1656_constructive_optimized.java`；教学CPython `1656_constructive.py`；教学Rust `1656_constructive.rs`（计数替代亦达标）。未过指标的教学Go/Java为正确清晰保留，无需相同快速副本。Go唯一精确对手#10218734为0.015秒/976KB；教学0.031秒/1152KB符合一刻度时间但超1122.40KB内存；新版0.015秒/980KB低于1024，仅比时间并通过。

CPython七个精确对手，第三#11125724为0.046秒/1088KB，时间上限0.062秒；教学#11308832为0.046秒/436KB，只比时间达标。保留的PyPy #11309461为0.109秒/268KB，有十一精确对手，按普通名次，时间12/19不在前十或前15%，原星号保留，不作当前Python覆盖。其显示时间慢于CPython基础而内存低；解释器不同，不是控制的算法速度比较。Rust无合格当前版对手，但同语言版本回退后有一个Rust 1.58，使用普通名次，非同版本小样本或空样本准入。十份源码、注释及Accepted/编译器/时间/内存对不变。

### 历史快照：2026年11月1–2日

以下保留旧报告及指标。当时报告用C++两项前十/前15%、其他族第一名，并把空样本称形式覆盖。这些规则和当时覆盖来源已过时，请用上面的当前映射。

- C++: 优先教学基础版 `1656_constructive.cpp`; 覆盖实现 `1656_constructive.cpp`; 时间/内存名次 1/1, 其他作者记录 48/48.

- Go: 优先教学基础版 `1656_constructive.go`; 覆盖实现 `1656_constructive.go`; 时间/内存名次 1/1, 其他作者记录 0/0.

- Java: 优先教学基础版 `1656_constructive.java`; 覆盖实现 `1656_constructive_optimized.java`; 时间/内存名次 1/1, 其他作者记录 2/2.

- Python/PyPy: 优先教学基础版 `1656_constructive.py`; 覆盖实现 `1656_constructive_optimized.py`; 时间/内存名次 9/2, 其他作者记录 13/13.

- Rust: 优先教学基础版 `1656_constructive.rs`; 覆盖实现 `1656_constructive.rs`; 时间/内存名次 1/1, 其他作者记录 0/0.

## 解答

简单表包含优先教学源码和保留的 Accepted 替代实现。各语言族的优先基础版见语言说明。

### 简单版本

| 解法 | 语言 | 方法 | 复杂度 | 结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1656_constructive.cpp](1656_constructive.cpp) | G++ 13.2 x64 | constructive | O(n² log n) | AC | 0.001 s | 180 KB | 11308831 |
| [1656_constructive.go](1656_constructive.go) | Go 1.14 x64 | constructive | O(n² log² n) | AC | 0.031 s | 1152 KB | 11288581 |
| [1656_constructive.java](1656_constructive.java) | Java 1.8 | constructive | O(n² log n) | AC | 0.156 s | 4188 KB | 11288583 |
| [1656_constructive.py](1656_constructive.py) | Python 3.12 x64 | constructive | O(n² log n) | AC | 0.046 s | 436 KB | 11308832 |
| [1656_constructive.rs](1656_constructive.rs) | Rust 1.75 x64 | constructive | O(n² log n) | AC | 0.031 s | 220 KB | 11308833 |

### 优化版本

| 解法 | 语言 | 方法 | 复杂度 | 结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1656_constructive_optimized.cpp](1656_constructive_optimized.cpp) | G++ 13.2 x64 | constructive | O(N^2+H) | AC | 0.001 s | 108 KB | 11308068 |
| [1656_constructive_optimized.java](1656_constructive_optimized.java) | Java 1.8 | constructive | O(N^2+H) | AC | 0.078 s | 472 KB | 11308073 |
| [1656_constructive_optimized.py](1656_constructive_optimized.py) \* | PyPy 3.10 x64 | constructive | O(N^2+H) time, O(N^2+H+N) compact bytes/counts; H31 | AC | 0.109 s | 268 KB | 11309461 |
| [1656_constructive_sorting.rs](1656_constructive_sorting.rs) | Rust 1.75 x64 | constructive, sorting | O(n⁴+H) time; O(n²+H) space | AC | 0.001 s | 44 KB | 11325532 |
| [1656_constructive_parsing_optimized.go](1656_constructive_parsing_optimized.go) | Go 1.14 x64 | constructive, parsing | O(n² log² n) | AC | 0.015 s | 980 KB | 11328887 |

\* Accepted；尚未达到 [RATING_CRITERIA.md](../../RATING_CRITERIA.md) 中的排名目标，可继续优化。
