# 1204. 模两个素数之积的幂等元

[Timus 1204](https://acm.timus.ru/problem.aspx?space=1&num=1204) · 难度 230 · number_theory

原题作者 Pavel Atnashev，出自 2002 年 3 月乌拉尔国立大学团体赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

若 `x·x ≡ x (mod n)`，则称 `x` 是模 `n` 的幂等元。对最多 1000 个 `n < 10⁹`，
每个都是两个不同素数 `p` 与 `q` 之积，按升序列出 `0` 到 `n − 1` 之间的所有幂等元。

时间限制：1 秒。内存限制：64 MB。

## 输入

首行为整数 k，1 ≤ k ≤ 1000。接下来 k 行各给 n < 10⁹，保证为两个不同素数的乘积。

## 输出

每个测试一行，按升序输出它的幂等元。

## 评测方式

按词元比较输出，多余空白不影响结果。

## 样例

### 样例 1

输入：

```
3
14
65
143
```

输出：

```
0 1 7 8
0 1 26 40
0 1 66 78
```

## 解法

`x(x − 1) ≡ 0 (mod pq)` 意味着 `p` 和 `q` 各自整除 `x` 或 `x − 1`，即模每个
素数时 `x` 为 0 或 1。由中国剩余定理恰好得到四个幂等元：0、1、模 `p` 余 1 且模
`q` 余 0 的数，以及模 `p` 余 0 且模 `q` 余 1 的数。第三个是
`x = q·(q⁻¹ mod p)`，逆元用扩展欧几里得算法求出；第四个是 `n + 1 − x`，因为二者
之和模两个素数都余 1。

为了分解 `n`，用筛法预先求出不超过 `√10⁹ < 31623` 的素数逐个试除；较小的因子必在
其中。每个测试最多约 3400 次除法。

令 R = 31623、P = π(R)、N 为最大模数。固定机器字模型下，试除版时间 O(R log log R + k(π(√N) + log N))，包含一次筛法、试除及扩展欧几里得。筛和素数空间 O(R + P)。基础 Java 保留 O(k log N) 输出字符；基础 Python/Rust 还保留输入和已解析查询，对 I 字节输入另加 O(I + k log N)。优化 Java 预留最大批次的固定输出数组；流式 C++/Go/优化 Rust 不保留全部答案。以上计入预处理并区分输入输出与分解状态。

`1204_number_theory_trees.py` 先检查 S = 25 个不超过 100 的素数，其余分成 t 个 B = 64 的块。令 L 为总乘积位长，h = 1 + ceil(log₂ t)，b ≤ 30 为模数位长。构建包括筛法、叶乘积和内部乘法；若 u、v 位乘法成本为 M(u,v)，乘积工作是这些操作的 M 之和。每查询至多 S 次小试除、h 次大操作数至多 L 位的 GCD、B 次叶试除及 b 位模逆。O(log P) 只计 GCD 次数，并非位时间。采用普通乘除和初等欧几里得的保守模型时，乘积成本 O(L²h)，每查询 O(h(Lb + b³) + (S+B)b²)。这是该算术模型的界，不声称 CPython 内核或紧界。各层保存乘积共 O(Lh) 位，另有 O(P) 素数引用、O(kb) 答案字符及算术工作区；筛峰值仍 O(R)。

注意事项：

- 两个非平凡幂等元要按升序输出，哪一个更小都有可能；
- 只需用试除法找出较小的因子；较大的因子可达 `5·10⁸`，直接取 `n / p` 即可；
- `p` 可以小到 2。

答案已在三类共 3000 个生成的乘积上与另一份独立解答比对。

## 优化解法

`1204_number_theory_optimized.rs`. 保留 n=pq 试分解及扩展欧几里得/CRT 构造四个幂等根。筛只标奇合数，素数存 u16 而非 i64。逐个处理查询和输出，不留全量输入/输出缓冲。R=31623、Q 查询下时间 O(R log log R+Q(pi(R)+log N))、空间 O(R+pi(R))；输入保证不同素因子使逆元存在。0,1,min(x,y),max(x,y) 顺序不变。

与 `1204_number_theory.rs` 相比：时间 0.015 s → 0.015 s；内存 268 KB → 92 KB。

CRT 重构不变。Java 用基本类型素数数组、整数试除及有界 ASCII 输出，代替装箱对象和逐答案字符串。Python 使用素数乘积树：一次 GCD 检查整个块，再把非平凡因子向更小的块分流；叶子用普通试除完成。所有除数均精确验证，不依赖概率分解。必须计入乘积树构造和大整数 GCD、乘法的代价，不能把大数运算视为常数时间。

- `1204_number_theory_optimized.java`: 0.109 s / 484 KB; 基础版 `1204_number_theory.java`: 0.171 s / 1088 KB; 相对基础版的变化: 时间 -36.3%, 内存 -55.5%.
- `1204_number_theory_trees.py`: 0.093 s / 1084 KB; 基础版 `1204_number_theory.py`: 0.312 s / 1016 KB; 相对基础版的变化: 时间 -70.2%, 内存 +6.7%.

## 语言说明

采用统一[排名标准](../../RATING_CRITERIA.md)及精确源码缓存。C++、Go、两份 Java、两份 Python 通过。低于 1024 KB 只计时间；Go、基础 Java、Python 树至少 1024 KB，需两项。Go、Python 使用适用的精确编译器参照比较并允许一个时间刻度，无独立第一名或 30% 改进规则。Rust 所有版本无对手，两份均无数值排名。保存的优化 Rust 模型辅助复核和人工批次异常裁定是独立定性评价，并非逐文件独立证明或仅因省内存准入。候选/参照字节不变；输入契约修订后最终审计需复查条件绑定。教学版与 Accepted 指标对保留。

## 解答

已按当前文档中的约束和检查规则，逐项对照 `1204_number_theory.cpp` 重新验证 `1204_number_theory_optimized.rs` 的既有定性批准。两份 Accepted 源码的哈希均未变，候选与参考均通过仓库当前测试。更新后的题意绑定保存在私有复核记录中。这是该源码的定性证据，不赋予数值名次，也不批准所有不同实现。

简单表包含优先教学源码和保留的 Accepted 替代实现。各语言族的优先基础版见语言说明。

### 简单版本

| 解法 | 语言 | 方法 | 复杂度 | 结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1204_number_theory.cpp](1204_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(R log log R + k(π(√N) + log N)) | AC | 0.031 s | 228 KB | 11283581 |
| [1204_number_theory.go](1204_number_theory.go) | Go 1.14 x64 | number_theory | O(R log log R + k(π(√N) + log N)) | AC | 0.031 s | 1320 KB | 11283582 |
| [1204_number_theory.java](1204_number_theory.java) | Java 1.8 | number_theory | O(R log log R + k(π(√N) + log N)) | AC | 0.171 s | 1088 KB | 11283585 |
| [1204_number_theory.py](1204_number_theory.py) | Python 3.12 x64 | number_theory | O(R log log R + k(π(√N) + log N)) | AC | 0.312 s | 1016 KB | 11283583 |
| [1204_number_theory.rs](1204_number_theory.rs) | Rust 1.75 x64 | number_theory | O(R log log R + k(π(√N) + log N)) | AC | 0.015 s | 268 KB | 11283586 |

### 优化版本

| 解法 | 语言 | 方法 | 复杂度 | 结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1204_number_theory_optimized.java](1204_number_theory_optimized.java) | Java 1.8 | number_theory | O(R log log R + k(π(√N) + log N)) | AC | 0.109 s | 484 KB | 11309381 |
| [1204_number_theory_trees.py](1204_number_theory_trees.py) | Python 3.12 x64 | number_theory, trees | O(R log log R + build + k·query); see bit bounds | AC | 0.093 s | 1084 KB | 11309380 |
| [1204_number_theory_optimized.rs](1204_number_theory_optimized.rs) \* | Rust 1.75 x64 | number_theory | O(R log log R + k(π(√N) + log N)) | AC | 0.015 s | 92 KB | 11325500 |

\* Rust 数值排名未知时保留历史标记，不证明未过门槛。保存的定性评价独立，修订后的条件绑定需复查。
