# 1385. 有趣的数

[Timus 1385](https://acm.timus.ru/problem.aspx?space=1&num=1385) · 难度 247 · math

原题作者 Alexander Ipatov，出自 2005 年 8 月彼得罗扎沃茨克夏季集训。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

一个没有前导零的 2N 位数，如果它既能被前 N 位组成的数整除，又能被后 N 位
组成的数整除，就称为有趣的数。求 2N 位有趣数的个数，1 ≤ N ≤ 10 000。

时间限制：1 秒。内存限制：64 MB。

## 输入

数 N。

## 输出

个数。

## 评测方式

比较一个整数词元。五份新增源码各有13个仓库测试、67次额外目标执行，含 N=1,2,3,4,4300,4301,9999,10000。仅 Python 另对 N=1..10000 全部执行。小规模计数在 N≤3 用原始整除定义核对，N=4 显式枚举倍数。不可称作每种语言各执行10000次。

## 样例

### 样例 1

输入:

```
1
```

输出:

```
14
```

这十四个数是 11、12、15、22、24、33、36、44、48、55、66、77、88 和 99。

## 解法

写作 `A*M+B`，其中 `M=10^N`、`M/10≤A<M`、`0≤B<M`。后半段允许前导零，
但作为除数必须非零。A 整除整体意味着 `B=k*A`，`1≤k≤9`。再由
`k*A | A*M+B` 得 `k | M`。每个合法 k 对应 `A=M/10..M/k−1`，共
`M/k−M/10` 种；不同 k 的方案不相交，直接相加。

教学 Go、Java、Python 用标准大整数直接算 M，枚举 k=1..9 并精确除法。存储
`O(N)` 个十进制位，算术和十进制转换的保守界为 `O(N²)`。Python 关闭默认整数
十进制转换位数限制，否则合法大 N 会失败。结果不能装入普通固定宽度整数。
旧公式源码全部保留；C++、Rust 标准库没有对应的大整数类型，采用已证明的闭式。

## 优化解法

`1385_math_optimized.go`. 保留用 10^min(N,3) 推导整除系数，再流式输出零后缀。Go1.14 syscall.Read/Write 及固定256字节缓冲替代 os.File 初始化和旧4096字节缓冲，重试 EINTR、部分写并处理零字节 EOF。无答案表或任意精度分配。O(N) 输出时间、O(1) 额外空间。精确 Accepted 用280KB，比短公式基线1116KB少74.9%；保留简单公式及大整数教学源。

与 `1385_math.go` 相比：时间 0.031 s → 0.015 s；内存 1116 KB → 280 KB。

`1385_math_optimized.rs`. 保留已证明的整除计数：对整除10^N 的 d=1..9 求 Σ(10^N/d-10^(N-1))，但仅用10^min(N,3) 算系数。N=3 起可用 d 稳定为1,2,4,5,8，得到14、155 或1575，再按需直接写 N-3 个零字节。这些值由小除数循环推导，不是存储答案。优化 Rust 直接输出零后缀；保留的简单 Rust 使用 `"0".repeat(n - SHORT)` 创建后缀字符串，空间 O(N)。输出 N+1 位，时间 O(N)，额外状态 O(1) 加有界输入输出，无大整数或 N 长缓冲。 Rust 版本通过 C 运行库读写，不保留解码后的输入 String，也不构造格式化的输出 String。保留简单版本及其 Accepted。

与 `1385_math.rs` 相比：时间 0.015 s → 0.015 s；内存 224 KB → 56 KB。

在 k=1..9 中，能整除 `10^N` 的数只能含质因子2和5。N=1 时是1,2,5，
贡献9+4+1=14；N=2 时是1,2,4,5，贡献90+40+15+10=155。N≥3 时集合固定为
1,2,4,5,8。提出 `10^(N−3)`，得到
`(1000−100)+(500−100)+(250−100)+(200−100)+(125−100)=1575`。
输出 `1575` 再接 N−3 个零即可。这些常量由整除计数推导，不是特定输入答案表。
答案有 N+1 位，输出时间 `O(N)`。旧公式构造完整答案串，空间 `O(N)`；新 C++/Java
按有界块输出零，相对 N 只需 `O(1)` 辅助空间。

下列历史成对测量比较保留的 Python 公式与直接大整数教学版：内存减少 35.5%，时间同为 0.078 s。新 Java 运行比大整数基础慢但更省内存。这些观察不构成改善准入规则；当前准入见下文。

- `1385_math.py`: 0.078 s / 392 KB; 基础 `1385_math_number_theory.py`: 0.078 s / 608 KB; 相对变化: 时间 -0.0%, 内存 -35.5%.
- `1385_math_optimized.cpp`: 0.015 s / 120 KB; 基础 `1385_math.cpp`: 0.015 s / 372 KB; 相对变化: 时间 -0.0%, 内存 -67.7%.
- `1385_math_optimized.java`: 0.093 s / 432 KB; 基础 `1385_math_number_theory.java`: 0.078 s / 1388 KB; 相对变化: 时间 +19.2%, 内存 -68.9%.

## 各语言说明

适用统一[标准](../../RATING_CRITERIA.md)，没有单独第一名或改善 30% 准入。仅严格小于 1024 KB 不比较内存，恰好 1024 KB 须两项。排除快于 0.015 s 的对手，仅自己的时间取下限。C++ 基础/优化时间 1/40 通过。Go 在同语言旧编译器回退中有三个合格对手，所有所列版本均通过；优化小于 1024 KB，时间 1/4 通过。这是数值通过，不是空样本或内存改善准入。优化 Java 时间 2/29 通过，两份保留基础内存 11/29、12/29 不通过。Python 有八个相同 CPython 对手，第三参考给出 0.093 s 限额，两份 0.078 s 且小于 1024 KB 的源代码均通过。

Rust 没有合格对手记录，数值排名仍未知，优化行保留星号。现有绑定源代码的模型辅助批次审查适用于 `1385_math_optimized.rs`；记录范围是批次异常裁定，不是独立个别手动证明。候选、C++ 参考及绑定题意均未改变；保留已有批准，并非重新批准。保留有意义的简单版与所有成对测量。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1385_math.cpp](1385_math.cpp) | G++ 13.2 x64 | math | O(N) output time; O(N) string space | AC | 0.015 s | 372 KB | 11285827 |
| [1385_math_number_theory.go](1385_math_number_theory.go) | Go 1.14 x64 | math, number_theory | O(N^2) conservative arithmetic/conversion; O(N) digits | AC | 0.031 s | 1428 KB | 11308776 |
| [1385_math_number_theory.java](1385_math_number_theory.java) | Java 1.8 | math, number_theory | O(N^2) conservative arithmetic/conversion; O(N) digits | AC | 0.078 s | 1388 KB | 11308767 |
| [1385_math_number_theory.py](1385_math_number_theory.py) | Python 3.12 x64 | math, number_theory | O(N^2) conservative arithmetic/conversion; O(N) digits | AC | 0.078 s | 608 KB | 11308764 |
| [1385_math.rs](1385_math.rs) | Rust 1.75 x64 | math | O(N) output time; O(N) string space | AC | 0.015 s | 224 KB | 11285843 |

