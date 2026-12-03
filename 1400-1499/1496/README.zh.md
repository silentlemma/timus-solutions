# 1496. 重复出现的队名

[Timus 1496](https://acm.timus.ru/problem.aspx?space=1&num=1496) · 难度 49 · implementation

原题作者 Sergey Pupyrev，出自 2006 年 10 月 14 日第十三届斯维尔德洛夫斯克州中学生团体程序设计锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

**当前源码验证。** 下方当前解法表已将修改后的文件与源码验证通过的Accepted提交关联。此前关于待提交或历史表项的审查记录描述重新提交前的阶段；其中等待Accepted的说明已由本次验证取代。每行的时间和内存均来自该行列出的同一次提交。独立简单版本为便于理解而保留，不作为优化目标。

## 任务

比赛最后 10 分钟收到 N 次提交（0 ≤ N ≤ 100），每次来自一个由至多 30 个小写字母和数
字组成名字的队伍。按任意顺序输出所有提交超过一次的队伍。

时间限制：1 秒。内存限制：64 MB。

## 输入

第一行是 N。接下来 N 行每行一个队名，长度不超过 30，仅使用 a–z 和 0–9。

## 输出

提交多于一次的队伍，每行一个。

## 检查

仓库检查器按空白分割输出中的队名，并把集合与应有的重复队名比较。每个需要的名字必须恰出现一次；重复、缺失及额外名字均被拒绝。顺序及空白布局不限。没有重复队伍时允许空输出。

## 样例

### 样例 1

输入:

```
8
alpha
beta
alpha
gamma
beta
beta
delta
alpha
```

输出:

```
alpha
beta
```

## 解法

统计每支队伍的提交次数，每个次数大于一的名字恰输出一次。无需保持首次出现顺序，但这样可让输出稳定。C++ 计数文件使用有序 map，其他计数实现使用哈希表。下文分别给出详细的时间和空间界。

令 L <= 30 为最大队名长度、D <= N 为不同队伍数、I 为输入字节数。C++ 使用有序 map，计入字符串比较后的最坏时间为 O(N L log(N+1))。Go、Java、Python、Rust 的计数实现使用哈希表；期望 O(NL) 假设计算哈希后表操作通常为常数时间，O(N²L) 是不依赖碰撞假设的保守上界，并非声称每种运行时都达到它。表及首次出现/输出列表连同名字占 O(DL)。Python、Rust 的全量读取及优化 Go 另保留 O(I) 输入；简单 Python 还保留 O(N) 个记号引用。独立 Python 排序文件使用 O(NL log(N+1)) 字符比较时间与 O(NL + I) 存储，包含全部名字及排序工作区。L 有界，在说明这一前提后才可化为通常仅关于 N 的估计。

注意事项：

- 提交了很多次的队伍也只输出一次（测试 01）；
- 队名是文本，所以 "0" 和 "00" 是不同的队伍（测试 04）；
- 没有重复的队伍时输出为空（测试 02、03、05）。

## 优化解法

优化解法（C++、Java）不保存首次出现的顺序：一读到某队的第二次提交，该队就加入答
案。C++ 立即输出该队；Java 把它追加到 `StringBuilder` 中，最后一次性输出整个答
案。输出顺序与简单解法不同，题目允许这样做。

优化的 C++ 解法用 `scanf` 把名字读入 31 字节的缓冲区，而不是用 `iostream`：
184 KB，而不是 412 KB，时间不变。优化的 Java 解法按 256 字节分块读入，并手工切出
每个最多 30 个字符的队名，而不是使用 `Scanner`：0.093 s，而不是 0.156 s；
428 KB，而不是 3944 KB。

排序队名，每个相邻重复名字只输出一次，无需保留频次字典。通过的提交 11324351 用时 0.093 秒、占用 220 KB；简单版用时 0.062 秒、占用 336 KB。记录的运行时间高于简单版。

### 新的已通过版本

以下版本使用统一的[排名标准](../../RATING_CRITERIA.md)，并具有精确源码的 Accepted 证据。此前的性能讨论记录历史提交及快照，不构成另一套现行准入规则。有意义的简单版本及此前不同的实现均保留。

`1496_implementation_optimized.go`. 保留原有算法和边界处理，用数字及词元转换和可复用输出缓冲区替代 fmt。整个输入保存在字节缓冲区中，以存储输入的空间换取较少的通用输入输出开销。

Accepted #11328561 (Go 1.14 x64): **0.015 s / 992 KB**. 历史对照: `1496_implementation.go` (Go 1.14 x64) — 0.015 s / 1116 KB (#11287228).

待精确源码验证：`1496_implementation_optimized.go` 按结构检查器要求为原有数字常量命名，数值、分支条件及算法未变。Accepted #11328561 和表中指标对应先前源码字节。该文件的覆盖说明指先前已接受的版本；本版本需要新的 Accepted 才能确认当前指标及覆盖。

## 语言说明

优化 C++、Java 在第二次出现时输出或收集队名，因此省掉独立的首次出现列表。优化 Go 保留计数及顺序算法，仅改变输入输出，仍保存完整输入。简单 Python 字典与独立排序文件是不同实现，并非同一个字典优化。当前精确源码审计确认简单 C++、Python、Rust 及所选优化 Go/Java；PyPy 排序替代版仍保留为 Accepted，但低于当前门槛，其标记表示这一点。准入遵循统一[标准](../../RATING_CRITERIA.md)，包括低于 1024 KB 时只比较时间。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1496_implementation.cpp](1496_implementation.cpp) | G++ 13.2 x64 | implementation | O(NL log(N+1)) | AC | 0.015 s | 412 KB | 11287227 |
| [1496_implementation.go](1496_implementation.go) | Go 1.14 x64 | implementation | O(NL) expected; O(N²L) conservative worst | AC | 0.015 s | 1116 KB | 11287228 |
| [1496_implementation.java](1496_implementation.java) | Java 1.8 | implementation | O(NL) expected; O(N²L) conservative worst | AC | 0.156 s | 3944 KB | 11287230 |
| [1496_implementation.py](1496_implementation.py) | Python 3.12 x64 | implementation | O(NL) expected; O(N²L) conservative worst | AC | 0.062 s | 336 KB | 11287229 |
| [1496_implementation.rs](1496_implementation.rs) | Rust 1.75 x64 | implementation | O(NL) expected; O(N²L) conservative worst | AC | 0.031 s | 412 KB | 11287231 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1496_implementation_optimized.cpp](1496_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(NL log(N+1)) | AC | 0.015 s | 184 KB | 11303613 |
| [1496_implementation_optimized.java](1496_implementation_optimized.java) | Java 1.8 | implementation | O(NL) expected; O(N²L) conservative worst | AC | 0.093 s | 428 KB | 11303755 |
| [1496_sorting.py](1496_sorting.py) \* | PyPy 3.10 x64 | sorting | O(NL log(N+1)) | AC | 0.093 s | 220 KB | 11324351 |
| [1496_implementation_optimized.go](1496_implementation_optimized.go) | Go 1.14 x64 | implementation | O(NL) expected; O(N²L) conservative worst | AC | 0.031 s | 976 KB | 11333021 |

\* Accepted；尚未达到 [RATING_CRITERIA.md](../../RATING_CRITERIA.md) 中的排名目标，可继续优化。
