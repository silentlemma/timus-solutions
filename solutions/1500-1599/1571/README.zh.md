# 1571. 翻译

[Timus 1571](https://acm.timus.ru/problem.aspx?space=1&num=1571) · 难度 451 · constructive

原题作者 Sergey Pupyrev，出自 2007 年 10 月 6 日第十二届乌拉尔国立大学程序设计锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

**当前源码验证。** 下方当前解法表已将修改后的文件与源码验证通过的Accepted提交关联。此前关于待提交或历史表项的审查记录描述重新提交前的阶段；其中等待Accepted的说明已由本次验证取代。每行的时间和内存均来自该行列出的同一次提交。独立简单版本为便于理解而保留，不作为优化目标。

## 任务

N ≤ 100 个施工队各说一种语言。一名翻译可以懂任意两种语言。任意两个队都必须能交谈，而且不能有别的队听懂他们
的谈话。输出最少的翻译人数及各自的语言（格式为 `lang1-lang2`），或输出 `Impossible`。

时间限制：1 秒。内存限制：64 MB。

## 输入

首行1 ≤ N ≤ 100。随后N行各含一个队伍语言名：非空、至多十个小写拉丁字母。语言可重复。仓库检查器对译员语言名也要求非空、至多十个小写拉丁字母。

## 输出

翻译人数及其语言对，或 `Impossible`。任何最优的方案都被接受。

## 评测方式

仓库使用语义检查器，接受满足以下条件的任意输出。 检查器要求最少译员数，以及由最多十个小写字母命名的互异语言对。任意两个团队的语言之间，必须能经过其他团队均不使用的语言相连。Impossible 必须与预期可行性一致。

## 样例

### 样例 1

输入:

```
4
english
a
b
c
```

输出:

```
4
english-z
a-z
b-z
c-z
```

## 解法

一队答案为零；两队同语言为零，不同语言为一。N≥3时若语言重复，同语言的另一队能听懂某一对的谈话，故不可行。其余情况有k=N个不同队伍语言。

将语言看作顶点、译员看作无向边。每对队伍需有内部顶点不含其他队伍语言的路径，因此k个队伍顶点在同一连通分量。若其中有h≥1个额外未被队伍使用的语言顶点，连通性至少需k+h−1≥k条边。若至多k−1个译员足够，则h=0且边数恰为k−1，即分量是只含队伍语言的树。k≥3时树有一个非叶队伍顶点，其两条分支间唯一路径经过第三队语言，违反保密。因此任意含额外语言或环的译员图都受k条边下界约束。

选未被使用的中心语言建立星形图即可用k条边达到下界，每对队伍经中心两步沟通。english空闲即可使用，否则选一个或两个字母的空闲名称；共有26+26²=702个，队伍至多占100个。直接边也能达到最优：三队不同语言的三角形同样可行。

设名称长L≤10，固定候选域H=702。有序集合及独立排序版时间O(NL log(N+1))；哈希计数期望O(NL)，大量碰撞的保守界O(N²L)。至多试N+1个候选，部分教学版先创建全部H个名称。语言、集合、输出占O(NL)，物化候选列表或占用表另占O(H)；整段读入另保留O(I)字节。惰性Python避免完整H列表。固定容量原生数组预留100队的最大容量，并非关于可变N的常数空间流式构造。

- 同一语言的两个队不需要翻译，但三个队中有重复语言就不可能（测试 03、05）；
- 某个队本身可能说 english，所以中间语言必须是所有队都不会说的语言（测试 06、08）；
- 其他答案也被接受，例如三个队时用三对直接翻译构成三角形，所以检查器检验保密性。

## 优化解法

`1571_constructive_optimized.java`以缓冲FastInput替代Scanner读取正计数和小写语言词。HashSet判重、空闲中心搜索及StringBuilder输出仍为同一构造。下方指标属之前Accepted快照，此注释修订需自身Accepted。

与 `1571_constructive.java` 相比：时间 0.156 s → 0.078 s；内存 1712 KB → 668 KB。

`1571_constructive_optimized.py`. 保留重复语言分支及经无团队使用语言的最小星形构造。逐个生成一/二字母候选，不分配全部 702 个或导入 string。n<=100 保证可找到未用名。语言记号保留为字节，逐边输出并先 flush 文本计数以保持顺序。仍留全部切分输入及语言集合：O(I) 空间，非常量。名字有界、字母表固定下 O(n) 时间，保留简单字符串版。

与 `1571_constructive.py` 相比：时间 0.078 s → 0.125 s；内存 548 KB → 212 KB。

独立C++、Go、Rust排序至多100条零结尾11字节名称记录，相邻判重，再用702项占用表选空闲中心。O(NL log(N+1))排序以有界记录替代哈希表与候选列表，不改变最小数量构造。C++/Rust用C运行时输入输出，Go用标准句柄。保留全部有意义教学版及独立Java/Python。

当前指标证据中独立优化Java达标，简单Java未达快速目标；简单Python达标，独立字节PyPy未达时间目标，其内存低于1024KB故只比时间。未改C++/Rust排序版仍有达标精确源码覆盖。Go排序版有绑定源码的定性批准，无合格数值名次。保留全部简单版，移除独立教学Java/Python星号，保留优化PyPy时间未达与Go数值未定标记。

## 各语言说明

采用统一[排名标准](../../RATING_CRITERIA.md)：五个语言族均为前十或前 15%，内存低于 1024 KB 时仅比较时间。同一编译器有 1–10 个合格对手时，以第一/第二/第三参考及 15% 容差替代排名，时间至少允许一个显示刻度。对手低于 0.015 s 的运行在选择样本前排除；候选本身低于 0.015 s 则按 0.015 s 比较。并列共享名次。30% 改善或单独的语言第一名目标已不是准入路径。

保留2026年11月18日旧快照比较：之前优化Java时间1/18、内存4/18，优化PyPy分别18/18与1/18。当前准入采用上述共同规则及各源码证据，包括待Accepted注释修订。

待精确源码Accepted：五份简单`1571_constructive`及`1571_constructive_optimized.java`仅修正说明注释。私密谈话可使用直接译员，未被使用的中心是充分最优构造而非必要条件。可执行语句未改；六行指标对及ID仍属之前Accepted字节，修订需新凭据，包括达标简单Python与优化Java，不在文件间转移指标。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1571_constructive.cpp](1571_constructive.cpp) | G++ 13.2 x64 | constructive | O(N log N) | AC | 0.015 s | 420 KB | 11333886 |
| [1571_constructive.go](1571_constructive.go) | Go 1.14 x64 | constructive | O(N) | AC | 0.046 s | 1132 KB | 11333346 |
| [1571_constructive.java](1571_constructive.java) | Java 1.8 | constructive | O(N) | AC | 0.125 s | 1704 KB | 11333888 |
| [1571_constructive.py](1571_constructive.py) | Python 3.12 x64 | constructive | O(N) | AC | 0.078 s | 544 KB | 11333499 |
| [1571_constructive.rs](1571_constructive.rs) | Rust 1.75 x64 | constructive | O(N) | AC | 0.015 s | 444 KB | 11334006 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1571_constructive_sorting.cpp](1571_constructive_sorting.cpp) | G++ 13.2 x64 | constructive, sorting | O(N log N) | AC | 0.015 s | 128 KB | 11315139 |
| [1571_constructive_sorting.go](1571_constructive_sorting.go) \* | Go 1.14 x64 | constructive, sorting | O(N log N) | AC | 0.015 s | 304 KB | 11315142 |
| [1571_constructive_sorting.rs](1571_constructive_sorting.rs) | Rust 1.75 x64 | constructive, sorting | O(N log N) | AC | 0.031 s | 48 KB | 11315152 |
| [1571_constructive_optimized.java](1571_constructive_optimized.java) | Java 1.8 | constructive | O(N) | AC | 0.109 s | 660 KB | 11333890 |
| [1571_constructive_optimized.py](1571_constructive_optimized.py) \* | PyPy 3.10 x64 | constructive | O(n) under bounded names; O(I) space | AC | 0.125 s | 212 KB | 11325488 |

\* Accepted。优化PyPy未达共同时间目标，低于1024KB的内存不比较。优化Go无合格数值比较，有绑定源码的定性批准但不建立数值名次，保留既有未定标记。
