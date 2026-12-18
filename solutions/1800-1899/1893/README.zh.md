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

三个优化版保留相同布局和窗口优先规则。Python 读取完整输入字节，解析行号前缀，比较末尾单字节切片而不解码，正常退出解释器。保留易读文本版本；这些是输入输出差异，不保证可移植的性能收益。

C++ 用 scanf("%d%c") 和 puts 代替 iostream 与字符串解析；输入保证座位字母紧跟数字。Java 用逐字节累积行号和读取紧随字母代替 Scanner 与字符串解析。不使用提前退出技巧或表生成器。

基础 Go/Rust 已覆盖快速要求，不复制相同优化文件。独立简单 C++/Java/Python 保留作教学，虽当前时间未达快速阈值。

记录对比：C++：时间和内存均更低; Java：时间和内存均更低; Python：时间和内存均更低. 这些来自评测的成对测量，不保证跨平台加速。

## 各语言说明

所有语言用[统一标准](../../RATING_CRITERIA.md)：本方严格低于 1024 KB 仅比时间，否则两项。先排除其他作者低于 0.015 s 的记录，再计数；相同成绩并列。精确版本 1–10 小组用指定参考及较大的相对/时钟容差，替代普通名次。这是保存的完整快照，不是新实时查询，不设 ID/日期门槛。

优化 C++ 与 Java 符合公共标准。其内存低于豁免阈值，只比较时间。独立易读基础版保留用于教学；无需使这些独立教学版本也达到速度目标。

Python、Go、Rust 均有符合公共标准的版本。基础 Go 和 Rust 同时承担两种角色；独立易读 Python 与达标字节版本并存。同编译器小群体按公共规则比较参考结果。Go 须比较时间和内存；Rust 与 Python 低于免比内存阈值。

可以从座位和过道示意图推导独立分类，而不复制代码的字母集合。外侧座位窗口优先，经济舱没有 I，B/E/F/J 两者皆非。随附 token 运行器按固定预期答案检查边界座位，不枚举所有有效座位。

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
