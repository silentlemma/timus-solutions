# 1313. 按对角线顺序输出像素

[Timus 1313](https://acm.timus.ru/problem.aspx?space=1&num=1313) · 难度 34 · implementation

原题创意来自 Stanislav Vasiliev，由 Stanislav Vasiliev 和 Alexander Klepinin 准备，出自 2004 年 3 月 11–16 日在叶卡捷琳堡举行的第八届乌拉尔大学生团体程序设计锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

**当前 Java Accepted 已核对源码。** `1313_implementation_optimized.java` — #11335406: 0.078 s / 412 KB。已核对的字节包含澄清后的注释，可执行代码与易读基础版均保留。

**本次注释移动前的 Java 历史 Accepted。** 优化 Java 源码连同修正后的解析器注释，已由
#11335076 核对：0.125 s / 384 KB。可执行代码未改变。此前 #11303592
（0.093 s / 392 KB）对应注释修正前的源码，保留为独立的历史测量。

## 任务

给定一幅 N × N 的图像（1 ≤ N ≤ 100），按对角线输出它的像素：从左上角开始，一条对角线接一条对角线，每条从
左下端到右上端。顺序见样例。

时间限制：0.5 秒。内存限制：64 MB。

## 输入

整数 N，1 ≤ N ≤ 100，然后 N 行，每行 N 个 1 到 100 的整数。

## 输出

按对角线顺序排列的 N² 个数，以空白分隔。实现选择输出在一行中。

## 评测方式

按词元比较（`tests/tests.json` 的 `judging: tokens`）：恰好 N² 个按要求排序的
像素值；比较时忽略词元间及两端空白。单行只是选用的排版，不是额外的通过条件。

## 样例

### 样例 1

输入：

```
3
5 11 17
23 29 31
37 41 43
```

输出：

```
5 23 11 37 29 17 41 31 43
```

## 解法

第 s 条对角线由行号与列号之和为 s 的格子组成，s 从 0 到 2N − 2。从最低的格子往上走，就是让行号 i 从
min(s, N − 1) 递减到 max(0, s − N + 1)，列号为 s − i。`O(N²)`。

所有版本都保存矩阵或其词元引用，并非常量空间流式遍历。令 I 为输入字节，
T 为保留的像素词元字节，Z 为输出字节，H 为最长输入行，B 为有界缓冲区。
C++ 用 `O(N²+B)` 并流式输出；简单 Go 用 `O(N²+T+Z+B)`，Java 用
`O(N²+T+Z+H+B)`。简单 Python 保存 split 后的词元、引用矩阵及拼接答案；原始 read 缓冲区在 split 后释放。
两个 Rust 版本还保留完整的输入 String。峰值空间 `O(I+N²+Z+B)` 也计入 Python
在 read/split 阶段的临时分配。优化 Go 保存全部输入、fields 和输出，也是
`O(I+N²+Z+B)`。优化 Java 用 `O(N²+B)`，包括字节矩阵及固定缓冲区。
优化 Python 用 `O(N²+H+Z+B)`，包括字节矩阵、当前行及 split、有界颜色表
和字节答案。通常颜色数字宽度有界时均为 `O(N²)`；含输入输出字节处理的时间
为 `O(I+N²+Z)`。

注意事项：

- 右下半部分的对角线较短，并且到不了第 0 行，所以下界是 max(0, s − N + 1)（测试 04）；
- N = 1 时只有一个像素（测试 02）。

## 优化解法

**Java 历史测量。** 优化 Java 用手工数字解析和扁平 byte 矩阵替代 `StringTokenizer` 与 String
矩阵，并把数字写入 1 KB 输出缓冲区。精确源文件的配对 Accepted：基础
#11284908 `0.078 s / 1176 KB`，优化 #11303592 `0.093 s / 392 KB`。
内存降低，但该次运行更慢。对角线遍历不变。

优化 Python 用 bytearray 矩阵，每种颜色文本仅构造一次，并拼接字节答案。
精确源文件的配对 Accepted：基础 #11284907 `0.046 s / 1892 KB`，优化
#11303739 `0.062 s / 484 KB`。该次运行内存更少、时间更多。

### 新的已通过版本

以下版本使用统一的[排名标准](../../RATING_CRITERIA.md)，并具有精确源码的 Accepted 证据。此前的性能讨论记录历史提交及快照，不构成另一套现行准入规则。有意义的简单版本及此前不同的实现均保留。

`1313_implementation_optimized.go`。基础版已用 Scanner、像素字符串及
strings.Join，并未使用 fmt。新版用 ioutil.ReadAll/bytes.Fields 读入全部输入，
仅解析 N，通过扁平像素词元切片索引并把词元字节追加到单个输出缓冲区。
像素不转为数值，遍历不变。

Accepted #11328649 (Go 1.14 x64): **0.001 s / 1248 KB**. 历史对照: `1313_implementation.go` (Go 1.14 x64) — 0.046 s / 1352 KB (#11303290).

`1313_implementation_optimized.rs`。仅 N 从通用字符串解析改为
parse_integer::<usize>；合法 N 为正数。两个版本的像素仍为借用 &str，保留
整份输入 String、嵌套引用矩阵、输出引用向量和 join。通用解析器的负数分支
在本题中不使用。

Accepted #11328537 (Rust 1.75 x64): **0.015 s / 580 KB**. 历史对照: `1313_implementation.rs` (Rust 1.75 x64) — 0.031 s / 588 KB (#11284910).

## 各语言说明

- 所有版本均把 N 解析为整数。简单 Go、Java、Python、两个 Rust 及优化 Go
  仅将像素按文本保留；C++ 和优化 Java/Python 把像素解析为数值。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1313_implementation.cpp](1313_implementation.cpp) | G++ 13.2 x64 | implementation | O(N^2) | AC | 0.015 s | 244 KB | 11284904 |
| [1313_implementation.go](1313_implementation.go) | Go 1.14 x64 | implementation | O(N^2) | AC | 0.046 s | 1352 KB | 11303290 |
| [1313_implementation.java](1313_implementation.java) | Java 1.8 | implementation | O(N^2) | AC | 0.078 s | 1176 KB | 11284908 |
| [1313_implementation.py](1313_implementation.py) | Python 3.12 x64 | implementation | O(N^2) | AC | 0.046 s | 1892 KB | 11284907 |
| [1313_implementation.rs](1313_implementation.rs) | Rust 1.75 x64 | implementation | O(N^2) | AC | 0.031 s | 588 KB | 11284910 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1313_implementation_optimized.java](1313_implementation_optimized.java) | Java 1.8 | implementation | O(N^2) | AC | 0.078 s | 412 KB | 11335406 |
| [1313_implementation_optimized.py](1313_implementation_optimized.py) | Python 3.12 x64 | implementation | O(N^2) | AC | 0.062 s | 484 KB | 11303739 |
| [1313_implementation_optimized.go](1313_implementation_optimized.go) | Go 1.14 x64 | implementation | O(N^2) | AC | 0.001 s | 1248 KB | 11328649 |
| [1313_implementation_optimized.rs](1313_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(N^2) | AC | 0.015 s | 580 KB | 11328537 |