### 其他 Accepted 实现

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1385_math.go](1385_math.go) | Go 1.14 x64 | math | O(N) output time; O(N) string space | AC | 0.031 s | 1116 KB | 11285831 |
| [1385_math.java](1385_math.java) | Java 1.8 | math | O(N) output time; O(N) string space | AC | 0.109 s | 1648 KB | 11285839 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1385_math.py](1385_math.py) | Python 3.12 x64 | math | O(N) output time; O(N) string space | AC | 0.078 s | 392 KB | 11285836 |
| [1385_math_optimized.cpp](1385_math_optimized.cpp) | G++ 13.2 x64 | math | O(N) output time; O(1) auxiliary space | AC | 0.015 s | 120 KB | 11308752 |
| [1385_math_optimized.java](1385_math_optimized.java) | Java 1.8 | math | O(N) output time; O(1) auxiliary space | AC | 0.093 s | 432 KB | 11308759 |
| [1385_math_optimized.go](1385_math_optimized.go) | Go 1.14 x64 | math | O(N) time; O(1) space | AC | 0.015 s | 280 KB | 11328274 |
| [1385_math_optimized.rs](1385_math_optimized.rs) \* | Rust 1.75 x64 | math | O(N) | AC | 0.015 s | 56 KB | 11325098 |

\* Accepted；无合格对手，数值排名未知。已有绑定定性审查适用于优化 Rust，不声明数值名次。
