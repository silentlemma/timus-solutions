# 1869. 按最繁忙区间确定车厢数

[Timus 1869](https://acm.timus.ru/problem.aspx?space=1&num=1869) · 难度 239 · prefix_sums, simulation

原题作者 Denis Dublennykh，出自 2011 年乌拉尔联邦大学开放团体程序设计锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

一列火车从符拉迪沃斯托克（1 号站）开往莫斯科（n 号站），依次停靠 1, …, n 号站，然后沿原路返回。有 aᵢⱼ 人买了从 i 站到 j 站的票：i < j 时乘去程列车，i > j 时乘返程列车。每节车厢有 36 个座位。列车需要多少节车厢才能让每个人都有座位？

时间限制：1.0 秒。内存限制：64 MB。

## 输入

整数 n（2≤n≤100），随后 n 行、每行 n 个整数 a_ij（0≤a_ij≤1000，a_ii=0）。第 i 行是从站 i 到各目的地的需求，往返票分开计算。

## 输出

最少的车厢数。

## 评测方式

检查器按顺序比较答案词元，忽略空白分隔符的差异。

## 样例

### 样例 1

输入：

```
4
0 36 0 37
18 0 35 0
0 1 0 36
0 72 1 0
```

输出：

```
3
```

## 解法

看站 k 与 k+1 间的切口。去程 i→j 在 i≤k<j 时跨过，返程在 j≤k<i 时跨过。每个方向都在较小端点加人数、较大端点减人数，再按编号递增求前缀，得到该方向的区段载量。返程这不等于实际上下车：乘客在较大站上车，但递增扫描区间从较小下标开始。方向分开，取最大值而不相加。峰值 P 需 (P+35)//36 节车厢，P=0时输出0。

五个易读模拟把每个矩阵量加到所有经过区段，最坏时间 O(n³+I)，I为输入字节。空间因实现不同：C++用两个固定100项 int数组，在记录编译器上800字节加常数状态，固定容量下 O(1)。Go/Java分配 O(n)区段数组并流读；Python逐行读，载量及最大行长 B 共 O(n+B)。Rust保留完整输入 String，峰值 O(n+I)，不能只报 O(n)载量工作数组。

普通差分时间 O(n²+I)，载量 O(n)。C++/Go/Java流读，总辅助 O(n)；Python保留 n²整数及行切片，总 O(n²+I)；Rust保留全文及载量 O(n+I)。值域适合固定字长。标准矩阵行最多5n+1字节，整读和逐行仍须区分。

自制样例去程73、72、73，返程18、73、73，峰值73需3节，不能把两程峰值相加。每方向切口至多 k(n-k)项，P≤1000floor(n²/4)≤2500000，差分绝对值≤100000；有符号32位足够，64位也安全，加35不溢出。保留教学版本及有意义注释。

## 优化解法

打包 Python每行用 Struct 读取 n 个小端 uint32，把 n 个无符号32位域看作 b=2^32进制整数。零基站 i 的 R、L是其严格右/左元素。floor(bR/(b-1))左移 i 个域，得到去程右后缀和。恒等式 b^(t+1)/(b-1)=1+b+...+b^t+1/(b-1) 中被丢弃的小数为 R 的各位数字之和除以 (b-1)，该和≤1000n≤100000<b-1，故小数小于1，不会多加最低域。

返程 ((b^i-1)L)//(b-1)只保留低 i 域，等于 L(1+b+...+b^(i-1))在这些域的部分；域 k<i是本行目的地≤k的前缀和。它正是同一递增切口的返程载量。单行系数≤100000，累积域≤1000n²≤10000000<b，无跨域进位，最后未用域为零。代码以移位/减法/除固定32位 b-1实现重复1，不做一般大整数乘大整数。中间数最多约2n域，O(n)定长字；移位、加法、打包、固定长度除数的除法每行 O(n)。所以该字操作模型下时间 O(n²+I)、空间 O(n+B)，没有把大整数当 O(1)，整个整数也不必适合64位。

## 各语言说明

Go 和 Rust 将输入直接计入两个有符号 64 位差分数组。Go 使用固定缓冲，Rust 使用 getchar 和 putchar。时间 O(n²+I)，空间 O(n)。Go 缺少可比提交，已直接审核算法。

R 的各位数字之和不超过整行之和。实测 Go 专用读写在时间相同时节省内存。Rust 流式版比保留全部输入的前缀版更快且更省内存。Python 打包版比两个基础版都快，内存少于保存全部词元的版本，但多于直接模拟。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1869_simulation.cpp](1869_simulation.cpp) | G++ 13.2 x64 | simulation | O(n³+I) time; O(1) space | AC | 0.015 s | 108 KB | 11308691 |
| [1869_simulation.go](1869_simulation.go) | Go 1.14 x64 | simulation | O(n³+I) time; O(n) space | AC | 0.015 s | 1228 KB | 11308696 |
| [1869_simulation.java](1869_simulation.java) | Java 1.8 | simulation | O(n³+I) time; O(n) space | AC | 0.093 s | 388 KB | 11308693 |
| [1869_simulation.py](1869_simulation.py) | Python 3.12 x64 | simulation | O(n³+I) time; O(n+B) space | AC | 0.093 s | 396 KB | 11308701 |
| [1869_simulation.rs](1869_simulation.rs) | Rust 1.75 x64 | simulation | O(n³+I) time; O(n+I) space | AC | 0.046 s | 320 KB | 11308699 |
| [1869_prefix_sums.cpp](1869_prefix_sums.cpp) | G++ 13.2 x64 | prefix_sums | O(n²+I) time; O(n) space | AC | 0.015 s | 184 KB | 11333862 |
| [1869_prefix_sums.go](1869_prefix_sums.go) | Go 1.14 x64 | prefix_sums | O(n²+I) time; O(n) space | AC | 0.015 s | 1232 KB | 11333037 |
| [1869_prefix_sums.java](1869_prefix_sums.java) | Java 1.8 | prefix_sums | O(n²+I) time; O(n) space | AC | 0.093 s | 456 KB | 11333865 |
| [1869_prefix_sums.py](1869_prefix_sums.py) | Python 3.12 x64 | prefix_sums | O(n²+I) time; O(n²+I) space | AC | 0.093 s | 1460 KB | 11333861 |
| [1869_prefix_sums.rs](1869_prefix_sums.rs) | Rust 1.75 x64 | prefix_sums | O(n²+I) time; O(n+I) space | AC | 0.046 s | 340 KB | 11333950 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1869_prefix_sums_optimized.py](1869_prefix_sums_optimized.py) | Python 3.12 x64 | prefix_sums | O(n²+I) time; O(n+B) space | AC | 0.062 s | 468 KB | 11310099 |
| [1869_prefix_sums_optimized.go](1869_prefix_sums_optimized.go) | Go 1.14 x64 | prefix_sums | O(n²+I) time; O(n) space | AC | 0.015 s | 816 KB | 11328315 |
| [1869_prefix_sums_optimized.rs](1869_prefix_sums_optimized.rs) | Rust 1.75 x64 | prefix_sums | O(n²+I) time; O(n) space | AC | 0.015 s | 64 KB | 11325130 |
