# 1210. 逐层攀升行星的最低花费

[Timus 1210](https://acm.timus.ru/problem.aspx?space=1&num=1210) · 难度 169 · dp

原题作者 Leonid Volkov，出自 2002 年 10 月 USU Open Collegiate Programming Contest（Junior Session）。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

行星分布在第 0 层到第 `N` 层（`0 < N < 30`），每层最多 30 颗，第 0 层只有一颗，
即旅行者的家。通道只从某一层的行星通往下一层的行星，每条通道的花费是 `−32768` 到
`32767` 之间的整数；负的花费表示守护通道的精灵会倒贴给旅行者。求从家到第 `N` 层
任意一颗行星的最便宜路线，结果可能为负。保证至少存在一条路线。

时间限制：1 秒。内存限制：64 MB。

## 输入

`N`，然后是 `N` 个块，块之间用只含 `*` 的行分隔。第 `i` 块以第 `i` 层的行星数
`K_i` 开头，这些行星编号为 1 到 `K_i`；接着按编号顺序每颗行星一行，列出若干对
“第 `i − 1` 层的行星、花费”，以 `0` 结尾。

## 输出

最小的总花费。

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

地图是分层的，每条通道都上升一层，所以没有环，负花费也无妨：到某颗行星的最便宜
路线，就是到某颗连向它的行星的最便宜路线再加上这条通道。为当前层的每颗行星记录
最小花费，家为 0，再根据下一层块中列出的入边算出下一层的花费。答案是第 `N` 层的
最小花费。

令 `P` 为第 1..N 层的行星总数，`L` 为通道数，`W ≤ 30` 为最大层宽。即使没有入边，也需初始化并访问行星，因此有界整数 token 模型下时间为 `O(N + P + L)`。读取 I 字节输入还需 `O(I)` 字节处理。仅保存两层代价，DP 辅助空间 `O(W)`，不存整个图。基础 Python 保留切分后的全部输入，基础 Rust 保留输入 String，额外空间 `O(I)`。基础 Java 还保留当前行，其读取器额外用 `O(H + B)`，H 为最长行长度，B 为库缓冲大小。基础 C++/Go 使用有界缓冲和当前 token。优化 C++/Java/Rust 增加 4096 字节输入缓冲；优化 Python 保留块、拆分 token 和一个未完 token，空间 `O(B + T)`，B 为块大小，T 为最长 token，合法数值下均有界。

注意事项：

- 一颗行星可能根本没有入边，或者只有来自不可达行星的入边；这样的行星必须保持
  不可达，而不能把它后面的慷慨通道传递下去；
- `*` 行只是分隔符，读数时可以跳过；
- 总和的绝对值小于 `30 · 32768`，32 位整数就够了。

答案已在 300 张随机地图上与另一份独立解答比对，其中一半含有不可达的行星。

## 优化解法

优化的 C++ 解法从用 `fread` 反复填充的 4 KB 缓冲区中手工解析带符号的数，把分隔符
`*` 和其他不属于数的字符一起跳过，而不是把每个记号读进 `std::string` 再用
`std::stoi` 转换；输出用 `printf`，因此完全不用 `iostream`。它用 1 000 000
标记不可达的星球，这比任何路线的代价都大，因为一条路线少于 30 条连接，每条的绝对
值不超过 32 768：{1210_dp_optimized.cpp}。

优化的 Java 解法按 4 KB 分块读入并手工解析带符号的数，跳过分隔符 `*`，而不是用
`StringTokenizer` 把各行切成字符串；最小值用普通循环求出，而不是
`Arrays.stream`。它用 1 000 000 标记不可达的星球，这比任何路线的代价都大，因为一
条路线少于 30 条连接，每条的绝对值不超过 32 768：{1210_dp_optimized.java}。

优化的 Python 解法按 4 KB 分块读入，把每块切分成记号，只把未读完的记号带到下一
块，而不是一次读入并切分整个输入，因此整个输入从不同时留在内存中；记号 `*` 随
读随丢：{1210_dp_optimized.py}。

优化的 Rust 解法从标准输入反复填充的 4 KB 缓冲区中手工解析带符号的数，跳过分隔符
`*`，而不是把整个输入读进 `String`，因此除了两层的代价，内存中只有这个缓冲区。
它用 1 000 000 标记不可达的星球，这比任何路线的代价都大，因为一条路线少于 30 条
连接，每条的绝对值不超过 32 768：{1210_dp_optimized.rs}。

### 实测改进

以下是表中成对 Accepted 测量的历史差异，并非单独准入规则或不同运行间的保证。基础源码保留。负的降低比例表示开销增加。C++ 比例使用原始 0.031 s 到 0.001 s；排名比较的时间下限不改写原始记录。

- `1210_dp_optimized.cpp`: 时间降低 +96.77%; 内存降低 +65.62%; 基础版本: `1210_dp.cpp`.

- `1210_dp_optimized.java`: 时间降低 +22.14%; 内存降低 +92.73%; 基础版本: `1210_dp.java`.

- `1210_dp_optimized.py`: 时间降低 +25.60%; 内存降低 +83.15%; 基础版本: `1210_dp.py`.

- `1210_dp_optimized.rs`: 时间降低 +0.00%; 内存降低 +74.86%; 基础版本: `1210_dp.rs`.

## 各语言说明

精确源码缓存及统一[排名标准](../../RATING_CRITERIA.md)确认优化 C++/Java/Python、基础 Go 和两份 Rust 达标。基础 C++/Java/Python 作为不标星教学版保留。Go 的 1220 KB 需按精确编译器参照比较两项指标。达标优化版和两份 Rust 均低于 1024 KB，只要求时间；Rust 无精确编译器对手，回退同语言全部版本。没有独立第一名或改进 30% 准入。

基础 C++/Go/Java 和两份 Python 显式丢弃字面 token `*`。基础 Rust 从保存的 String 中过滤这些 token 后惰性解析整数。优化 C++/Java/Rust 则从字节扫描带符号数，跳过包括 `*` 在内的非数值分隔符；优化 Rust 不过滤 token 流。

## 检查

`tests/tests.json` 使用 `tokens`：比较唯一整数，忽略空白和换行；多出或缺少 token 均失败。自制样例包含带诱人负边的不可达分支。其他测试覆盖代价边界、零代价平局、死路、乱序入边及最大层数。

## 解答

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1210_dp.cpp](1210_dp.cpp) | G++ 13.2 x64 | dp | O(N + P + L) time; see storage analysis | AC | 0.031 s | 384 KB | 11283629 |
| [1210_dp.go](1210_dp.go) | Go 1.14 x64 | dp | O(N + P + L) time; see storage analysis | AC | 0.031 s | 1220 KB | 11283633 |
| [1210_dp.java](1210_dp.java) | Java 1.8 | dp | O(N + P + L) time; see storage analysis | AC | 0.140 s | 5668 KB | 11283635 |
| [1210_dp.py](1210_dp.py) | Python 3.12 x64 | dp | O(N + P + L) time; see storage analysis | AC | 0.125 s | 3276 KB | 11283634 |
| [1210_dp.rs](1210_dp.rs) | Rust 1.75 x64 | dp | O(N + P + L) time; see storage analysis | AC | 0.046 s | 732 KB | 11283636 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1210_dp_optimized.cpp](1210_dp_optimized.cpp) | G++ 13.2 x64 | dp | O(N + P + L) time; see storage analysis | AC | 0.001 s | 132 KB | 11307238 |
| [1210_dp_optimized.java](1210_dp_optimized.java) | Java 1.8 | dp | O(N + P + L) time; see storage analysis | AC | 0.109 s | 412 KB | 11307239 |
| [1210_dp_optimized.py](1210_dp_optimized.py) | Python 3.12 x64 | dp | O(N + P + L) time; see storage analysis | AC | 0.093 s | 552 KB | 11307241 |
| [1210_dp_optimized.rs](1210_dp_optimized.rs) | Rust 1.75 x64 | dp | O(N + P + L) time; see storage analysis | AC | 0.046 s | 184 KB | 11307240 |
