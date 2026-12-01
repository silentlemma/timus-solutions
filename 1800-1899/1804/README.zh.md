# 1804. 机枪手队的淘汰赛

[Timus 1804](https://acm.timus.ru/problem.aspx?space=1&num=1804) · 难度 411 · implementation

原题作者 Alex Samsonov，出自 NEERC 2010 东部分区赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

两队进行一场主场和一场客场比赛。总进球多者晋级；总进球相同时，在对方球场进球多者晋级；若仍相同则抽签决定。一场比赛中一队最多进 30 球。
给定第一场比赛，求机枪手队在第二场中为保有晋级机会至少需要进几球，以及进球最多为几个时对手仍有晋级机会。

时间限制：0.5秒。内存限制：64MB。

## 输入

t（1 ≤ t ≤ 200），然后是 t 行形如 "The Machinegunners played where game, scored x goals, and conceded y goals." 的句子，其中 where 为 home 或 away，0 ≤ x, y ≤ 30。

## 输出

每行输出两个数。

## 评测方式

按空白分词作字面比较，每个输入比赛恰两个答案，保持输入顺序，无数量标题。空白/换行可不同，符号/前导零不数值归一化。总进球和客场都相同时抽签，两个结果都可能。

## 样例

### 样例 1

输入：

```
2
The Machinegunners played away game, scored 4 goals, and conceded 7 goals.
The Machinegunners played home game, scored 4 goals, and conceded 7 goals.
```

输出：

```
3 30
4 30
```

## 解法

五份教学版枚举第二场全部(g,o)∈0..30。先比总数x+g、y+o，只有相等再比客场：首场主场时g对y，否则x对o。首个不同指标胜则能晋级、负则能淘汰，全相同两者皆可。存在晋级的最小g和存在淘汰的最大g就是答案，源码字典序二元组与此等价，两种比较都包括相等。

自编例固定首场4:7只换场地。首场客场时次场3:0总数7:7，我们客场4比0胜，最低3；首场主场时客场3比7负，需4。两种场地次场30:30仍按原差距输，答案3 30和4 30。

一般上限G的算术时间O(t(G+1)²)，每组工作状态O(1)。固定G=30则表中O(t)。扫描O(I)输入字节，固定句子含换行≤77字节，t=200时完整输入≤15404字节。我们30对手0总能保晋级机会，我们0对手30总能保淘汰机会，完全平局仍可抽签；故不会输出−1，边界0..30，总数0..60。

I/O空间不同：基础C++/Go单行有界、流式输出，相对t为O(1)。两份Java逐行读但StringBuilder输出O(t)。基础Python保完整输入/行和O(t)输出，O(I+t)；紧凑Python逐行但保O(t)输出和Join。基础Rust有输入/输出String，O(I+t)。紧凑C++行256字节，紧凑Go/Rust固定256输入、2048输出。每行答案含两个分隔符最多6字节，200行≤1200<2048，算术状态常数，数组不增长。

独立验证将阈值闭式公式与分阶段比较总数/客场/抽签交叉检查，涵盖全部1922首场状态及每个状态全部961次场比分；十个合法批次在每份完整程序上覆盖全首场域，另含最大输出/EOF。

## 优化解法

固定g增加o不改善我方：总数先变差，平局时客场不能挽救。因此存在晋级o等价于o=0可行，存在淘汰o等价于o=30可行。紧凑程序遍历31个g、各两次比较，共62次而非31×31对；完全相同仍保两个可能。变动G时O(t(G+1))，固定G=30时O(t)，算术空间常数。

紧凑C++用fgets/sscanf、256字节行及固定模板。紧凑Java/Python逐行读，固定词下标3、6、10代表场地/进球/失球，基础版收集数字词；home/away都是4字母。紧凑Go用原生标准句柄及256补充缓冲读词/数；Rust用CRT/POSIX read/write和C入口。有界输出容纳完整结果，循环完成部分写入。源码及有意义注释不变。

Rust当前教学#11328308为0.031秒/268KB，紧凑#11314666为0.031秒/44KB，显示时间相同，不是0.015对0.031；内存减少。其余表保各自Accepted源码和配对测量，较少比较不单独证明评测提速可重复。

## 各语言说明

共同[标准](../../RATING_CRITERIA.md)：前10或前15%，低于1024KB只看时间，1–10精确编译器对手用规定参考/相对一刻度较大限值，排除快于0.015秒的外部结果。以下为缓存。

C++24当前对手，两版时间1/25通过、低于1024KB。Go无当前，回退一个Go1.3：基础时间1/2内存2/2、紧凑1/2与1/2按普通排名通过，稀疏精确规则不适用于旧版回退。Java17对手：基础时间10/18但内存14/18未过，紧凑2/18、9/18两项过。

CPython九个精确对手、17语言族中另8PyPy；第三#11125340，0.078秒/936KB，时间上限max(0.08970,0.093)=0.093秒。基础0.14秒/552KB未过，紧凑0.078秒/420KB只看时间通过。保留教学版。

Rust即使语言回退仍无外部对手，数值名次未知。未变紧凑Rust/C++均有精确Accepted绑定；独立人工记录验证算法等价、全部有界输入、缓冲/输出并单独关闭定性覆盖，不是第一名或数值通过。原历史星号保留并解释，未知排名和定性批准不自动修改标记。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1804_implementation.cpp](1804_implementation.cpp) | G++ 13.2 x64 | implementation | O(t) | AC | 0.015 s | 364 KB | 11328305 |
| [1804_implementation.go](1804_implementation.go) | Go 1.14 x64 | implementation | O(t) | AC | 0.015 s | 1216 KB | 11289992 |
| [1804_implementation.java](1804_implementation.java) | Java 1.8 | implementation | O(t) | AC | 0.14 s | 2548 KB | 11328306 |
| [1804_implementation.py](1804_implementation.py) | Python 3.12 x64 | implementation | O(t) | AC | 0.14 s | 552 KB | 11328307 |
| [1804_implementation.rs](1804_implementation.rs) | Rust 1.75 x64 | implementation | O(t) | AC | 0.031 s | 268 KB | 11328308 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1804_implementation_optimized.cpp](1804_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(t) | AC | 0.015 s | 116 KB | 11314652 |
| [1804_implementation_optimized.go](1804_implementation_optimized.go) | Go 1.14 x64 | implementation | O(t) | AC | 0.015 s | 336 KB | 11314653 |
| [1804_implementation_optimized.java](1804_implementation_optimized.java) | Java 1.8 | implementation | O(t) | AC | 0.093 s | 1088 KB | 11314657 |
| [1804_implementation_optimized.py](1804_implementation_optimized.py) | Python 3.12 x64 | implementation | O(t) | AC | 0.078 s | 420 KB | 11314659 |
| [1804_implementation_optimized.rs](1804_implementation_optimized.rs) \* | Rust 1.75 x64 | implementation | O(t) | AC | 0.031 s | 44 KB | 11314666 |

\* Accepted；保留历史标记：Rust没有可比对手，数值排名未知。单独的个体算法审查关闭定性覆盖。
