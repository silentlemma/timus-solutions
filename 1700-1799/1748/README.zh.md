# 1748. 最复杂的数

[Timus 1748](https://acm.timus.ru/problem.aspx?space=1&num=1748) · 难度 268 · number_theory

原题作者 Petr Lezhankin，出自 2009 年 8 月彼得罗扎沃茨克夏季集训的乌法国立航空技术大学专场。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

一个数的复杂度是它的约数个数。对每个给定的 n，求 1 到 n 中最复杂的数（有多个时取最小的）及其复杂度。

时间限制：1.0 秒。内存限制：64 MB。

## 输入

t（1 ≤ t ≤ 100），然后是 t 个数 n（1 ≤ n ≤ 10¹⁸）。

## 输出

对每个 n 输出该数及其约数个数。

## 评测方式

精确比较 2T 个词元，每个查询按顺序给出所选数及约数个数。忽略空白，但整数写法、词元数量须一致；无误差容限，平局须最小数，不能任选。

## 样例

### 样例 1

输入：

```
6
2
15
50
500
5000
50000
```

输出：

```
2 2
12 6
48 10
360 24
2520 48
45360 100
```

## 解法

p₁^a₁ · p₂^a₂ · … 的约数个数为 (a₁ + 1)(a₂ + 1)…，只取决于指数。把最大的指数放在最小的素数上，得到具有这些指数的最小的数，
所以答案总是形如 2^a · 3^b · 5^c · …，在连续素数上满足 a ≥ b ≥ c ≥ …。10¹⁸ 以内这样的数只有几万个，
正指数最多用前 15 个素数，即至 47。其积 614889782588491410≤10¹⁸，再乘下个素数 53 得 32589158477190044730>10¹⁸。源码数组包含 53，但乘法边界检查不会允许它。

通过对指数的搜索把它们全部列出、排序，再从小到大扫描并记录当前最优：只有约数严格更多时才替换最优，
这样相同时保留较小者。每个询问就是二分查找不超过 n 的最后一个数。列表中有 K = 32 749 个数，复杂度 `O(K log K + t log K)`。

简单版保留 K 个候选、排序值及前缀最优数据，空间 O(K)。C++/Go 逐个读取查询并输出；Java/Python/Rust 另保留 O(T) 查询或输出。C++/Go/Java/Rust 递归含根至多 16 个活动帧；基础 Python 用显式待处理栈，大小至多 K。排序临时空间不超过 O(K)。物理输入 I 字节时，全读 Python/Rust 另需 O(I)，峰值 O(I+K+T)。固定库缓冲、对象及分配器开销另计。n≤10¹⁸ 下按固定宽整数计时，先用除法检查再乘。枚举候选的约数数目最多 103680，紧凑版 32 位计数足够，数值需 64 位；Python 仍用任意精度整数。

紧凑版仅保留前沿、T 个查询、有界递归及需要时 O(T) 输出，算法空间 O(R+T)，全读 Python/Rust 为 O(I+R+T)。R 为枚举期间前沿最大大小，不只是最终长度。C++/Go/Rust 用有类型记录向量，Java 分别用 long/int 数组，Python 用两个整数对象列表。扩容与移动临时需 O(R)。C++ 固定预留 100 查询数组，Java 用固定 4096 字节输入缓冲；紧凑 Go 仍用 fmt 扫描和打印。O(CR+T log R) 包含插入移动，C 仍统计被拒候选。下列成对测量只是历史观察，并非普遍加速保证。

当 n = 100 时答案是 60 = 2² · 3 · 5，有 3 · 2 · 2 = 12 个约数。

注意事项：

- 在接近 10¹⁸ 时相乘可能溢出 64 位，应在相乘前用除法检查边界；
- 相同时较小的数胜出：2 和 3 都有两个约数。

直接约数计数筛独立检查至 50000 的每个上界。核对所有当前固定/生成输入及期望词元，每份保留源码通过完整用例集；大数参考答案用精确有界指数枚举。这是本地正确性证据，与 Accepted 时间分开。

## 优化解法

只在最大查询界限内枚举非递增素数指数。按数值维护非支配前沿，约数数目严格递增。若前驱的约数不少，新候选无用；否则删除随后约数不更多的记录。所有可能最优答案均保留，平局保留较小数。查询二分紧凑前沿，不保存并排序全部候选及独立前缀最佳数组。

C 是生成的指数候选数，R 是最大前沿大小，T 是询问数；插入可能移动 R 项。

- `1748_number_theory_optimized.cpp`: 0.015 s / 168 KB; 基础版 `1748_number_theory.cpp`: 0.015 s / 1904 KB; 相对基础版的变化: 时间 -0.0%, 内存 -91.2%.
- `1748_number_theory_optimized.go`: 0.031 s / 1136 KB; 基础版 `1748_number_theory.go`: 0.031 s / 5404 KB; 相对基础版的变化: 时间 -0.0%, 内存 -79.0%.
- `1748_number_theory_optimized.java`: 0.109 s / 488 KB; 基础版 `1748_number_theory.java`: 0.187 s / 8084 KB; 相对基础版的变化: 时间 -41.7%, 内存 -94.0%.
- `1748_number_theory_optimized.py`: 0.093 s / 536 KB; 基础版 `1748_number_theory.py`: 0.187 s / 6476 KB; 相对基础版的变化: 时间 -50.3%, 内存 -91.7%.
- `1748_number_theory_optimized.rs`: 0.031 s / 224 KB; 基础版 `1748_number_theory.rs`: 0.031 s / 1368 KB; 相对基础版的变化: 时间 -0.0%, 内存 -83.6%.

## 语言说明

采用统一[标准](../../RATING_CRITERIA.md)：所有语言适用指标前十或前 15%，内存低于 1024 KB 仅看时间，精确编译器有 1–10 对手时用参考比较代替名次。排除外部低于 0.015 s 的时间，取相对与一刻度限较大者。没有其他语言必须第一或空样本自动准入的规则。

当前缓存 C++ 有 71 个对手：基础时间 1/72 达标、内存 67/72 未达，紧凑 168 KB 仅时间 1/72 达标。Java 有 19 个对手，基础时间 12/20 与内存 19/20 未达，紧凑 488 KB 仅时间 4/20 达标。CPython 有六名精确对手，并非全部 11 名当前 Python/PyPy。第三 #11125478（0.125 s/6360 KB）给出时间限 0.14375 s，需要比内存时限为 7314 KB；基础 0.187 s/6476 KB 时间未达，紧凑 0.093 s/536 KB 仅时间达标。

Go 当前无对手，但同语言全版本回退有一名 Go 1.3，两版时间与内存均 2/2 达标。Rust 同样回退一名 Rust 1.45，基础两项 1/2 达标，紧凑 224 KB 仅时间 1/2 达标。是数值比较，无需空样本定性复核。简单源码继续作教学版，五份有区别的紧凑版均保留；所有表格编号及时间/内存配对不变。

## 解答

简单表包含优先教学源码和保留的 Accepted 替代实现。各语言族的优先基础版见语言说明。

### 简单版本

| 解法 | 语言 | 方法 | 复杂度 | 结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1748_number_theory.cpp](1748_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(K log K + t log K) | AC | 0.015 s | 1904 KB | 11308921 |
| [1748_number_theory.go](1748_number_theory.go) | Go 1.14 x64 | number_theory | O(K log K + t log K) | AC | 0.031 s | 5404 KB | 11289533 |
| [1748_number_theory.java](1748_number_theory.java) | Java 1.8 | number_theory | O(K log K + t log K) | AC | 0.187 s | 8084 KB | 11289536 |
| [1748_number_theory.py](1748_number_theory.py) | Python 3.12 x64 | number_theory | O(K log K + t log K) | AC | 0.187 s | 6476 KB | 11308922 |
| [1748_number_theory.rs](1748_number_theory.rs) | Rust 1.75 x64 | number_theory | O(K log K + t log K) | AC | 0.031 s | 1368 KB | 11289537 |

### 优化版本

| 解法 | 语言 | 方法 | 复杂度 | 结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1748_number_theory_optimized.cpp](1748_number_theory_optimized.cpp) | G++ 13.2 x64 | number_theory | O(CR+T log R) | AC | 0.015 s | 168 KB | 11309275 |
| [1748_number_theory_optimized.go](1748_number_theory_optimized.go) | Go 1.14 x64 | number_theory | O(CR+T log R) | AC | 0.031 s | 1136 KB | 11309278 |
| [1748_number_theory_optimized.java](1748_number_theory_optimized.java) | Java 1.8 | number_theory | O(CR+T log R) | AC | 0.109 s | 488 KB | 11309276 |
| [1748_number_theory_optimized.py](1748_number_theory_optimized.py) | Python 3.12 x64 | number_theory | O(CR+T log R) | AC | 0.093 s | 536 KB | 11309274 |
| [1748_number_theory_optimized.rs](1748_number_theory_optimized.rs) | Rust 1.75 x64 | number_theory | O(CR+T log R) | AC | 0.031 s | 224 KB | 11309279 |
