# 1726. 串门

[Timus 1726](https://acm.timus.ru/problem.aspx?space=1&num=1726) · 难度 120 · sorting

原题作者 Denis Dublennykh，出自 2009 年乌拉尔地区团体程序设计竞赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

时间限制：1.0 秒。内存限制：64 MB。

委员会的 n 名成员住在网格城市的街道交叉口，沿街道走最短路互相拜访。每人拜访每人的频率相同。求平均步行距离，向下取整。

## 输入

首行整数 n，2≤n≤100000。随后 n 行各有两个整数坐标 x,y，1≤x,y≤1000000。索引代表不同成员，不保证不同住所；x、y 或完整坐标对均可重复。

## 输出

两名成员住所之间的平均距离，向下取整。

## 检查

清单精确比较词元：一个非负十进制整数，即平均值的下取整，无浮点容差。忽略首尾空白及末尾换行，多余词元、加号、前导零或小数拼写失败。两轴贡献先相加再除以 n(n−1)/2；选择不同成员，若计有向拜访则分子分母同翻倍，平均不变。

## 样例

### 样例 1

输入：

```
4
1 1
1 1
4 1
1 5
```

输出：

```
3
```

## 解法

沿街道的最短路长度为 |dx| + |dy|，所以所有点对的总和分解为 |x_i − x_j| 之和与 |y_i − y_j| 之和。
把 x 排序：第 i 个值（从 0 开始）不小于它之前的 i 个值，所以贡献 i·x_i 减去它们的和，这个和用累计量维护。
y 同理。对 n(n − 1)/2 个点对的平均值就是总和除以点对数并向下取整。`O(n log n)`。

自编例六对距离为 0、3、4、3、4、7，总和 21，floor(21/6)=3。两成员同屋，排序坐标非降而不必严格递增。

注意事项：

- 当一半房子在一个远角、另一半在对面远角时，总和约达 5·10¹⁵，需要 64 位整数；
- 直接比较所有点对约需 5·10⁹ 步，太多了。

重复时 i·a[i]−prefix 仍非负，可为零。最大总和恰为 2·floor(n²/4)·999999≤4999995000000000，安全在有符号64位；n(n−1)/2≤4999950000 乘前也须64位。坐标32位足够，平均≤1999998。Python 加权项可单独为负，用任意精度整数最终抵消。

各版坐标 O(n)。教学 C++/Go/Rust 两64位数组约16n字节加排序栈；Python 全输入词元、两整数列表和排序副本。Rust 保留全输入 String，物理 I 字节时 O(I+n)；Python 同样 O(I+n)，另对象开销及 O(n) 排序临时引用。Java 两long数组，Java 8 原始数双轴快排典型 O(n log n)，保守最坏 O(n²)，检测序列合并可用 O(n) 工作区；表明确区分。其他表 O(n log n) 含排序，解析另 O(I)。载荷不是 RSS 预测。

紧凑 C++ 固定两100000个int数组，800000字节即使 n=2，另4096输入及排序栈；Go 仍两int64数组16n及65536 reader，省内存不是改坐标宽度。紧凑 Rust 两32位向量8n加4096输入，原生另256输出。Python 两array('i')在固定环境共8n载荷，但 sorted(array) 生成装箱整数列表及排序临时，额外仍 O(n)。readlines65536 是大小提示，整行返回而非硬字节界；解析保留批量行/词元/整数和切片临时，排序前释放批次。map(mul)/sum 迭代在 CPython C 中，但仍操作 Python 整数对象，非机器整数向量化。

## 优化解法

优化 C++ 用静态 int 数组替代 long long 向量保存坐标；题目坐标范围可用 int，距离和仍用 long long。它从 4 KiB fread 块手动解析至多 2n 个坐标。易读版每对坐标调用一次 scanf，而非每个坐标一次。

优化 Go 先读取 n，再用 64 KiB 缓冲 reader 上的手动十进制解析器读取 2n 个坐标，至多 200000 个，以替代 fmt.Fscan。排序及加权和公式不变，避免通用格式化解析。

优化的 Python 解法每批读入约 64 KB 的行，存入 32 位整数数组（坐标不超过 10⁶，放
得下），而不是把输入的每个词保留为字节串、再建两个 Python 整数列表。它还不用
Python 循环计算每个和：排好序后，`n` 个值中的第 `i` 个（从 0 开始）不小于它前面
的 `i` 个、不大于它后面的 `n − 1 − i` 个，所以它以权重 `2i − (n − 1)` 计入总和；
对排好序的值和权重的 `range` 调用 `sum(map(mul, …))`，整个过程都在 C 中执行：
{Python 优化版}。

优化的 Rust 解法从 4 KB 的块中手动解析数字，而不是把整个输入读成字符串；坐标用
`u32` 而不是 `i64` 存储（坐标不超过 10⁶，放得下）；求和用 `u64`：
{Rust 优化版}。

Rust 优化版. 有界坐标使用 32 位整数，累计距离仍用 64 位。排序坐标后的距离公式不变。 采用有界原生读取及完整原生写出、Windows 二进制描述符和 C 入口。NativeNumbers 跳过 ASCII 空白、忽略行边界，从有界字节块直接产生整数，不保留完整行。 在当前输入块内转换完整数字段，仅在词元或块边界提交局部游标。负值累积支持有符号最小值，去掉逐位符号分支或读取调用，保留 EOF 和可选符号。

## 语言说明

采用共享[排名标准](../../RATING_CRITERIA.md)及表中源码对应证据。每种语言有一个符合标准的实现即可；保留教学版本和独立可选版本。参考比较与内存豁免遵循共享规则。

## 解答

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1726_sorting.cpp](1726_sorting.cpp) | G++ 13.2 x64 | sorting | O(n log n) | AC | 0.125 s | 1748 KB | 11333867 |
| [1726_sorting.go](1726_sorting.go) | Go 1.14 x64 | sorting | O(n log n) | AC | 0.156 s | 4444 KB | 11333029 |
| [1726_sorting.java](1726_sorting.java) | Java 1.8 | sorting | O(n log n) typical; O(n²) worst | AC | 0.156 s | 2092 KB | 11333870 |
| [1726_sorting.py](1726_sorting.py) | Python 3.12 x64 | sorting | O(n log n) | AC | 0.187 s | 20984 KB | 11333476 |
| [1726_sorting.rs](1726_sorting.rs) | Rust 1.75 x64 | sorting | O(n log n) | AC | 0.015 s | 4724 KB | 11333944 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1726_sorting_optimized.cpp](1726_sorting_optimized.cpp) | G++ 13.2 x64 | sorting | O(n log n) | AC | 0.031 s | 876 KB | 11333868 |
| [1726_sorting_optimized.go](1726_sorting_optimized.go) | Go 1.14 x64 | sorting | O(n log n) | AC | 0.046 s | 2724 KB | 11333030 |
| [1726_sorting_optimized.py](1726_sorting_optimized.py) | Python 3.12 x64 | sorting | O(n log n) | AC | 0.187 s | 6100 KB | 11304360 |
| [1726_sorting_optimized.rs](1726_sorting_optimized.rs) | Rust 1.75 x64 | sorting | O(n log n) | AC | 0.015 s | 984 KB | 11333946 |
| [1726_parsing_optimized.rs](1726_parsing_optimized.rs) \* | Rust 1.75 x64 | parsing | O(n log n) | AC | 0.046 s | 872 KB | 11334005 |

\* 此版本已获Accepted，但尚未达到当前排名目标，仍可优化。
