# 2115. 至多交换一次使队列有序

[Timus 2115](https://acm.timus.ru/problem.aspx?space=1&num=2115) · 难度 228 · sorting

原题作者 Ivan Smirnov，出自 2019 年大学学术中学生信息学奥林匹克。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

给定 `1≤n≤100000` 个高度 `0≤a[i]≤10⁹`，判断它是否已不递减或不递增；
否则找两个不同位置交换，使任一顺序成立，或证明一次交换不够。允许相等高度。
时间限制 1 秒，内存 256 MB。

## 输入

首行 n，第二行按原顺序给出 n 个整数表示身高。

## 输出

若已经任一方向单调，输出 `Nothing to do here`。否则可行时输出 `Yes`，
下一行给两个不同的从 1 开始的位置，交换后满足任一顺序；任意合法交换均可。
若不存在，输出 `No hope`。

## 评测方式

检查器用参考答案的首个词元选择判定分支。Nothing to do here 和 No hope 要求词元完全相同。Yes 分支要求恰好三个词元，即 Yes 和两个不同的 1 到 n 的下标。交换后检查两种单调顺序。任意可行的下标对都能通过，顺序不限。

## 样例

### 样例 1

输入：

```
5
9 9 4 1 1
```

输出：

```
Nothing to do here
```

### 样例 2

输入：

```
6
0 3 1 3 4 9
```

输出：

```
Yes
2 3
```

## 解法

基础版排序副本得到不递减目标，再反转得到不递增目标。若原数组等于任一目标，
无需操作。否则逐个目标找不同位置：一次交换只改两处，故必须恰有两个差异 i,j，且
`a[i]=target[j]`、`a[j]=target[i]`。这也充分，因为其余位置已相同。尝试两目标
即完备。

设I为输入字节，C++／Go／Python／Rust排序时间O(I+n*log(n+1))，数组O(n)加保留输入。Java8原始long[]用双轴快排，保守最坏界O(I+n²)，不能统一保证O(n log n)；平衡情形O(n log n)。[Java8说明](https://docs.oracle.com/javase/8/docs/api/java/util/Arrays.html#sort-long:A-)不承诺普遍最坏界；也检查固定OpenJDK8u504字节码，long[]递归划分无heap/depth回退。目标、可能归并缓冲、递归空间均被O(n)覆盖。此限制不影响线性Java。

## 优化解法

`two_pointers` 不排序、不建目标副本。先考虑不递减：找到首个逆序
`a[p]>a[p+1]`，从 p 沿相等值向左扩展至 l；找到最后逆序 `a[q-1]>a[q]`，
从 q 沿相等值向右扩展至 r。交换 l,r 并完整检查。失败后恢复数组，再令
direction=−1、比较 `direction*a[i]` 来处理不递增。值在 `[-10⁹,10⁹]`，
不溢出有符号 32 位。原数组已单调时先输出无须操作的指定短语。

端点为何必要？若交换 i<j 可修好递增序列，原端点值为 H>L，未变的中间值都在
L、H 之间。首个逆序在从 i 开始的 H 连续段右端；该段不能延到 i 前，否则未变
的 H 会大于交换后的 L。因此首逆序向左扩展恰找回 i。末逆序在于 j 结束的 L
连续段左端；该段不能延到 j 后，否则换来的 H 会大于后继 L。因此向右扩展找回 j。
任何可行交换都必须是所试端点；完整检查证明充分，两方向都失败才无解。不能忽略
相等段，如 `1,2,2,1`。

## 各语言说明

Python 保留排序解法。四个线性版本保存 O(n) 个高度，搜索另需 O(1) 空间。Go 和 Rust 还保留 I 字节输入，C++ 和 Java 使用缓冲读取。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [2115_sorting.cpp](2115_sorting.cpp) | G++ 13.2 x64 | sorting | O(I+n*log(n+1)) | AC | 0.109 s | 2532 KB | 11308132 |
| [2115_sorting.go](2115_sorting.go) | Go 1.14 x64 | sorting | O(I+n*log(n+1)) | AC | 0.140 s | 5696 KB | 11294785 |
| [2115_sorting.java](2115_sorting.java) | Java 1.8 | sorting | O(I+n²) | AC | 0.140 s | 3644 KB | 11308139 |
| [2115_sorting.py](2115_sorting.py) | Python 3.12 x64 | sorting | O(I+n*log(n+1)) | AC | 0.140 s | 15740 KB | 11294788 |
| [2115_sorting.rs](2115_sorting.rs) | Rust 1.75 x64 | sorting | O(I+n*log(n+1)) | AC | 0.062 s | 3504 KB | 11308149 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [2115_two_pointers_optimized.cpp](2115_two_pointers_optimized.cpp) | G++ 13.2 x64 | two_pointers | O(I+n) | AC | 0.015 s | 520 KB | 11308152 |
| [2115_two_pointers_optimized.go](2115_two_pointers_optimized.go) | Go 1.14 x64 | two_pointers | O(I+n) | AC | 0.046 s | 4052 KB | 11307992 |
| [2115_two_pointers_optimized.java](2115_two_pointers_optimized.java) | Java 1.8 | two_pointers | O(I+n) | AC | 0.125 s | 848 KB | 11307994 |
| [2115_two_pointers_optimized.rs](2115_two_pointers_optimized.rs) | Rust 1.75 x64 | two_pointers | O(I+n) | AC | 0.046 s | 2140 KB | 11307999 |
