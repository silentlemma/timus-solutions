# 1893. 按排号判断座位类型

[Timus 1893](https://acm.timus.ru/problem.aspx?space=1&num=1893) · 难度 60 · implementation

原题作者 Denis Dublennykh，出自 NEERC 2011 东部分区赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

根据排号和字母判断一个有效座位的位置。不同排号使用不同布局：

| 排号 | 按顺序排列的座位字母 | 过道位置 |
| --- | --- | --- |
| 1–2 | A B C D | A/B 之间及 C/D 之间 |
| 3–20 | A B C D E F | B/C 之间及 D/E 之间 |
| 21–65 | A B C D E F G H J K | C/D 之间及 G/H 之间 |

每排的第一个和最后一个座位靠窗。过道两侧的座位靠过道。若座位靠窗，
输出 `window`；否则若靠过道，输出 `aisle`；其余输出 `neither`。
靠窗的分类优先。

时间限制为 1 秒，内存限制为 64 MB。

## 输入

一个座位编号：先是排号，紧接着一个大写字母，例如 `3C`。
排号在 1 到 65 之间，字母保证在该排有效。经济舱各排省略字母 I。

## 输出

输出 `window`、`aisle` 或 `neither` 中的一个单词。

## 评测方式

输出按记号逐一比较。

## 样例

### 样例 1

输入：

```
4D
```

输出：

```
aisle
```

### 样例 2

输入：

```
18F
```

输出：

```
window
```

### 样例 3

输入：

```
42J
```

输出：

```
neither
```

## 解法

行号是最后一个字符之前的数字，座位是最后一个字母。飞机有三种排布，每种排布决定
哪些座位靠窗、哪些靠过道：

| 排 | `window` | `aisle` | `neither` |
| --- | --- | --- | --- |
| 1–2 | A D | B C | 无 |
| 3–20 | A F | B C D E | 无 |
| 21–65 | A K | C D G H | B E F J |

在第 1–2 排，A 和 D 既靠窗又靠过道；靠窗优先，所以它们是 `window`。`O(1)`。

注意事项：

- 排布在第 2 排和第 20 排之后改变；
- 第 21–65 排没有座位 I。

分类本身用 O(1) 时间和 O(1) 辅助空间：排号、字母和固定查找串不增长。规范有效编号最多三个字符，解析也为常数。若 L 表示全部输入字节，两份 Python 与 Rust 完整读取，用 O(L) 时间和 O(L) 文本/字节存储。C++/Go/Scanner Java 保留一个座位记号及库缓冲，连缓冲的保守总界为 O(L)，分类数据仍 O(1)。scanf C++ 和逐字节 Java 仅需标量状态。这区分固定题目范围与输入读取/存储。

## 优化解法

三种优化均保留布局及靠窗优先。Python 读完整字节输入，从前缀解析排号，直接比较末尾单字节切片，不解码。正常退出解释器，保留易读文本版。自身 Accepted #11302157（CPython 3.12）为 0.078 s / 436 KB，基础 #11291157 为 0.109 s / 468 KB。这是未变代码的配对观测，不是新提交或跨平台保证；统一标准决定准入，没有独立语言目标。

C++ 用 scanf("%d%c") 和 puts 替代 iostream/string；按格式字母紧接数字。优化 #11303647 为 0.015 s / 120 KB，基础 #11291153 为 0.031 s / 348 KB。Java 用逐字节累积排号和下一字母替代 Scanner/string：#11303785 为 0.109 s / 380 KB，基础 #11291159 为 0.156 s / 1580 KB。每对取自一次 Accepted；时钟步长和负载不证明永久因果加速。没有提前退出技巧或表生成器。

基础 Go/Rust 已覆盖快速要求，不复制相同优化文件。独立简单 C++/Java/Python 保留作教学，虽当前时间未达快速阈值。

## 各语言说明

所有语言用[统一标准](../../RATING_CRITERIA.md)：本方严格低于 1024 KB 仅比时间，否则两项。先排除其他作者低于 0.015 s 的记录，再计数；相同成绩并列。精确版本 1–10 小组用指定参考及较大的相对/时钟容差，替代普通名次。没有单独第一名、独立语言目标或 30% 改进豁免。这是保存的完整快照，不是新实时查询，不设 ID/日期门槛。

C++ 排除 57 条低于 0.015 s 后有 194 当前对手，紧凑时间 1/195 通过，基础 141/195 未过。两者均不足 1024 KB，内存名次不决定准入。Java 有 199 对手，紧凑时间 26/200 不超过 ceil(0.15·200)=30，380 KB 故只比时间。基础 0.156 s / 1580 KB 保留教学，不声称快速通过。

Python 当前族有 90 条（61 CPython 3.12、29 PyPy 3.10），紧凑时间 1/91 通过，基础 52/91 未过。两者内存均低于 1024 KB；紧凑内存 30/91 只是描述，不要求它满足时间准入。Go 五条精确，第三 #10183271 为 0.031 s / 1016 KB，允许 0.046 s / 1168.40 KB；本方 0.031 s / 1104 KB 必须比较两项且通过。Rust 两条精确取第二 #11198684，0.046 s / 92 KB，允许 0.062 s，本方 0.046 s / 228 KB 仅比时间通过。没有编译器回退或定性例外。不向独立教学行添加星号，源字节及 Accepted 指标/ID 配对不变。

独立验证从座位/过道图推导答案，不复制代码的字母集合，覆盖全部 566 个有效座位。最外位置即使邻近过道也优先靠窗。经济舱省 I，B/E/F/J 为 neither。LF、CRLF、末尾无换行以及全部现有测试均用此判定检查。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1893_implementation.cpp](1893_implementation.cpp) | G++ 13.2 x64 | implementation | O(1) classification time/space; O(L) total upper bound | AC | 0.031 s | 348 KB | 11291153 |
| [1893_implementation.go](1893_implementation.go) | Go 1.14 x64 | implementation | O(1) classification time/space; O(L) total upper bound | AC | 0.031 s | 1104 KB | 11291155 |
| [1893_implementation.java](1893_implementation.java) | Java 1.8 | implementation | O(1) classification time/space; O(L) total upper bound | AC | 0.156 s | 1580 KB | 11291159 |
| [1893_implementation.py](1893_implementation.py) | Python 3.12 x64 | implementation | O(1) classification time/space; O(L) total upper bound | AC | 0.109 s | 468 KB | 11291157 |
| [1893_implementation.rs](1893_implementation.rs) | Rust 1.75 x64 | implementation | O(1) classification time/space; O(L) total upper bound | AC | 0.046 s | 228 KB | 11291163 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1893_implementation_optimized.cpp](1893_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(1) classification time/space; O(L) read upper bound | AC | 0.015 s | 120 KB | 11303647 |
| [1893_implementation_optimized.java](1893_implementation_optimized.java) | Java 1.8 | implementation | O(1) classification time/space; O(L) read upper bound | AC | 0.109 s | 380 KB | 11303785 |
| [1893_implementation_optimized.py](1893_implementation_optimized.py) | Python 3.12 x64 | implementation | O(1) classification time/space; O(L) total upper bound | AC | 0.078 s | 436 KB | 11302157 |
