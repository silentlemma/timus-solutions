# 1930. 换挡次数最少的路线

[Timus 1930](https://acm.timus.ru/problem.aspx?space=1&num=1930) · 难度 162 · shortest_paths

Original problem from Ural Regional Team Programming Contest 2012 | by Grigoriy Nazarov (prepared by Bulat Zaynullin).

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

每条道路可双向行驶。输入 a,b 表示 a→b 需要上坡挡，反向需要下坡挡。
求给定不同起点与终点之间最少换挡次数。初始挡位任选且不计费用。
保证存在路线。限制：1.5 秒，64 MB。

## 输入

首行为整数n,m，2≤n≤10000，1≤m≤100000。随后m行给出不同整数城市编号a,b，均在1..n，表示上坡a→b。无自环，同一无序点对至多一条路。最后一行为不同整数起点和终点，保证二者可达。其他城市可不连通，编号数值顺序不表示坡向。

## 输出

一个整数：最少换挡次数。

## 评测方式

精确比较一个整数记号。

## 样例

```
6 7
1 3
3 5
6 5
1 2
4 2
4 6
5 2
1 6
```

```
1
```

```
5 5
1 4
4 3
3 1
2 4
4 5
5 2
```

```
0
```

## 解法

每城建立两个状态，表示城市与当前挡位。经过要求挡位 d 的道路时，
由 (城市,g) 转到 (邻城,d)，g=d 时费用为 0，否则为 1。起点两个
状态距离均为 0，表示首次挡位免费选择。终点任意挡位都可接受。

运行 0–1 BFS：零费用改善放双端队列前端，一费用改善放后端。
首次弹出时确定状态，后来的重复项跳过。确定任一终点状态即返回。
队列按 Dijkstra 的距离顺序处理未确定状态：零费用仍属当前距离，
一费用排在后面，因此首次确定的距离最优。

每条实际路线对应同样换挡数的状态路径；反之，每个状态转移对应
合法道路行驶及可能的一次提前换挡。两个零距离初始状态包含两种
免费初始选择。因此状态最短距离恰为题目答案，首次确定终点便取得它。

展开图有2n个状态和4m条遍历弧。每个状态定下时扫描城市邻接一次，忽略重复队列项，每次成功松弛计入对应弧。图工作与空间O(n+m)；计入I个物理输入字节后完整时间O(I+n+m)，全读版本还保留O(I)输入。

边数最少不一定换挡最少。必须区分同一城市的两个挡位状态，
同样便宜但不同挡位的到达不能合并。初始挡位不计一次换挡，
也不限定上坡挡开始。逐条使用给定方向：第二例包含有向环，
不能按编号推断高度排序。只保证起终点连通，不保证整个图连通。

## 优化解法

C++和Go保留双档0–1 BFS及图结构，以可补充四KiB数字读取替代通用格式输入。Java用BufferedInputStream原始解析和int环形队列代替装箱ArrayDeque。A=2m条邻接项对应展开图2A条有向松弛弧，每个已定状态扫描一次，插入总数至多2+2A；容量2A+3即使在此保守上界也留一空格。

紧凑Python/Rust以无符号十六位数组保存2·city+gear，最大19999。array("H")与Vec<u16>减少表示成本；两者均有界四KiB分块补充输入，不保留全部文本。Python还能处理跨块词元。全部版本保留已定标志跳过队列副本，首次定下目标时结束。

C++/Go两项配对指标均改善；Java更快但记录内存更多；Python/Rust显示时间相同、内存更少。每个优化行均有实际收益，无额外百分比提升要求。易读源码及有意义注释保留，准确编译器及提交对仅在表格。

## 各语言说明

每条道路有两条打包邻接记录，展开两种到达档位后有四条有向转换弧。简单状态路径少于2n条边且每边至多1，故2n可作安全无穷，距离在signed32bits内。基础Java用StreamTokenizer及ArrayDeque；Go以两个栈模拟双端队列，每个延后项至多转移一次。C++/Rust用标准双端队列，Python用deque及bytearray已定标志。

I为含分隔符的物理输入字节数。图核心O(n+m)，完整处理O(I+n+m)。基础Python/Rust保留全部输入，峰值空间O(I+n+m)；其余保留程序用O(n+m)图/队列加有界输入输出缓冲。无预生成序列。

五种语言族均有满足共享[排名标准](../../RATING_CRITERIA.md)的匹配源码，仅严格低于1024KB才忽略内存。`tests/test_gears.py`独立以显式代价1换档边、代价0同档道路边及堆Dijkstra核对保存答案，不采用实现中的合并遍历转换与0–1队列。完整编译器套件还运行全部生成压力用例。

## 解答

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1930_shortest_paths.cpp](1930_shortest_paths.cpp) | G++ 13.2 x64 | shortest_paths | O(I+n+m) time; O(n+m) space | AC | 0.046 s | 1936 KB | 11291679 |
| [1930_shortest_paths.go](1930_shortest_paths.go) | Go 1.14 x64 | shortest_paths | O(I+n+m) time; O(n+m) space | AC | 0.093 s | 6744 KB | 11291681 |
| [1930_shortest_paths.java](1930_shortest_paths.java) | Java 1.8 | shortest_paths | O(I+n+m) time; O(n+m) space | AC | 0.125 s | 2536 KB | 11307200 |
| [1930_shortest_paths.py](1930_shortest_paths.py) | Python 3.12 x64 | shortest_paths | O(I+n+m) time; O(I+n+m) space | AC | 0.187 s | 19520 KB | 11291686 |
| [1930_shortest_paths.rs](1930_shortest_paths.rs) | Rust 1.75 x64 | shortest_paths | O(I+n+m) time; O(I+n+m) space | AC | 0.015 s | 4468 KB | 11291694 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1930_shortest_paths_optimized.cpp](1930_shortest_paths_optimized.cpp) | G++ 13.2 x64 | shortest_paths | O(I+n+m) time; O(n+m) space | AC | 0.015 s | 1688 KB | 11307202 |
| [1930_shortest_paths_optimized.go](1930_shortest_paths_optimized.go) | Go 1.14 x64 | shortest_paths | O(I+n+m) time; O(n+m) space | AC | 0.031 s | 5388 KB | 11307203 |
| [1930_shortest_paths_optimized.java](1930_shortest_paths_optimized.java) | Java 1.8 | shortest_paths | O(I+n+m) time; O(n+m) space | AC | 0.078 s | 3464 KB | 11307206 |
| [1930_shortest_paths_optimized.py](1930_shortest_paths_optimized.py) | Python 3.12 x64 | shortest_paths | O(I+n+m) time; O(n+m) space | AC | 0.187 s | 2356 KB | 11307205 |
| [1930_shortest_paths_optimized.rs](1930_shortest_paths_optimized.rs) | Rust 1.75 x64 | shortest_paths | O(I+n+m) time; O(n+m) space | AC | 0.015 s | 1384 KB | 11307204 |
