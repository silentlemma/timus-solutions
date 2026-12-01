# 1023. 选择让后手获胜的每步上限

[Timus 1023](https://acm.timus.ru/problem.aspx?space=1&num=1023) · 难度 218 · games, number_theory

原题出自 2000 年 10 月 7 日斯维尔德洛夫斯克州第二届中学生团体程序设计竞赛。 原题作者：Leonid Volkov。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

**当前源码验证。** 下方当前解法表已将修改后的文件与源码验证通过的Accepted提交关联。此前关于待提交或历史表项的审查记录描述重新提交前的阶段；其中等待Accepted的说明已由本次验证取代。每行的时间和内存均来自该行列出的同一次提交。独立简单版本为便于理解而保留，不作为优化目标。

## 任务

两名玩家轮流从一堆 `K` 颗纽扣中取走 1 到 `L` 颗；取到最后一颗的人获胜。先手已选定 `K`
（`3 ≤ K ≤ 10^8`），现在后手选择 `L`，要求 `2 ≤ L < K`。求最小的 `L`，使后手无论先手怎样走都能获胜；
若不存在则输出 0。

时间限制：2 秒。内存限制：64 MB。

## 输入

`K`。

## 输出

最小的必胜 `L`，或 0。

## 评测方式

精确比较答案词元，空白排版无关。

- `1023_games_number_theory_optimized.java` (Java 1.8): 14个仓库测试.

- `1023_games_number_theory_optimized.py` (PyPy 3.10 x64): 14个仓库测试; 1003个额外精确源码比较.

## 样例

### 样例 1

输入：

```
8
```

输出：

```
3
```

### 样例 2

输入：

```
35
```

输出：

```
4
```

## 解法

每次可取 `1..L` 枚时，轮到行动者的必败状态恰为 `L + 1` 的倍数，
包括空堆。从正倍数出发，每种合法操作都到达非倍数；从非倍数出发，
取走其除以 `L + 1` 的余数即可留下倍数，此操作合法且不超过当前枚数。
由归纳可证结论。因此后手能保证获胜，当且仅当 `(L + 1)` 整除 `K`。

求最小的约数 `d ≥ 3`，答案为 `L = d − 1`。`d = K` 总合法，所以正确输入
不会得到零。简单版本依次检查整数 `3..sqrt(K)`。如果都不整除，
大于平方根的约数所对应的较小因子只能是 1 或 2；于是只需考虑
整数且不小于 3 的 `K/2`，否则取 `K`。尤其 `K = 4` 应取 `d = 4`，不能取 2。
首个找到的约数最小，故答案正确。时间 `O(sqrt(K))`，辅助空间 `O(1)`。
五份原始 Accepted 基线逐字节保留。

## 优化解法

保留最小合法因子的证明：答案为 `d - 1`，`d >= 3` 是 `K` 的最小因子。
先检查 3、4、5；剩下的小候选与 30 互素，用间隔 `(4,2,4,2,4,6,2,6)`
枚举。到 `sqrt(K)` 仍无因子时，偶数用 `K/2`，否则用 `K`。Python 每个
循环回边最多检查四个候选，保持顺序和所有停止条件。这只描述循环结构；
没有独立基准证明 JIT 开销改善。基础 Python 提交使用 CPython，此替代版
使用 PyPy，因此记录总时间包含不同运行时。Java 保留紧凑奇因子扫描。
最坏时间 `O(sqrt(K))`、常数数值状态；此前 1003 次独立因子检查是历史
功能证据。Python 注释改为客观说明展开，可执行 AST 不变。新注释修订等待
精确源码的新 Accepted；表中保留上一修订 #11309754 的指标。

- `1023_games_number_theory_optimized.java`: 0.109 s / 392 KB; 基础 `1023_games_number_theory.java`: 0.109 s / 1576 KB; 相对变化: 时间 -0.0%, 内存 -75.1%.
- `1023_games_number_theory_optimized.py`: 0.140 s / 280 KB; 基础 `1023_games_number_theory.py`: 0.078 s / 400 KB; 相对变化: 时间 +79.5%, 内存 -30.0%.

`1023_games_number_theory_optimized.rs`. 保留最小可用因子的搜索以及偶数的后备处理。用 d<=K/d 作边界，无需计算 d 的平方。只需保存当前因子和输入值，时间 O(√K)，额外空间 O(1)。 Rust 通过 C 运行库输入输出，避免完整的解码输入输出 String 和 Rust 格式化。简单且已通过评测的源代码保持不变。

与 `1023_games_number_theory.rs` 相比：时间 0.015 s → 0.015 s；内存 220 KB → 56 KB。

## 各语言说明

此前比较使用 2026 年 11 月 18 日快照。当前选择比较组时，在计数之前
排除自己的提交以及低于 0.015 s 的对手；只有自己的时间设 0.015 s 下限。
同值并列，不设提交 ID 或日期门槛，历史配对指标保持不变。

`1023_games_number_theory_optimized.rs`：当前缓存审计通过同语言回退，
与三条合格旧编译器提交比较，确认其时间数值达标；56 KB 内存不比较。
不从内存减少或空历史样本推断准入。

所有语言族统一采用[排名标准](../../RATING_CRITERIA.md)：前十或前 15%，
同一编译器有 1–10 个对手时改用专门比较，内存低于 1024 KB 时只看时间。
星号表示已知未达标的优化版本；不另设第一名或相对基础版本改善 30% 的门槛。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1023_games_number_theory.cpp](1023_games_number_theory.cpp) | G++ 13.2 x64 | games, number_theory | O(sqrt(K)) | AC | 0.015 s | 128 KB | 11278278 |
| [1023_games_number_theory.go](1023_games_number_theory.go) | Go 1.14 x64 | games, number_theory | O(sqrt(K)) | AC | 0.031 s | 1072 KB | 11278279 |
| [1023_games_number_theory.java](1023_games_number_theory.java) | Java 1.8 | games, number_theory | O(sqrt(K)) | AC | 0.109 s | 1576 KB | 11278281 |
| [1023_games_number_theory.py](1023_games_number_theory.py) | Python 3.12 x64 | games, number_theory | O(sqrt(K)) | AC | 0.078 s | 400 KB | 11278280 |
| [1023_games_number_theory.rs](1023_games_number_theory.rs) | Rust 1.75 x64 | games, number_theory | O(sqrt(K)) | AC | 0.015 s | 220 KB | 11278282 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1023_games_number_theory_optimized.java](1023_games_number_theory_optimized.java) | Java 1.8 | games, number_theory | O(sqrt(K)) time; O(1) space | AC | 0.109 s | 392 KB | 11308324 |
| [1023_games_number_theory_optimized.py](1023_games_number_theory_optimized.py) \* | PyPy 3.10 x64 | games, number_theory | O(sqrt(K)) time; O(1) space | AC | 0.109 s | 276 KB | 11331156 |
| [1023_games_number_theory_optimized.rs](1023_games_number_theory_optimized.rs) | Rust 1.75 x64 | games, number_theory | O(√K) | AC | 0.015 s | 56 KB | 11325081 |

\* Accepted；尚未达到排名目标，该版本仍有优化空间。
