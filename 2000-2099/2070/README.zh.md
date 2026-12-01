# 2070. 因数个数为质数的质数幂

[Timus 2070](https://acm.timus.ru/problem.aspx?space=1&num=2070) · 难度 235 · number_theory

原题作者 Alexey Danilyuk，出自 2015 年乌拉尔地区团体程序设计竞赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

一个人认为整数是质数时有趣，另一个人认为整数的正因数个数是质数时有趣。若两人看法一致（都认为有趣或都认为无趣），这个数就令人满意。统计 [L; R] 中令人满意的整数个数。时间限制 2 秒，内存限制 64 MB。

## 输入

L 和 R（2 ≤ L ≤ R ≤ 10¹²）。

## 输出

[L; R] 中令人满意的整数个数。

## 评测方式

本地 exact 比较先对完整实际输出和预期输出调用 rstrip() 去除末尾空白，再精确比较。开头及内部空白仍有意义；不解析整数，也不忽略前导零。

## 样例

### 样例 1

输入：

```
8 18
```

输出：

```
9
```

### 样例 2

输入：

```
25 25
```

输出：

```
0
```

### 样例 3

输入：

```
60 150
```

输出：

```
88
```

## 解法

质数有 2 个因数，而 2 是质数，所以每个质数两人都认为有趣。合数只要因数个数不是质数就令人满意。对 x = p₁^a₁ · … · pₛ^aₛ，因数个数为 (a₁ + 1) · … · (aₛ + 1)，乘积是质数只可能在只有一个因子时。所以不满意的数恰好是质数的幂 p^k，其中 k ≥ 2 且 k + 1 为质数，答案是 R − L + 1 减去它们在 [L; R] 中的个数。

由于 k ≥ 2 时 p^k ≤ 10¹²，这样的 p 都不超过 10⁶。筛出 10⁶ 以内的质数，对每个满足 p² ≤ R 的质数 p，依次枚举 p²、p³、… 直到 R，统计不小于 L 且指数加一为质数的那些。大于 10⁴ 的质数只有平方一项，所以枚举很短；主要耗时在筛法，O(N log log N)，N = 10⁶。

前面的幂枚举描述基础 C++、Go、Java、Rust。基础 Python 一次计素数平方：筛数组切片 [isqrt(L-1)+1, isqrt(R)] 的长度减合数标记之和；再对不超过带余量立方根界的素数，从 p^3 开始枚举高次幂，仅保留指数加一为素数者。立方有四个因数，不计入排除数。切片副本和完整筛仍用 O(N) 字节，是同一补集证明的另一实现。

对有界整数采用单位代价算术。基础固定筛 N=10^6，时间 O(N log log N)。C++ 标记位压缩为 O(N) 位；Go、Java、Rust、Python 为 O(N) 字节，包括 Python 临时切片。令 I 为输入文本长度，两种 Rust 还保留 O(I) 文本，Python 输入行至多 I 字节；对应界包含这部分。

自编例1的8..18仅排除9=3^2、16=2^4，剩9。例2只有25=5^2，答案0。例3排除64=2^6、81=3^4、121=11^2，91个数减3得到88。

## 优化解法

`2070_number_theory_optimized.java`. 保留素数幂补集证明。奇数 byte 筛至 M=floor(sqrt(R)) 计素数平方；更高偶次幂只需基数至 floor(sqrt(M))，且指数加一为素数。整数根修正和除法界检查保留边界及溢出安全。byte 标记较位压缩占空间，但标记扫描更简单；逐字节整数输入与直接十进制输出去除通用解析。保守 O(M log log M+sqrt(M) log R) 时间、O(M) 字节。商值素数计数 DP 和全部教学源码另行保留。

精确 Java1.8 #11327837 为0.109秒／892 KB，保存的时间2/53符合统一规则，低于1024 KB不查内存；该行没有星号。单独商值 DP Java #11308164 为0.125秒／492 KB，时间15/53不满足前十或 ceil(15%×53)=8，保留的是这一行原有星号。基础 Java #11309223 为0.140秒／2584 KB，时间16/53、内存17/53，不覆盖当前目标。保留各次配对指标和教学源码；一个显示刻度不能隔离加速原因。

- `2070_number_theory_optimized.java`: 0.109 s / 892 KB; 保留教学版 `2070_number_theory.java` (Java 1.8): 0.14 s / 2584 KB.

将素数平方与其他合格偶次幂分开。用以不同整数商为状态的素数计数 DP，计算所需平方根以内的素数个数。只有更高次幂需要显式筛，其素数底数不超过四次根。按基础数论证明统计合格指数，用前缀计数相减得到区间答案。整数修正根值，避免浮点边界错误。

M=floor(sqrt(R))，F=1000 为高次幂固定筛上限，P 为不超过 F 的素数数目。每个 prime_count 保存两个 floor(sqrt(M))+1 大小数组，两次调用顺序执行。DP 空间 O(sqrt(M)+F) 个单元；Rust 文本／Python 输入行计入后为 O(sqrt(M)+F+I)。完整保守时间 O(M^(3/4)+F log log F+P log R+I)。按 M^(1/4) 分割素数，前 O(M^(1/4)) 项各处理 O(sqrt(M)) 状态，剩余大状态工作由 sum M/p^2=O(M^(3/4)) 控制；小状态倒序更新保留前一层。没有长度 M 的 DP 数组。平方用两次素数计数之差，高偶次幂从四次方开始乘 p^2。计数和指数很小，幂及区间答案用64位整数。

- `2070_number_theory_dp.cpp`: 0.015 s / 172 KB; 基础版 `2070_number_theory.cpp`: 0.015 s / 284 KB; 相对基础版的变化: 时间 -0.0%, 内存 -39.4%.
- `2070_number_theory_dp.go`: 0.031 s / 1116 KB; 基础版 `2070_number_theory.go`: 0.031 s / 2136 KB; 相对基础版的变化: 时间 -0.0%, 内存 -47.8%.
- `2070_number_theory_dp.java`: 0.125 s / 492 KB; 基础版 `2070_number_theory.java`: 0.140 s / 2584 KB; 相对基础版的变化: 时间 -10.7%, 内存 -81.0%.
- `2070_number_theory_dp.py`: 0.093 s / 940 KB; 基础版 `2070_number_theory.py`: 0.109 s / 2772 KB; 相对基础版的变化: 时间 -14.7%, 内存 -66.1%.
- `2070_number_theory_dp.rs`: 0.046 s / 228 KB; 基础版 `2070_number_theory.rs`: 0.046 s / 1200 KB; 相对基础版的变化: 时间 -0.0%, 内存 -81.0%.

## 语言说明

当前收录及标记遵循统一[评级规则](../../RATING_CRITERIA.md)：所有语言所需指标均前十或前15%。低于1024 KB 仅查时间，否则查两项。精确编译器对手1–10个时，用 min(3,count) 参考替代名次，允许15%，时间至少容许一个显示刻度；上限取较大而非相加。外部提交低于0.015秒先排除，再计数／选择编译器和比较内存；仅我方时间按0.015秒下限比较。优先当前编译器，无对手时明确记录同语言历史回退。不再要求其他语言第一，也不按30%改善收录。

以下2026年11月1–2日名次明确为历史记录；斜杠分隔时间／内存名次或对手数，不是名次分母。旧 Java 覆盖及空 Rust 组不能证明当前通过。

- C++: 优先教学基础版 `2070_number_theory.cpp`; 覆盖实现 `2070_number_theory.cpp`; 时间/内存名次 1/1, 其他作者记录 76/76.

- Go: 优先教学基础版 `2070_number_theory.go`; 覆盖实现 `2070_number_theory.go`; 时间/内存名次 1/1, 其他作者记录 1/1.

- Java: 优先教学基础版 `2070_number_theory.java`; 覆盖实现 `2070_number_theory.java`; 时间/内存名次 1/1, 其他作者记录 3/3.

- Python/PyPy: 优先教学基础版 `2070_number_theory.py`; 覆盖实现 `2070_number_theory.py`; 时间/内存名次 1/1, 其他作者记录 13/13.

- Rust: 优先教学基础版 `2070_number_theory.rs`; 覆盖实现 `2070_number_theory.rs`; 时间/内存名次 1/1, 其他作者记录 0/0.

当前覆盖：基础 C++284 KB、DP172 KB时间1/77通过。一个精确 Go1.14 #10947887（0.062秒／10876 KB）给出上限0.078秒／12507.40 KB；基础0.031秒／2136 KB和DP0.031秒／1116 KB两项均须检查且通过。Java由892 KB #11327837覆盖，DP492 KB仍是上述已知时间失败。基础 Python2772 KB两项1/20、2/20通过，DP940 KB仅时间1/20通过。Rust没有精确1.75对手，只有一个历史1.58对手，明确回退同语言历史版本，按普通名次1/2比较。基础0.046秒／1200 KB两项通过，DP0.046秒／228 KB仅查时间通过。不能对另一版本应用精确编译器小样本覆盖，历史空组不证明第一。合格基础不复制。

## 解答

简单表包含优先教学源码和保留的 Accepted 替代实现。各语言族的优先基础版见语言说明。

### 简单版本

| 解法 | 语言 | 方法 | 复杂度 | 结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [2070_number_theory.cpp](2070_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(N log log N+I) time; O(N) bits | AC | 0.015 s | 284 KB | 11309222 |
| [2070_number_theory.go](2070_number_theory.go) | Go 1.14 x64 | number_theory | O(N log log N+I) time; O(N) bytes | AC | 0.031 s | 2136 KB | 11294446 |
| [2070_number_theory.java](2070_number_theory.java) | Java 1.8 | number_theory | O(N log log N+I) time; O(N) bytes | AC | 0.140 s | 2584 KB | 11309223 |
| [2070_number_theory.py](2070_number_theory.py) | Python 3.12 x64 | number_theory | O(N log log N+I) time; O(N+I) space | AC | 0.109 s | 2772 KB | 11309224 |
| [2070_number_theory.rs](2070_number_theory.rs) | Rust 1.75 x64 | number_theory | O(N log log N+I) time; O(N+I) space | AC | 0.046 s | 1200 KB | 11309225 |

### 优化版本

| 解法 | 语言 | 方法 | 复杂度 | 结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [2070_number_theory_dp.cpp](2070_number_theory_dp.cpp) | G++ 13.2 x64 | number_theory, dp | O(M^(3/4)+F log log F+P log R+I) time; O(sqrt(M)+F) space | AC | 0.015 s | 172 KB | 11308159 |
| [2070_number_theory_dp.go](2070_number_theory_dp.go) | Go 1.14 x64 | number_theory, dp | O(M^(3/4)+F log log F+P log R+I) time; O(sqrt(M)+F) space | AC | 0.031 s | 1116 KB | 11308162 |
| [2070_number_theory_dp.java](2070_number_theory_dp.java) \* | Java 1.8 | number_theory, dp | O(M^(3/4)+F log log F+P log R+I) time; O(sqrt(M)+F) space | AC | 0.125 s | 492 KB | 11308164 |
| [2070_number_theory_dp.py](2070_number_theory_dp.py) | Python 3.12 x64 | number_theory, dp | O(M^(3/4)+F log log F+P log R+I) time; O(sqrt(M)+F+I) space | AC | 0.093 s | 940 KB | 11308156 |
| [2070_number_theory_dp.rs](2070_number_theory_dp.rs) | Rust 1.75 x64 | number_theory, dp | O(M^(3/4)+F log log F+P log R+I) time; O(sqrt(M)+F+I) space | AC | 0.046 s | 228 KB | 11308166 |
| [2070_number_theory_optimized.java](2070_number_theory_optimized.java) | Java 1.8 | number_theory | O(M log log M+sqrt(M) log R) time; O(M) bytes | AC | 0.109 s | 892 KB | 11327837 |

\* Accepted；该 Java 商值 DP 未达统一目标：时间15/53超过前十和前15%上限8。492 KB低于1024 KB不查内存。独立892 KB Java筛版本通过；保留此替代实现，仍可优化。
