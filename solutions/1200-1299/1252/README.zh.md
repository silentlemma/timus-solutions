# 1252. 石头排序

[Timus 1252](https://acm.timus.ru/problem.aspx?space=1&num=1252) · 难度 397 · number_theory

原题作者 Alexey Lakhtin，出自 2003 年 3 月 15 日乌拉尔国立大学公开团体赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

N 块重量互不相同的石头（1 ≤ N ≤ 130 000）排成一行。当两块石头之间恰好有 K 块别的石头时，
可以交换它们。求最大的 K（0 ≤ K < N），使这一行能按重量排好序——升序或降序都可以。

时间限制：1 秒。内存限制：64 MB。

## 输入

N，然后是 N 个重量，每行一个。每个重量都是 1 到 130 000 之间的整数（含端点）。

## 输出

最大的这样的 K。

## 检查

`tests/tests.json`使用精确`tokens`：一个范围0..N−1的十进制K。忽略周围空白/换行，额外token或不同数字拼写失败。升序与降序都允许，已排序时即使没有相隔该距离的交换仍可取N−1。

## 样例

### 样例 1

输入：

```
6
40
50
60
10
20
30
```

输出：

```
2
```

## 解法

中间隔着 K 块石头的交换会把两块石头都移动 d = K + 1 个位置，所以一块石头始终留在模 d
的同一个位置类中，而在一个类内部，通过类中相邻位置的交换可以得到任意顺序。因此，能
排好序当且仅当 d 整除每块石头从当前位置到它在有序行中位置的距离。

所以对升序和降序分别求出这些距离的最大公约数 g。整除 g 的最大的 d 就是 g 本身，它小于
N，所以 K = g − 1；如果这一行已经是这个顺序，则 g = 0，任何 K 都行，所以 K = N − 1。
答案取两种顺序中较大的。排序需要 `O(N log N)`。

注意事项：

- 降序也算（测试 04），两种顺序可能给出不同的 K；
- 已经有序的行允许最大的 K = N − 1，尽管这时根本无法进行任何交换（测试 03 和 gen4）。

该规则在 300 行随机的、至多 7 块石头的行上，与对每个 K 搜索所有可达顺序的结果比较过。

基础C++/Go保存权重及排序原位置索引，Java保存一个打包long[N]，含可能排序临时区均O(N)。Python另有全部输入、整数列表/切片及索引；Rust全部输入和数字/索引向量，O(I+N)。快速本地版固定130001项位置表，W=130000时O(W)，不随较小占用区间缩小，也不保存第二份完整序列。C++输入16384字节，Java 4096，Rust有界锁定stdin。一般GCD工作至多O(N log N)，初始化/扫描表另O(W)，输入O(I)。

## 优化解法

三份快速本地版利用不同且有界权重，以零初始化权重→原位置表替换排序。跟踪最小/最大权重，仅扫该区间并跳过零；秩给出升/降目标位置。C++/Rust两GCD均为1后即停：1与任何新值的GCD仍为1，两方向均无d>1，因此K=0已确定。Java扫描完整区间。C++用fread解析，Java 4096字节解析，Rust锁定字节输入。保守时间O(I+W+N log N)，空间O(W+B)，B为有界输入缓冲。

精确源码审计确认基础 Go、Java、Python、Rust 在各自适用组中均通过两项指标；Go 使用同编译器小样本参考。基础 C++ 虽未达到必需指标，仍作为教学 Accepted 保留。三个本地优化版本均达标，严格低于 1024 KB 时免比较内存。遵循统一[排名标准](../../../docs/RATING_CRITERIA.md)，当前配对测量只以表格为准。

提前终止说明属于优化 C++ 和 Rust：两个 GCD 均为一后，继续处理位移不会改变最终零答案。可读的基础扫描实现保持不变。

基础 Java 对原生 long 数组调用 [Java 8 Arrays.sort](https://cr.openjdk.org/~dlsmith/jsr335/jsr335-final/api/api/java/util/Arrays.html#sort-long:A-)。其双枢轴快速排序通常耗时 O(N log N)，保守最坏上界为 O(N²)。因此通用排序估计不是 Java 无条件最坏保证；打包不同键仍保留任意输入排列。无需修改 Accepted 教学源码。

## 各语言说明

以下说明针对基础实现。

- Java 把重量和位置打包进一个 `long` 数组再排序，而不是用比较器对装箱的下标排序。

上述源码修订均已取得各自的 Accepted。解答表列出与最终源码对应的提交编号及同次运行的时间和内存；较早的观察对应此前的修订。所有有教学价值的简单实现均保留。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1252_number_theory.cpp](1252_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(N log N) | AC | 0.093 s | 1212 KB | 11284003 |
| [1252_number_theory.go](1252_number_theory.go) | Go 1.14 x64 | number_theory | O(N log N) | AC | 0.125 s | 4012 KB | 11284006 |
| [1252_number_theory.java](1252_number_theory.java) | Java 1.8 | number_theory | O(N log N) typical; O(N²) worst case | AC | 0.093 s | 1596 KB | 11284010 |
| [1252_number_theory.py](1252_number_theory.py) | Python 3.12 x64 | number_theory | O(N log N) | AC | 0.14 s | 13612 KB | 11284007 |
| [1252_number_theory.rs](1252_number_theory.rs) | Rust 1.75 x64 | number_theory | O(N log N) | AC | 0.031 s | 3652 KB | 11284011 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1252_sorting_optimized.cpp](1252_sorting_optimized.cpp) | G++ 13.2 x64 | sorting | O(W + N log N) | AC | 0.015 s | 608 KB | 11331145 |
| [1252_sorting_optimized.java](1252_sorting_optimized.java) | Java 1.8 | sorting | O(W + N log N) | AC | 0.078 s | 972 KB | 11310354 |
| [1252_sorting_optimized.rs](1252_sorting_optimized.rs) | Rust 1.75 x64 | sorting | O(W + N log N) | AC | 0.015 s | 712 KB | 11331120 |
