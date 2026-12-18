# 1210. 逐层攀升行星的最低花费

[Timus 1210](https://acm.timus.ru/problem.aspx?space=1&num=1210) · 难度 169 · dp

原题作者 Leonid Volkov，出自 2002 年 10 月 USU Open Collegiate Programming Contest（Junior Session）。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

有向图按整数编号分成0至N层，1≤N≤29，每层1至30个顶点。第0层仅有起点。每条边从第i−1层到第i层，整数权重为−32768至32767。求从起点到第N层任一顶点的最小路径总权。保证至少一条路径，答案可为负。时间限制1秒，内存64MB。

## 输入

`N`，然后是 `N` 个块，块之间用只含 `*` 的行分隔。第 `i` 块以第 `i` 层的行星数
`K_i` 开头，这些行星编号为 1 到 `K_i`；接着按编号顺序每颗行星一行，列出若干对
“第 `i − 1` 层的行星、花费”，以 `0` 结尾。

## 输出

最小的总花费。

## 检查

`tests/tests.json` 使用 `tokens`：比较唯一整数，忽略空白和换行；多出或缺少 token 均失败。自制样例包含带诱人负边的不可达分支。其他测试覆盖代价边界、零代价平局、死路、乱序入边及最大层数。


## 样例

### 样例 1

输入：

```
3
3
1 8 0
1 3 0
0
*
2
1 -4 2 7 0
3 -100 0
*
2
1 2 2 -30000 0
1 -9 0
```

输出：

```
-5
```

## 解法

令d[v]为从起点到当前层顶点v的最低代价，初始唯一代价为0。下一层每个顶点取所有可达前驱入边的d[u]+w最小值；没有可达前驱则仍不可达。任何路径必以某条入边结束，每条可达前驱路径也能沿该边延伸，逐层归纳证明可达性与最优性。每条边前进一层，无环，因此负权安全。最后取末层可达代价最小值。

P为第0层外顶点总数，L为边数，W≤30为最大层宽，I为实际输入字节数。完整时间O(I+N+P+L)，即使无入边顶点也要初始化并读取结束0。只保留前后两层代价，不保存整图，DP空间O(W)。每条路径N≤29边，绝对代价至多29·32768=950272，小于紧凑哨兵1000000。整数版本先跳过不可达前驱再相加，Python使用数学无穷大；不可达顶点的负边不能产生路径。

自编样例最终可达代价为−5，含极负边的不可达分支仍不可达。分隔行`*`不含图边，读取时忽略。

## 优化解法

保留优化均使用相同滚动两层DP。C++和Java以4096字节补充缓冲解析有符号整数，跳过包括`*`的非数值分隔符，避免通用词元转换及Java最终stream归约。Rust用标准输入补充读取器替代完整输入String。Python在4096字节块间携带未完成词元并丢弃字面`*`。所有读取器保留跨缓冲数字。

C++/Java/Python的配对显示时间低于基础版，Rust时间相同、内存更低。这是实际提交测量而非普遍加速保证。全部易读版本及已达标Go均保留，Go无需另建优化副本。

## 各语言说明

五个语言族均有匹配源码满足共享[排名标准](../../RATING_CRITERIA.md)的覆盖，仅严格低于1024KB才忽略内存。即使排名比较把历史低于时钟粒度的时间提高到比较下限，表中原始测量也不改变。没有预生成序列。

易读Python保留完整切分词元，易读Rust保留输入String，在O(W)之外加O(I)存储。易读Java保留当前行和词元器，最大行长H、库缓冲B下空间O(H+B+W)。易读C++/Go使用有界输入、当前词元及代价数组。优化C++/Java/Rust另用固定4096字节缓冲；分块Python增加O(B+T)，B为块大小、T为未完成词元长度。合法数字长度有界，所选整数类型及Python整数均安全。

`tests/test_paths.py`独立枚举300个合法小图的完整路径（含不可达顶点），核对易读Python；通用边松弛参考独立验证全部保存答案。完整编译器测试覆盖正负权边界、死分支、零权并列、无序入边、最大层宽及全部29次跃迁。


## 解答

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1210_dp.cpp](1210_dp.cpp) | G++ 13.2 x64 | dp | O(I+N+P+L) time; see storage analysis | AC | 0.031 s | 384 KB | 11283629 |
| [1210_dp.go](1210_dp.go) | Go 1.14 x64 | dp | O(I+N+P+L) time; see storage analysis | AC | 0.031 s | 1220 KB | 11283633 |
| [1210_dp.java](1210_dp.java) | Java 1.8 | dp | O(I+N+P+L) time; see storage analysis | AC | 0.140 s | 5668 KB | 11283635 |
| [1210_dp.py](1210_dp.py) | Python 3.12 x64 | dp | O(I+N+P+L) time; see storage analysis | AC | 0.125 s | 3276 KB | 11283634 |
| [1210_dp.rs](1210_dp.rs) | Rust 1.75 x64 | dp | O(I+N+P+L) time; see storage analysis | AC | 0.046 s | 732 KB | 11283636 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1210_dp_optimized.cpp](1210_dp_optimized.cpp) | G++ 13.2 x64 | dp | O(I+N+P+L) time; see storage analysis | AC | 0.001 s | 132 KB | 11307238 |
| [1210_dp_optimized.java](1210_dp_optimized.java) | Java 1.8 | dp | O(I+N+P+L) time; see storage analysis | AC | 0.109 s | 412 KB | 11307239 |
| [1210_dp_optimized.py](1210_dp_optimized.py) | Python 3.12 x64 | dp | O(I+N+P+L) time; see storage analysis | AC | 0.093 s | 552 KB | 11307241 |
| [1210_dp_optimized.rs](1210_dp_optimized.rs) | Rust 1.75 x64 | dp | O(I+N+P+L) time; see storage analysis | AC | 0.046 s | 184 KB | 11307240 |
