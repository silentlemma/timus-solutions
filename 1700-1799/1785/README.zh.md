# 1785. 按怪物数量命名军团

[Timus 1785](https://acm.timus.ru/problem.aspx?space=1&num=1785) · 难度 16 · implementation

原题为民间流传的题目，出自 2010 年乌拉尔地区团体程序设计竞赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

**当前已验证的 Accepted。** 修改后的文件已有各自源码匹配的 Accepted：`1785_implementation.cpp` — #11334960, 0.015 s / 364 KB; `1785_implementation.go` — #11334925, 0.031 s / 1088 KB; `1785_implementation.java` — #11334959, 0.125 s / 1576 KB; `1785_implementation.py` — #11334933, 0.093 s / 432 KB; `1785_implementation.rs` — #11334958, 0.031 s / 216 KB; `1785_implementation_optimized.go` — #11334926, 0.031 s / 840 KB。表格中的时间和内存均取自同一次列明的提交。下方标为历史的比较与排名属于旧提交，不能覆盖当前表格。易读的基础版本均保留。

**当前排名检查（保存的榜单）。** 已覆盖语言：cpp, go, java, python, rust。低于 1024 KB 时不比较内存；达到或超过该值时同时检查时间和内存。若其他源码覆盖该语言，教学基础版无论速度如何均保留。

## 任务

某游戏用一个词而不是数字来表示军队规模：1–4 为 "few"，5–9 为 "several"，10–19 为 "pack"，20–49 为 "lots"，
50–99 为 "horde"，100–249 为 "throng"，250–499 为 "swarm"，500–999 为 "zounds"，1000 及以上为 "legion"。
给定怪物数量，输出对应的词。

时间限制：1.0 秒。内存限制：64 MB。

## 输入

n（1 ≤ n ≤ 2000）。

## 输出

n 对应的词。

## 评测方式

恰好输出九个名称中的一个小写单词。测试精确比较词元，忽略周围空白；拼写和大小写必须一致，多余或缺失词元均不接受。答案唯一，无数值容差。

## 样例

### 样例 1

输入：

```
249
```

输出：

```
throng
```

### 样例 2

输入：

```
500
```

输出：

```
zounds
```

## 解法

按降序保存九个下界：1000、500、250、100、50、20、10、5、1。跳过大于 n 的下界，首个剩余下界对应唯一包含 n 的区间，其单词就是答案。由于 n≥1，最后一个下界必定匹配，数组下标保持在 0..8。

至多跳过八个下界并选一个词，固定九个区间下时间及算法状态均为 O(1)。Python 与 Rust 读取完整物理输入，因此按输入长度 I 另需 O(I) 空间；优化 Python 也读取完整输入。优化 Go 改用两个固定的 4096 字节缓冲区。这些是输入处理差异，不是新的分类算法。

自编样例 249 是最后一个 throng，500 是第一个 zounds。下界属于较大类别：5 为 several，250 为 swarm，1000 为 legion。1000..2000 全部为 legion。独立地按升序枚举区间，对全部 2000 个合法值核对实际 Python 基础函数和拦截输入、输出及退出的未改动优化 Python 分支程序；原生 MAIN 与解析器执行另行测试。测试覆盖全部八次类别转换的两侧及输入域端点。

## 优化解法

**历史测量。** 五份可读基础源码全部保留。优化 C++ 使用相同的九项表，只把 iostream 换成 scanf/puts：Accepted #11303636 为 0.015 s / 116 KB，基础 #11303506 为 0.015 s / 376 KB。Java 同样保留表，用 System.in 逐字节解析替代 Scanner：#11303777 为 0.093 s / 340 KB，基础 #11303507 为 0.125 s / 1600 KB。

**历史测量。** Go 用递减 switch 条件替代并行阈值和名称数组。os.Stdin.Read 解析一个整数，os.Stdout.Write 输出单词及换行，复用输出缓冲前处理部分写入；输入输出各有固定 4096 字节缓冲。精确源码 Accepted #11328304 为 0.015 s / 820 KB，基础 #11289797 为 0.031 s / 1080 KB。

**历史测量。** Python 用相同递减条件，刷新 stdout 后调用 os._exit(0)，跳过常规解释器清理。分类仍为 O(1)，九个单词拼写不变，不保证可移植的计时收益。现有唯一优化文件未改动。选定 CPython 3.12 Accepted #11327034 为 0.078 s / 704 KB，基础 #11289798 为 0.093 s / 424 KB：更快但内存更多。独立历史 PyPy 3.10 Accepted #11325075 为 0.14 s / 196 KB：更慢但比该基础更省内存。指标必须各自配对，表中采用 CPython 而非旧 PyPy。

## 各语言说明

当前[标准](../../RATING_CRITERIA.md) 对所有语言族采用前十或前 15%；本次提交内存低于 1024 KB 时只看时间。同一精确编译器有 1–10 份外部提交时，使用规定的稀疏参考，时间取相对容许值与一个显示刻度中较大者。排除快于 0.015 s 的外部时间。不存在额外第一名、保留星号或改进 30% 的准入条件。

**历史测量。** 缓存中 C++ 有 502 个对手，两份源码时间均为 1/503。Go 有 20 个，优化版时间 1/21 通过；基础版内存 20/21 不通过，无须用其覆盖快速实现。Java 有 1297 个，优化版时间 14/1298 进入前 15%，基础版两项均不通过。Python 此前语言族有 581 个（523 CPython、58 PyPy），选定 CPython 时间 18/582 通过前 15%，基础版 248/582 未通过。这是语言族名次，并非 581 个精确 CPython 对手。优化 Python 内存 704 KB，因此不检查其内存名次 494/582，也不需要星号。历史 PyPy 时间 566/582、内存 2/582 仅对应那次旧运行。

Rust 有四个精确编译器对手，第三参考 #11188401 为 0.015 s / 456 KB，加一个刻度后的有效时间限为 0.031 s。唯一 Rust 源码 #11334958 为 0.031 s / 216 KB 仅按时间通过，同时覆盖易读与快速实现，不需复制优化文件。以上为缓存快照，非实时排名，也不改变 Accepted 指标。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1785_implementation.cpp](1785_implementation.cpp) | G++ 13.2 x64 | implementation | O(1) | AC | 0.015 s | 364 KB | 11334960 |
| [1785_implementation.go](1785_implementation.go) | Go 1.14 x64 | implementation | O(1) | AC | 0.031 s | 1088 KB | 11334925 |
| [1785_implementation.java](1785_implementation.java) | Java 1.8 | implementation | O(1) | AC | 0.125 s | 1576 KB | 11334959 |
| [1785_implementation.py](1785_implementation.py) | Python 3.12 x64 | implementation | O(1) | AC | 0.093 s | 432 KB | 11334933 |
| [1785_implementation.rs](1785_implementation.rs) | Rust 1.75 x64 | implementation | O(1) | AC | 0.031 s | 216 KB | 11334958 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1785_implementation_optimized.cpp](1785_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(1) | AC | 0.015 s | 116 KB | 11303636 |
| [1785_implementation_optimized.java](1785_implementation_optimized.java) | Java 1.8 | implementation | O(1) | AC | 0.093 s | 340 KB | 11303777 |
| [1785_implementation_optimized.go](1785_implementation_optimized.go) | Go 1.14 x64 | implementation | O(1) | AC | 0.031 s | 840 KB | 11334926 |
| [1785_implementation_optimized.py](1785_implementation_optimized.py) | Python 3.12 x64 | implementation | O(1) | AC | 0.078 s | 704 KB | 11327034 |
