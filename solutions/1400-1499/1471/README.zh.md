# 1471. 两种公共祖先方法求多组加权树距离

[Timus 1471](https://acm.timus.ru/problem.aspx?space=1&num=1471) · 难度 163 · trees

原题作者 Dmitry Zhukov，出自 2006 年 8 月彼得罗扎沃茨克夏季集训的乌拉尔国立大学与奥廖尔国立技术大学比赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

一棵树有 n 个顶点（1 ≤ n ≤ 50000），编号 0 到 n − 1，以及 n − 1 条带权边（权值
0 到 1000）。对 m 个询问（1 ≤ m ≤ 75000）中的每一个，输出两个给定顶点之间路径的
长度。

时间限制：1 秒。内存限制：64 MB。

## 输入

第一行为整数n，随后n−1行各为整数端点u,v及整数权w。下一行为整数m，再有m行整数顶点对。边构成所述树，全部编号在0..n−1。

## 输出

每行一个距离。

## 评测方式

exact比较器通过文本读取规范化CRLF/LF，并移除整个输出末尾空白。开头/内部空白与行布局仍保留；按输入顺序每行输出一个整数距离。

## 样例

```
5
0 1 4
1 2 0
1 3 7
3 4 2
5
0 4
2 4
3 2
1 1
4 0
```

```
13
9
7
0
13
```

## 解法

以顶点 0 为根，记下每个顶点到根的距离。a 与 b 之间的路径先向上走到它们的最近公共
祖先，所以长度为 dist(a) + dist(b) − 2·dist(lca)。公共祖先由欧拉序得到：深度优先
遍历在进入顶点时写下它，并在每个子节点返回后再写一次。在 a 与 b 的首次出现位置之
间，遍历经过它们的公共祖先而不会更高，因此公共祖先就是这一段中深度最小的顶点。对
长度为 2^k 的区间建立最小值稀疏表，用两个相互重叠的查表即可得到答案。建表
`O(n log n)`，每个询问 `O(1)`。

注意事项：

- 50000 个顶点的链对大多数语言的递归来说太深，所以遍历使用自己的栈（gen3）；
- 顶点 0 可能是叶子，边的两个端点顺序任意（测试 03）；
- 只有一个顶点时完全没有边，询问中的两个顶点也可能相同（测试 02）。

## 优化解法

紧凑版以重路径代替欧拉区间最小值。广度优先顺序给出父亲、深度和根距离，无递归，但仍存O(n)顺序/队列。逆序累加子树大小，最大子树孩子为重儿子，每个顶点记录链头。查询时较深链头跳到其父亲，直到链头相同，再取较浅顶点为公共祖先。沿轻边向上至少使子树大小翻倍，因此O(log n)次跳跃；预处理O(n)，总查询O(m log n)，图和链数组O(n)。

C++、Go、Java使用有界四KiB整数读取器，Java替代StreamTokenizer。Rust也以有界读取替代完整输入String，根距离用i32。Python四KiB分块读取，预处理后释放邻接表，每批输出至多1024答案；链数组仍为O(n)。根距离至多49999000，即使未消减的两个根距离之和也在signed32bits内。数据全部从输入计算，无预生成序列。

每族仅保留一份优化重路径实现。额外Go欧拉/紧凑邻接适配版移入私有归档：五种易读欧拉版仍在，重路径Go的两项记录指标均更好。C++、Go、Java、Python相对各自基础版两项均改善；Rust显示时间相同、内存更少。准确提交对仅列于表格。

## 各语言说明

欧拉稀疏表用O(n log n)图/RMQ存储及O(1)查询；重路径以O(log n)查询换取O(n)预处理及空间。全读版本需额外计入物理输入，累积答案还需输出字符：基础Rust保留两者，基础Python累积答案，紧凑Python限制批大小。广度优先队列明确占O(n)，尽管没有递归或深度优先栈。

五种语言族均有满足共享[排名标准](../../RATING_CRITERIA.md)的匹配源码。教学版不必达到快速目标。严格低于1024KB才忽略内存。`tests/test_distances.py`独立以广度优先沿唯一通路验证全部保存查询，包括自编样例；完整编译器套件还运行全部最大规模生成树。

## 解答

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1471_trees.cpp](1471_trees.cpp) | G++ 13.2 x64 | trees | O(n log n + m) | AC | 0.218 s | 9772 KB | 11286556 |
| [1471_trees.go](1471_trees.go) | Go 1.14 x64 | trees | O(n log n + m) | AC | 0.250 s | 24328 KB | 11307211 |
| [1471_trees.java](1471_trees.java) | Java 1.8 | trees | O(n log n + m) | AC | 0.187 s | 18492 KB | 11307212 |
| [1471_trees.py](1471_trees.py) | Python 3.12 x64 | trees | O(n log n + m) | AC | 0.937 s | 44300 KB | 11307213 |
| [1471_trees.rs](1471_trees.rs) | Rust 1.75 x64 | trees | O(n log n + m) | AC | 0.046 s | 22180 KB | 11286571 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1471_trees_bfs_optimized.cpp](1471_trees_bfs_optimized.cpp) | G++ 13.2 x64 | trees, bfs | O(n + m log n) | AC | 0.062 s | 4408 KB | 11307214 |
| [1471_trees_bfs_optimized.go](1471_trees_bfs_optimized.go) | Go 1.14 x64 | trees, bfs | O(n + m log n) | AC | 0.078 s | 9388 KB | 11307215 |
| [1471_trees_bfs_optimized.java](1471_trees_bfs_optimized.java) | Java 1.8 | trees, bfs | O(n + m log n) | AC | 0.171 s | 12544 KB | 11307216 |
| [1471_trees_bfs_optimized.py](1471_trees_bfs_optimized.py) | Python 3.12 x64 | trees, bfs | O(n + m log n) | AC | 0.359 s | 25332 KB | 11307218 |
| [1471_trees_bfs_optimized.rs](1471_trees_bfs_optimized.rs) | Rust 1.75 x64 | trees, bfs | O(n + m log n) | AC | 0.046 s | 8436 KB | 11307219 |
