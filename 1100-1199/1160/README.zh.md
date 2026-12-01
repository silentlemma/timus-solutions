# 1160. 连通所有集线器并使最长的电缆尽可能短

[Timus 1160](https://acm.timus.ru/problem.aspx?space=1&num=1160) · 难度 140 · dsu

原题作者 Andrew Stankevich，出自 2001 年 ACM ICPC 东北欧区域赛北部分区赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

**当前源码验证。** 下方当前解法表已将修改后的文件与源码验证通过的Accepted提交关联。此前关于待提交或历史表项的审查记录描述重新提交前的阶段；其中等待Accepted的说明已由本次验证取代。每行的时间和内存均来自该行列出的同一次提交。独立简单版本为便于理解而保留，不作为优化目标。

## 任务

`2 ≤ N ≤ 1000` 个集线器可以用 `1 ≤ M ≤ 15000` 条给定长度的可选电缆相连。选出
一些电缆，使每个集线器都能直接或经由其他集线器连到其余所有集线器，并使所选电缆
中最长的那条尽可能短。输出这个长度，然后输出电缆数和这些电缆。

时间限制：1 秒。内存限制：64 MB。

## 输入

`N` 和 `M`，然后 `M` 行，每行是两个集线器（编号为 1 到 `N`）和一个长度，长度是 1
到 10⁶ 之间的整数。

可选连接构成无向图，无自环，每对无序顶点至多一条电缆。
保证所有 N 个集线器可连通，所以必有生成树。

## 输出

最长电缆的长度、电缆数 `P`，然后是 `P` 对集线器。

## 评测方式

只要方案用可选电缆连通所有集线器，且其最长电缆是可能的最小值，就被接受。
检查程序自己通过对长度二分并检查连通性求出这个最小长度，并验证输出的长度和
方案。

## 样例

### 样例 1

输入：

```
4 6
1 2 1
1 3 1
1 4 2
2 3 1
3 4 1
2 4 1
```

输出：

```
1
3
1 2
1 3
3 4
```

## 解法

Kruskal 算法从最短的电缆开始构造生成树，若电缆两端已经连通就跳过，用并查集来
判断。它构造的是最小生成树，而最小生成树同时使最长边最小：当 Kruskal 算法加入
最后一条、也是最长的边 `e` 时，比 `e` 短的电缆让集线器至少分成两组，所以任何
连通方案都需要一条不短于 `e` 的电缆。答案就是最后加入的边的长度，树的 `N − 1`
条电缆就是一个合法方案。`O(M log M)`（Go 为 `O(M log² M)`）。

保存 M 条边、N 个 DSU 父节点及至多 N-1 条选边，共 O(M+N)
字，包含需要时 O(M) 排序工作区。优化 C++ 不论实际 M,N 都
预留 MAX_EDGES=15000、MAX_HUBS=1000。简单 Python/Rust 与
优化 Go 另存 I 字节完整输入；其他优化版本的有界读取器避免
输入大小缓冲。保留输出字符串/列表需 O(N) 个定宽记录。DSU
仅路径减半，无按秩合并，保守摊还 O((M+N) log N)，不能套用
带秩合并的反阿克曼界。连通图下排序支配。优化 Java 使用
Java 8 Arrays.sort(long[])，通常 O(M log M)，dual-pivot quicksort
路径保守最坏 O(M²)；简单 Java 对象排序最坏 O(M log M)。优化
Java 表格给最坏界，不承诺 O(M log M)。

注意事项：

- 方案不必是树，任何最长电缆最小的方案都被接受；
- 必须连到每个集线器，所以答案取 Kruskal 最后加入的边，而不是最后考察的边；
- 长度相等无需特殊处理。

答案已用检查程序在所有测试和 60 个随机网络上验证。

## 优化解法

优化的 C++ 解法从 4 KB 缓冲区中手工解析数字，而不是用 `scanf`，并把电缆存放在固
定大小的 8 字节记录数组中：长度用 `int`，两个集线器用 `uint16_t`，足以容纳不超过
1000 的编号。它用 `std::sort` 原地排序，而不是需要临时副本的
`std::stable_sort`；选够 `N − 1` 条电缆后就停止 Kruskal 算法，并用 `printf` 输
出，而不是先把输出拼成字符串：[1160_dsu_optimized.cpp](1160_dsu_optimized.cpp)。

优化的 Java 解法从 4 KB 缓冲区中手工解析数字，而不是用 `StreamTokenizer`，并把每
条电缆打包成一个 `long`：两个集线器各占 10 位，足以容纳不超过 1000 的编号，长度
（不超过 10⁶）放在它们上面。对普通 `long` 数组排序就能按长度排好电缆，既不需要每
条电缆一个数组，也不需要比较器；选够 `N − 1` 条电缆后 Kruskal 算法即停止：
[1160_dsu_optimized.java](1160_dsu_optimized.java)。

优化的 Python 解法按 8 KB 分块读入，逐块转换其中的词，而不是一次切分整个输入。它
把每条电缆打包成一个整数，长度放在两个 10 位的集线器编号（编号不超过 1000）上
面，这样普通的 `sort` 就能按长度排序，无需元组或键函数；选够 `N − 1` 条电缆后
Kruskal 算法即停止：[1160_dsu_optimized.py](1160_dsu_optimized.py)。

优化的 Rust 解法从 4 KB 缓冲区中手工解析数字，而不是把整个输入读进 `String`。每
条电缆是一个 8 字节的元组，由 `u32` 长度和两个 `u16` 集线器组成，而不是三个
`usize` 值；排序用不需要额外缓冲区的 `sort_unstable`，选够 `N − 1` 条电缆后
Kruskal 算法即停止，输出经由 `BufWriter`：[1160_dsu_optimized.rs](1160_dsu_optimized.rs)。

### 实测改进

以下为历史配对测量，不是统一改善 30% 准入规则。Go 的时间
从 0.062 到 0.046 s（改善 25.8%），内存从 1808 增至 2240 KB
（增加 23.9%），两项均无改善 30%。当前采用统一
[排名标准](../../RATING_CRITERIA.md)。源码绑定缓存确认此前
各优化 Accepted 按各自指标达标；简单版本保留。负降低值
表示开销增加。

- `1160_dsu_optimized.cpp`: 时间降低 +51.61%; 内存降低 +52.29%; 基础版本: `1160_dsu.cpp`.

- `1160_dsu_optimized.java`: 时间降低 +54.39%; 内存降低 +78.51%; 基础版本: `1160_dsu.java`.

- `1160_dsu_optimized.py`: 时间降低 -19.23%; 内存降低 +72.78%; 基础版本: `1160_dsu.py`.

- `1160_dsu_optimized.rs`: 时间降低 -106.67%; 内存降低 +69.20%; 基础版本: `1160_dsu.rs`.

### 新的已通过版本

以下版本使用统一的[排名标准](../../RATING_CRITERIA.md)，并具有精确源码的 Accepted 证据。此前的性能讨论记录历史提交及快照，不构成另一套现行准入规则。有意义的简单版本及此前不同的实现均保留。

`1160_dsu_optimized.go` 保留完整 Kruskal 循环、稳定排序及
输出方式。仅以 fastScan 替换 fmt.Fscan，保存 I 字节输入并解析
token。两个 Go 版本本来就用 bufio.Writer.WriteString 与
strconv.Itoa 输出；此文件无 fastPrint 或新增复用输出缓冲。

Accepted #11328510 (Go 1.14 x64): **0.046 s / 2240 KB**. 历史对照: `1160_dsu.go` (Go 1.14 x64) — 0.062 s / 1808 KB (#11304467).

当前优化 Go 修订仅命名三个 strconv 转换原有的 64 位宽度。
Accepted #11328510（0.046 s / 2240 KB）与表格属于此前字节。
本次常量修改需新的精确源码 Accepted；算法、输出与所有简单
版本保留。

### 新的已通过版本

以下版本使用统一的[排名标准](../../RATING_CRITERIA.md)，并具有精确源码的 Accepted 证据。此前的性能讨论记录历史提交及快照，不构成另一套现行准入规则。有意义的简单版本及此前不同的实现均保留。

`1160_dsu_implementation_optimized.rs`. 通过有界原生字节缓冲读取词元，短词元内联保存，仅长词元分配额外空间。十进制转换保留有符号边界，不保存完整命令输入。 C 入口直接调用求解函数，返回前刷新 Rust 输出；保留普通入口的原实现。

Accepted #11328948 (Rust 1.75 x64): **0.015 s / 656 KB**. 历史对照: `1160_dsu.rs` (Rust 1.75 x64) — 0.015 s / 1104 KB (#11281779).

当前原生输入 Rust 修订仅命名原有 32 字节内联 token 容量。
Accepted #11328948（0.015 s / 656 KB）属于此前字节；这次常量
修改同样需要新的精确源码 Accepted。

## 各语言说明

- 所有语言都对电缆排序，并运行同样的路径减半并查集。

## 解答

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1160_dsu.cpp](1160_dsu.cpp) | G++ 13.2 x64 | dsu | O(M log M) | AC | 0.031 s | 436 KB | 11281720 |
| [1160_dsu.go](1160_dsu.go) | Go 1.14 x64 | dsu | O(M log² M) | AC | 0.062 s | 1808 KB | 11304467 |
| [1160_dsu.java](1160_dsu.java) | Java 1.8 | dsu | O(M log M) | AC | 0.171 s | 3500 KB | 11281766 |
| [1160_dsu.py](1160_dsu.py) | Python 3.12 x64 | dsu | O(M log M) | AC | 0.078 s | 5864 KB | 11281753 |
| [1160_dsu.rs](1160_dsu.rs) | Rust 1.75 x64 | dsu | O(M log M) | AC | 0.015 s | 1104 KB | 11281779 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1160_dsu_optimized.cpp](1160_dsu_optimized.cpp) | G++ 13.2 x64 | dsu | O(M log M) | AC | 0.015 s | 208 KB | 11304463 |
| [1160_dsu_optimized.java](1160_dsu_optimized.java) | Java 1.8 | dsu | O(M²) worst case | AC | 0.078 s | 752 KB | 11304464 |
| [1160_dsu_optimized.py](1160_dsu_optimized.py) | Python 3.12 x64 | dsu | O(M log M) | AC | 0.093 s | 1596 KB | 11304465 |
| [1160_dsu_optimized.rs](1160_dsu_optimized.rs) | Rust 1.75 x64 | dsu | O(M log M) | AC | 0.031 s | 340 KB | 11304466 |
| [1160_dsu_optimized.go](1160_dsu_optimized.go) | Go 1.14 x64 | dsu | O(M log² M) | AC | 0.031 s | 2232 KB | 11331003 |
| [1160_dsu_implementation_optimized.rs](1160_dsu_implementation_optimized.rs) | Rust 1.75 x64 | dsu, implementation | O(M log M) | AC | 0.031 s | 656 KB | 11331099 |
