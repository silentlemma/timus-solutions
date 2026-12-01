# 1628. 白色条纹

[Timus 1628](https://acm.timus.ru/problem.aspx?space=1&num=1628) · 难度 164 · implementation

原题作者 Alexander Ipatov，出自第十三届乌拉尔国立大学公开团体程序设计锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

日历是一张 m × n 的表格：第 i 行是一周，第 j 列是一周中的某天。其中 k 个格子被涂黑
（倒霉的日子），其余为白色。线段是 1 × l 或 l × 1 的一排格子。求白色条纹的数量，即在
包含关系下极大的白色线段。

时间限制：1秒。内存限制：64MB。

## 输入

第一行为 m、n、k（1 ≤ m, n ≤ 30000，0 ≤ k ≤ 60000）。接下来 k 行每行一个黑格 x y
（1 ≤ x ≤ m，1 ≤ y ≤ n），各格互不相同。

## 输出

白色条纹的数量。

## 检查

本地`judging: tokens`将空白分隔词元按字符串比较。输出一个十进制整数，即极大白线段数。首尾空白忽略；错误值、额外/缺失词元、前导零等不同整数写法均拒绝。单格仅在任一方向均无白邻格可延长时计一次。不使用见证检查器或浮点容差。

## 样例

### 样例 1

输入：

```
3 4 3
1 2
2 4
3 1
```

输出：

```
6
```

### 样例 2

输入：

```
1 7 2
1 2
1 6
```

输出：

```
3
```

## 解法

每一行被黑格分成若干白色段，每一列也是如此。长度不小于 2 的段就是一条条纹。单个白格不同：
它在两个方向上都是 1 × 1 的线段，所以只计一次，而且只在它向哪边都不能延长时才计，即它在行
上和列上的邻格全是黑格或在表格之外。否则这个格子已经属于一条更长的条纹。

因此，行统计长度至少为 2 的段，再加上上下都被封住的单个白格；列只统计长度至少为 2 的段。
每行每列各自对黑格排序，用集合判断邻格是否为黑：C++ 用有序集合，其余用哈希集合。
C++有序成员查找耗时O(m+n+(m+k)log(k+1))。哈希教学版通常为期望/摊还O(m+n+k log(k+1))，假定正常哈希与t坐标排序O(t log(t+1))；并非无条件最坏保证。k+1涵盖k=0。碰撞可额外加入保守项O((m+k)k)。Java8原始类型排序另见语言说明。

易错点：

- 单个白格不能按两个方向各算一次（测试 05）；
- 只有一行或一列时，每个白格在另一方向上都被边界封住（第二个样例）；
- m, n > 1 时，全白的表格有 m + n 条条纹，没有黑格的行和列同样要计入（测试 06）。

在 120 个随机日历和最大的日历上，答案与一个独立的已通过实现一致。

## 优化解法

`1628_hashing_implementation.py`. 保留行主序/列主序压缩坐标扫描及孤立白格的精确规则。新增变体以完整整数行键 set 检查相邻占用，替代对排序行数组的 bisect_left。哈希冲突仍以整数精确相等解决；行列排序列表保留用于扫描。K 黑格、M 行、N 列时，期望时间 O(K log K+M+N)，状态 O(K) 加固定输入缓冲；哈希不保证最坏常数时间。原二分查找 1628_implementation_optimized.py 及易读基础版均不变。旧 CPython 为 0.234 s / 6352 KB，新 PyPy 为 0.171 s / 12384 KB。名称标识哈希检查方法，低内存有序版保留自己的提交指标。

精确源代码 PyPy 3.10 Accepted #11326710：0.171 s / 12384 KB。2026-11-20 保存的当前语言族编译器组比较：时间排名 3/82，内存排名 2/82。至少 1024 KB：两个严格指标均须通过，两项已通过。

- `1628_hashing_implementation.py`: 0.171 s / 12384 KB; 保留的教学基础版 `1628_implementation.py` (Python 3.12 x64): 0.218 s / 25760 KB; 时间变化 -21.6%; 内存变化 -51.9%.

优化的 C++ 解法用两个扁平的键数组代替每行每列一个 `vector` 以及数对的 `set`：键
`x · (n + 2) + y` 让黑格按行排列，键 `y · (m + 2) + x` 让黑格按列排列。排序后对
每个数组扫描一遍即可走完所有行或所有列；单个白格的上下两侧是否封闭，用在行数组中
二分查找其邻格的键来判断。由于 m, n ≤ 30000，键小于
`30000 · 30002 + 30001 < 2³¹`，放得进 `int`。数字从用 `fread` 反复填充的 4 KB 缓
冲区中手工解析：[1628_implementation_optimized.cpp](1628_implementation_optimized.cpp)。

优化的 Go 解法用两个扁平的键切片代替每行每列一个切片以及格子的哈希集合：键
`x · (n + 2) + y` 让黑格按行排列，键 `y · (m + 2) + x` 让黑格按列排列。排序后对
每个切片扫描一遍即可走完所有行或所有列；单个白格的上下两侧是否封闭，用在行切片中
二分查找其邻格的键来判断。数字从 4 KB 缓冲区中手工解析，而不是用 `fmt.Fscan`：
[1628_implementation_optimized.go](1628_implementation_optimized.go)。

优化的 Java 解法用两个扁平的 `int` 键数组代替每行每列一个数组以及 `Long` 键的
`HashSet`：键 `x · (n + 2) + y` 让黑格按行排列，键 `y · (m + 2) + x` 让黑格按列
排列。排序后对每个数组扫描一遍即可走完所有行或所有列；单个白格的上下两侧是否封
闭，用在行数组中二分查找其邻格的键来判断。由于 m, n ≤ 30000，键小于
`30000 · 30002 + 30001 < 2³¹`，放得进 `int`。数字按 4 KB 分块读入后手工解析：
[1628_implementation_optimized.java](1628_implementation_optimized.java)。

优化的 Python 解法用两个扁平的整数键列表代替每行每列一个列表以及坐标元组的集合：
键 `x · (n + 2) + y` 让黑格按行排列，键 `y · (m + 2) + x` 让黑格按列排列。排序后
对每个列表扫描一遍即可走完所有行或所有列；单个白格的上下两侧是否封闭，用
`bisect_left` 在行列表中查找其邻格的键来判断。输入按 4 KB 分块读取，而不是一次读
完：[1628_implementation_optimized.py](1628_implementation_optimized.py)。

优化的 Rust 解法用两个扁平的 `i32` 键向量代替每行每列一个向量以及格子的哈希集
合：键 `x · (n + 2) + y` 让黑格按行排列，键 `y · (m + 2) + x` 让黑格按列排列。排
序后对每个向量扫描一遍即可走完所有行或所有列；单个白格的上下两侧是否封闭，用在行
向量中二分查找其邻格的键来判断。由于 m, n ≤ 30000，键小于
`30000 · 30002 + 30001 < 2³¹`，放得进 `i32`。数字从 4 KB 缓冲区中手工解析，而不
是把整个输入读进 `String`：[1628_implementation_optimized.rs](1628_implementation_optimized.rs)。

### 实测改进

每个优化版本均已获 Accepted，且相对同语言的基础版本，时间或内存至少降低 30%。基础源代码均保留。负的降低比例表示开销增加。星号只表示尚未达到排名目标。

- `1628_implementation_optimized.cpp`: 时间降低 +86.24%; 内存降低 +90.75%; 基础版本: `1628_implementation.cpp`.

- `1628_implementation_optimized.go`: 时间降低 +63.20%; 内存降低 +84.94%; 基础版本: `1628_implementation.go`.

- `1628_implementation_optimized.java`: 时间降低 -14.68%; 内存降低 +86.68%; 基础版本: `1628_implementation.java`.

- `1628_implementation_optimized.py`: 时间降低 -7.34%; 内存降低 +75.34%; 基础版本: `1628_implementation.py`.

- `1628_implementation_optimized.rs`: 时间降低 +0.00%; 内存降低 +92.97%; 基础版本: `1628_implementation.rs`.

## 语言说明

教学版本保存黑格、行列容器及坐标列表，数值/容器空间O(m+n+k)，非O(mn)。C++/Rust追加边界哨兵；Go即使空行也需外层切片头。Java另存xs/ys、行列计数、装箱Long集合项和每行/列一个数组对象。Python遍历时读取defaultdict的rows[x]/cols[y]，即使k=0也为全部m+n索引创建空列表，全文split另加O(I)输入字节/词元；教学Rust也保留O(I)全文。排序临时空间及分配开销包含在界内，不分配完整网格。

平坦有序版仅保存两个k键数组/列表及4096字节输入块，不分配m+n容器，数值/排序空间O(k)加固定输入块。键x(n+2)+y、y(m+2)+x唯一且保序，最大计算哨兵键也小于2^31。扫描O(m+n+k)间隙，最多O(m+k)次单格邻居查找。按O(k log(k+1))排序模型，有序查找时间O(m+n+(m+k)log(k+1))。哈希Python保留两排序列表及完整整数键集合，空间仍O(k)，期望时间O(m+n+k log(k+1))，不声称哈希最坏常数；旧记号M=m,N=n,K=k。

[Java8 Arrays.sort文档](https://docs.oracle.com/javase/8/docs/api/java/util/Arrays.html)描述int数组使用双枢轴快排，而非无条件O(k log k)保证。有序Java行标为通常估计；最坏分析取保守排序界O(k²)，加二分查询共O(m+n+k²+(m+k)log(k+1))。这是保守分析，非已重现的慢评测输入；哈希界同样明确采用平均/摊还模型。

当前缓存中有序C++/Go/Java/Rust及哈希PyPy #11326710符合；另保留省内存的有序CPython，因耗时超出阈值保留星号。教学Go/Java/Rust也符合，教学文件全部保留。统一采用[排名标准](../../RATING_CRITERIA.md)，内存严格小于1024KB时不比较内存。2026-11-20归档PyPy名次3/82、2/82分别为时间与内存，仍是历史观测；百分比是成对Accepted观测，不是改善30%准入。11份源、有意义注释及编译器、Accepted、时间、内存配对均不变。间隙候选至多m+n+2k≤180000，答案适合有符号32位。

## 解答

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1628_implementation.cpp](1628_implementation.cpp) | G++ 13.2 x64 | implementation | O(m + n + (m + k) log(k + 1)) | AC | 0.109 s | 6528 KB | 11288406 |
| [1628_implementation.go](1628_implementation.go) | Go 1.14 x64 | implementation | Expected O(m+n+k log(k+1)) | AC | 0.125 s | 13204 KB | 11288407 |
| [1628_implementation.java](1628_implementation.java) | Java 1.8 | implementation | Expected O(m+n+k log(k+1)) | AC | 0.109 s | 10240 KB | 11288409 |
| [1628_implementation.py](1628_implementation.py) | Python 3.12 x64 | implementation | Expected O(m+n+k log(k+1)) | AC | 0.218 s | 25760 KB | 11288408 |
| [1628_implementation.rs](1628_implementation.rs) | Rust 1.75 x64 | implementation | Expected O(m+n+k log(k+1)) | AC | 0.031 s | 9440 KB | 11304016 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1628_implementation_optimized.cpp](1628_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(m + n + (m + k) log(k + 1)) | AC | 0.015 s | 604 KB | 11307222 |
| [1628_implementation_optimized.go](1628_implementation_optimized.go) | Go 1.14 x64 | implementation | O(m + n + (m + k) log(k + 1)) | AC | 0.046 s | 1988 KB | 11307224 |
| [1628_implementation_optimized.java](1628_implementation_optimized.java) | Java 1.8 | implementation | Typical O(m+n+(m+k) log(k+1)) | AC | 0.125 s | 1364 KB | 11307223 |
| [1628_hashing_implementation.py](1628_hashing_implementation.py) | PyPy 3.10 x64 | hashing, implementation | Expected O(k log(k+1)+m+n) time; O(k) space | AC | 0.171 s | 12384 KB | 11326710 |
| [1628_implementation_optimized.py](1628_implementation_optimized.py) \* | Python 3.12 x64 | implementation | O(m + n + (m + k) log(k + 1)) | AC | 0.234 s | 6352 KB | 11307226 |
| [1628_implementation_optimized.rs](1628_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(m + n + (m + k) log(k + 1)) | AC | 0.031 s | 664 KB | 11307225 |

\* 已接受；尚未达到排名目标，此版本仍可继续优化。
