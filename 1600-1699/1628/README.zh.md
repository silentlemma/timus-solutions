# 1628. 统计行列中包含极大的白色线段

[Timus 1628](https://acm.timus.ru/problem.aspx?space=1&num=1628) · 难度 164 · implementation

原题作者 Alexander Ipatov，出自第十三届乌拉尔国立大学公开团体程序设计锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

m乘n网格有k个不同黑格，其余为白格。统计所有包含意义下极大的全白1乘l或l乘1线段，l为正整数。极大性考虑两种方向：孤立单格只计一次，能向任一方向延伸的单格不极大。不同极大线段可相交。

时间限制：1秒。内存限制：64MB。

## 输入

首行为整数 m,n,k，1≤m,n≤30000，0≤k≤60000。随后 k 行各给出一格黑格的整数坐标 (x,y)，1≤x≤m，1≤y≤n。没有重复的坐标对，x 为行、y 为列。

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

黑格把各行列分成极大白连续段。长度至少二的段已是允许形状的极大段：垂直段不可能包含不同列的两格，反之亦然。单格还须在另一方向不能延伸。先计长度至少二的行段，加上下邻格为黑或越界的行单格，再只计长度至少二的列段。每个极大段恰计一次，包括孤格及一维网格。

易读分组法按行列存黑坐标、分别排序并扫描坐标与边界间隙。C++以有序集合查邻格，其他基础版用哈希集合。有最坏保证的比较排序总计O(k log(k+1))；对Java8原始类型排序这仅是典型界，有序查询另加至多O((m+k) log(k+1))，哈希假定期望/摊还查询成本。容器及坐标空间O(m+n+k)，不建O(mn)网格。

替代有序法打包行键x(n+2)+y、列键y(m+2)+x，排序两个平坦数组并扫描维度，以行数组二分查单格邻居，无哈希表。键保持顺序，即使计算边界邻居也小于9.01亿，适合有符号32位。含有界输入缓冲的空间O(k+1)；有保证的排序下工作O(m+n+(m+k) log(k+1))，Java例外见下。对打包行键建哈希集合则期望工作O(m+n+k log(k+1))、空间O(k+1)。

行间隙至多m+k，列间隙至多n+k，因此答案≤m+n+2k≤180000，适合有符号32位。k=0且两维均大于一时答案m+n，非空一维全白网格只贡献一段。不嵌入预生成答案。

## 优化解法

C++、Go、Rust保留平坦有序扫描、四KiB有界补充读入及二分查询。C++/Go相对分组基础版两项记录指标均改善；Rust显示时间相同、内存更少。有序Java及bisect CPython内存更少但较各自分组基础版更慢，因此作为明确命名的基础替代：有序查询是对哈希的确定性方法对照，不宣称优化角色。

唯一优化Python行用PyPy、打包行键集合及两个排序扫描。它比两条CPython记录更快，内存低于分组CPython但高于有序CPython；解释器也改变，不能把收益单独归于哈希替代二分。全部源码字节与提交对保留，包括三次纯角色改名。准确文件名与测量仅见表格。

## 语言说明

五族均有满足共享[排名标准](../../RATING_CRITERIA.md)的匹配源码覆盖。易读Java已达标，无需单独优化副本。严格低于1024KB才忽略内存，否则两项均需达标；每种有用算法保留诚实表格角色。

I为物理输入字节数，完整时间在上述工作外加O(I)。分组Python/Rust还保留全部输入，故在O(m+n+k)空间外加O(I)；Python defaultdict扫描会为无黑格行列创建空列表。Java另有行列计数、坐标、装箱键及每行列数组对象。平坦版存O(k)键、固定缓冲及循环状态。哈希PyPy另以PyPy3.10实际验证，不由CPython结果推断。

Java8 [Arrays.sort文档](https://docs.oracle.com/javase/8/docs/api/java/util/Arrays.html)描述原始双枢轴快排及许多数据集上的表现，而非无条件最坏保证。表中Java界为典型；分组与有序Java两种方法的保守界均将排序换成O(k²)，即O(I+m+n+k²+(m+k)log(k+1))。哈希期望界假设正常冲突行为。

`tests/test_maximal.py`独立枚举所有白线段并删除真子集，对尺寸1..3乘1..3全部黑格掩码核对实际基础Python。小型保存答案以同一定义核对，大型全白/全黑用直接公式。全部程序还在相应编译器/解释器运行完整保存与生成测试集。

## 解答

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1628_implementation.cpp](1628_implementation.cpp) | G++ 13.2 x64 | implementation | O(I+m+n+(m+k) log(k+1)) time; O(m+n+k) space | AC | 0.109 s | 6528 KB | 11288406 |
| [1628_implementation.go](1628_implementation.go) | Go 1.14 x64 | implementation | Expected O(I+m+n+k log(k+1)) time; O(m+n+k) space | AC | 0.125 s | 13204 KB | 11288407 |
| [1628_implementation.java](1628_implementation.java) | Java 1.8 | implementation | Typical/expected O(I+m+n+k log(k+1)) time; O(m+n+k) space | AC | 0.109 s | 10240 KB | 11288409 |
| [1628_implementation.py](1628_implementation.py) | Python 3.12 x64 | implementation | Expected O(I+m+n+k log(k+1)) time; O(I+m+n+k) space | AC | 0.218 s | 25760 KB | 11288408 |
| [1628_implementation.rs](1628_implementation.rs) | Rust 1.75 x64 | implementation | Expected O(I+m+n+k log(k+1)) time; O(I+m+n+k) space | AC | 0.031 s | 9440 KB | 11304016 |
| [1628_sorting_implementation.java](1628_sorting_implementation.java) | Java 1.8 | implementation, sorting | Typical O(I+m+n+(m+k) log(k+1)) time; O(k+1) space | AC | 0.125 s | 1364 KB | 11307223 |
| [1628_sorting_implementation.py](1628_sorting_implementation.py) | Python 3.12 x64 | implementation, sorting | O(I+m+n+(m+k) log(k+1)) time; O(k+1) space | AC | 0.234 s | 6352 KB | 11307226 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1628_implementation_optimized.cpp](1628_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(I+m+n+(m+k) log(k+1)) time; O(k+1) space | AC | 0.015 s | 604 KB | 11307222 |
| [1628_implementation_optimized.go](1628_implementation_optimized.go) | Go 1.14 x64 | implementation | O(I+m+n+(m+k) log(k+1)) time; O(k+1) space | AC | 0.046 s | 1988 KB | 11307224 |
| [1628_hashing_implementation_optimized.py](1628_hashing_implementation_optimized.py) | PyPy 3.10 x64 | hashing, implementation | Expected O(I+m+n+k log(k+1)) time; O(k+1) space | AC | 0.171 s | 12384 KB | 11326710 |
| [1628_implementation_optimized.rs](1628_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(I+m+n+(m+k) log(k+1)) time; O(k+1) space | AC | 0.031 s | 664 KB | 11307225 |

