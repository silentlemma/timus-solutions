# 1944. 点优先的ASCII坐标图

[Timus 1944](https://acm.timus.ru/problem.aspx?space=1&num=1944) · 难度 238 · implementation

原题由 Andrey Demidov 编写，出自 2012 年乌拉尔联邦大学个人程序设计公开赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

绘制互异整数点的笛卡尔图，x向右增、y向上增，一格代表一个坐标对。
输入点用*，原点用+，x轴用-，y轴用|，其余用.。点覆盖坐标轴及
原点，坐标轴可完全被点遮住。绘制包含所有点与原点的最小矩形。
时限1秒，内存64 MB。

## 输入

n满足1≤n≤250，随后n对互异整数坐标，−100≤x,y≤100。无重复点。

## 输出

行从U=max(0,max y)向下至D=min(0,min y)，两端包含；列从
L=min(0,min x)到R=max(0,max x)。每行W=R−L+1个符号，共H=U−D+1行。
只输出图形。

## 评测方式

本地检查器统一换行符并忽略输出末尾的空白。开头的空格和多余的词元会影响结果。

## 样例

```
6
-3 2
2 2
0 1
-1 0
3 -1
-2 -1
```

```
*..|.*.
...*...
--*+---
.*.|..*
```

## 解法

四个边界先置零，再由输入点扩展。坐标(x,y)映射到row=U−y、
column=x−L，恰为0..H−1和0..W−1的双射，方向正确。

先用.填充H×W网格，每行的−L列置|。第U行填-，其−L列改+。
最后把每个输入点对应格改为*，按行下标递增输出。

初始点号覆盖背景；竖、横遍历恰好对应x=0及y=0，交点替换为+。
最后的星号遍历确保输入点优先，互异点映射也互异。边界从零开始
保证即使点都在同一象限仍包含原点，且任何更小边界都会丢失所需
坐标。故形状、符号、方向均正确，也覆盖仅一行或一列的情况。

时间及空间O(n+WH)，包括点及输出。W,H≤201，最大输出含换行
H(W+1)≤40602个ASCII字节，小于64 KiB。普通有符号整数足够表示下标。

两个坐标范围都包含零。行下标增大时y减小，不要互换行列偏移。
原点仅在没有输入点时是+；轴上的点仍为*。不能加标签、空格、
边框或额外边距。

## 优化解法

Rust 按显示顺序排序。C++ 逆序遍历排序后的打包坐标，先按 y 降序，再按 x 降序标点，最后从左到右输出整行。C++ 在复用的行上覆盖点。Rust 遍历单元时同步移动点指针，先判断点，再判断原点和坐标轴。时间 O(n log n + WH)。C++ 使用 O(n+W) 空间，Rust 使用 O(n) 空间和固定输出缓冲。

## 语言说明

Java 每行使用四个 long，共 201 行（掩码占 6432 字节），在坐标轴上覆盖标记点。整个图形缓冲后一次输出，总时间 O(n+WH)。Python 保留网格，写入字节并在退出前刷新缓冲。

Python 的输入解析没有改变。优化版显式刷新两个流后调用 os._exit(0)，跳过解释器清理。该次运行少用一个计时单位，但内存更多。一次测量无法证明稳定加速。

图像宽 W、高 H，Java 每行扫描四个字，每个不同的标记格清除一位。若有 K 个这样的格子（K ≤ n），则遍历网格之外还需 4H + K 步。实测 C++ 用时与基础版相同且内存更少，Java 和 Rust 两项指标都降低了。

## 解答

### 简单版本

| 解法 | 语言 | 方法 | 复杂度 | 结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1944_implementation.cpp](1944_implementation.cpp) | G++ 13.2 x64 | implementation | O(n+WH) | AC | 0.015 s | 472 KB | 11291904 |
| [1944_implementation.go](1944_implementation.go) | Go 1.14 x64 | implementation | O(n+WH) | AC | 0.031 s | 1420 KB | 11291906 |
| [1944_implementation.java](1944_implementation.java) | Java 1.8 | implementation | O(n+WH) | AC | 0.125 s | 844 KB | 11291912 |
| [1944_implementation.py](1944_implementation.py) | Python 3.12 x64 | implementation | O(n+WH) | AC | 0.093 s | 636 KB | 11291907 |
| [1944_implementation.rs](1944_implementation.rs) | Rust 1.75 x64 | implementation | O(n+WH) | AC | 0.031 s | 348 KB | 11291920 |

### 优化版本

| 解法 | 语言 | 方法 | 复杂度 | 结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1944_implementation_optimized.cpp](1944_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(N log N+WH) | AC | 0.015 s | 124 KB | 11341972 |
| [1944_implementation_bitmask_optimized.java](1944_implementation_bitmask_optimized.java) | Java 1.8 | implementation, bitmask | O(N+WH+4H+K) time; fixed grid + O(WH) output | AC | 0.093 s | 456 KB | 11342154 |
| [1944_implementation_sorting_optimized.rs](1944_implementation_sorting_optimized.rs) | Rust 1.75 x64 | implementation, sorting | O(n log n+WH) time; O(n) space | AC | 0.015 s | 68 KB | 11325552 |
| [1944_implementation_parsing_optimized.py](1944_implementation_parsing_optimized.py) | Python 3.12 x64 | implementation, parsing | O(n+WH) | AC | 0.078 s | 904 KB | 11328765 |
