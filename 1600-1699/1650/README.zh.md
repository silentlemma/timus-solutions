# 1650. 亿万富翁

[Timus 1650](https://acm.timus.ru/problem.aspx?space=1&num=1650) · 难度 174 · segment_tree

原题作者 Pavel Atnashev，出自 NEERC 2008 东部分区四分之一决赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

n 位财富已知的亿万富翁起初在给定的城市。m 天中他们会旅行：第 d 天的行程晚上出发、次日早上到达，所以
从第 d + 1 天起生效。对每个城市，统计其亿万富翁财富总和严格高于所有其他城市的天数，并按名称排序列出
至少有一天这样的城市。

时间限制：3秒。内存限制：64MB。

## 输入

n（1 ≤ n ≤ 10000），然后 n 行“姓名 城市 财富”（财富在 1 到 10¹¹ 之间）。然后是 m
和 k（1 ≤ m ≤ 50000，0 ≤ k ≤ 50000），以及按天非递减排列的 k 行“天 姓名 目的城市”
（1 ≤ 天 ≤ m − 1），每人每天最多旅行一次。姓名和城市至多 20 个拉丁字母，区分大小
写。

## 输出

每个至少领先一天的城市输出“城市 天数”，按普通字符顺序（ABC…Zabc…z）排列。

## 样例

### 样例 1

输入：

```
3
Ada Alpha 10
Ben Beta 10
Cyd Gamma 5
5 3
1 Cyd Alpha
2 Ada Beta
4 Ben Gamma
```

输出：

```
Alpha 1
Beta 2
```

## 解法

给每个出现过的城市编号，并在城市总财富上维护一棵线段树。每个节点保存其下的最大总和、达到它的叶子数
以及其中一个叶子，于是根节点立刻告诉我们是否有唯一领先的城市以及是哪一个。一次旅行就是两次单点修改：
财富离开一个城市并加入另一个。

两个旅行日之间领先者不变，所以按段计数：在执行第 d 天的行程之前，当前领先者（若唯一）获得从上次计数到
第 d 天的天数；最后一次行程之后获得到第 m 天为止的天数。总和可达 10¹⁵，要用 64 位。C 个城市时为
`O((n+k)log(C+1))`。

易错点：

- 最高处平局意味着那天无人领先（测试 03），所以输出可能完全为空；
- 第 d 天的行程仍把第 d 天留给原来的城市；
- 顺序按字符编码，所以大写开头的名称排在所有小写名称之前（测试 05）。

设C为实际出现的不同城市数，C0为初始数，I为输入字节数。教学版先收集所有行程，再按C建树；含名称排序，期望时间O(I+(n+k)log(C+1))，空间O(n+k+C)条记录加保留输入/名称/输出。总财富为正，未用的零值叶不可能胜出。财富和≤10^15，城市编号<60000，天数≤50000。

流式树预留S片叶，S是≥C0+k的最小二次幂。S≤65536，但反复在少量城市间移动时C仍可很小。自底向上建树O(S)，每次移动至多两次O(log(S+1))更新，提前停止不改最坏上界。含排序，期望时间O(I+n+S+k·log(S+1)+C·log(C+1))，空间O(n+C+S)记录加名称/输出。仅写log C会隐藏预留树的构建和真实高度。哈希表界为期望而非确定最坏情况。

## 评测方式

仓库使用`judging: tokens`：城市/天数对须精确匹配大小写、数字拼写及排序。忽略空白布局，不强制换行。零天城市省略；从未有唯一领先者时应为零词元。额外/缺失对、错误大小写、计数前导零及城市乱序失败。同日行程在次晨共同生效，逐次更新的中间状态不获天数。目的地等于当前城市则总额不变。独立基准逐日模拟、直接求和，不用树、堆或事件区间公式。原发布样例保留为09。生成器集合在种子洗牌/选择前排序，已用不同PYTHONHASHSEED进程验证同参数输出。

## 优化解法

C++/Go/Java/Python流式树用最大值和唯一城市编号（平局-1）替代教学版重数数组。自底向上构建；(最大值,领先者)不变可安全停止上溯。虽不保存行程，树仍按S分配而非真实C。Go用Scanner词，Java用BufferedReader行内词，流式Python要求每行一记录。C++用21字节名称键及完整strcmp判等/排序，哈希碰撞不会合并名字。#11326653为0.187秒/8912KB，教学#11304018为0.125秒/20700KB：内存低，显示时间高。旧0.187秒/10156KB为历史。

`1650_segment_tree_parsing_optimized.go`仅把where和days数组改int32。Person.city、字典城市ID、day/today、计数器、size、树索引仍为Go int；财富及best仍int64。至多65536叶及50000天适合int32。专用输出处理实际传入的string、int。#11328883为0.093秒/15588KB；前版#11307269为0.093秒/18224KB：显示时间相同，内存约少14.46%，不要求30%提升。

`1650_greedy.py`使用惰性最大堆和当前城市总额频率表。(-wealth,city)打包为整数，city<60000容于低16位，负键同样正确。删除过期最大项；返回后有效重复项不会制造平局，因为频率数城市。堆长>3C+1024则重建，限制存量并摊还清理。期望/摊还时间O(I+(n+k)log(C+1)+C log(C+1))，空间O(n+C+1024)记录加名称/输出。逐行读取，以处理部分写入的循环输出完整字节答案，再_exit(0)。所选#11327774为0.39秒/14828KB，当前源码经换行规范化比较验证，不是新声称的逐字节精确收据。教学Python为1.062秒/27776KB；保留流式树#11307267为1.046秒/16232KB，是另一指标对。

### 实测改进

以下降低比例仅描述注明的历史基础/版本对，不是准入规则。负值表示测得开销增加。新版Go比直接前版内存少约14.46%，显示时间相同；其准入依据当前排名，不要求30%提升。不组合不同运行指标。
- `1650_segment_tree_optimized.cpp`：时间减少 -49.60%；内存减少 +56.95%；基础版：`1650_segment_tree.cpp`。

- `1650_segment_tree_optimized.go`: 时间降低 +45.61%; 内存降低 +1.04%; 基础版本: `1650_segment_tree.go`.

- `1650_segment_tree_optimized.java`: 时间降低 -15.27%; 内存降低 +46.58%; 基础版本: `1650_segment_tree.java`.

- `1650_segment_tree_optimized.py`: 时间降低 +1.51%; 内存降低 +41.56%; 基础版本: `1650_segment_tree.py`.

## 各语言说明

教学C++/Go保留行程数组和映射；Java还保留输入StringBuilder/StringTokenizer及装箱映射，Rust保留原始String及借用名称/行程记录，Python保留完整字节词元和引用切片。流式版以人物记录替代home/wealth双表，但名称、映射、S规模数组和输出仍在。Python堆的打包键是任意精度整数，不是固定64位；财富和适合64位，打包键可需约66个数值位。名称至多20个ASCII字母，字节/strcmp/Java String排序一致。

各族遵循统一[排名规则](../../RATING_CRITERIA.md)，含严格低于1024KB仅时间、精确编译器小样本参考及刻度。本题当前版本均超过1024KB，须两项。优化C++通过前15%，Java和Python堆通过前十；Rust基础版和新版Go通过小样本比较。教学版为清晰正确保留，不要求速度目标。旧Go #11307269及流式Python #11307267星号保留：Go内存18224KB超过小样本上限18220.60KB，Python时间45/49不能通过两规则。星号不表示第一名要求。新Go #11328883的15588KB与Python堆#11327774达标，无星。不存在以提升30%准入的规则。十一份源码及Accepted/编译器/时间/内存对均保留。

## 解答

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1650_segment_tree.cpp](1650_segment_tree.cpp) | G++ 13.2 x64 | segment_tree | Expected O(I+(n+k)log(C+1)); O(n+k+C) records plus retained input/names/output | AC | 0.125 s | 20700 KB | 11304018 |
| [1650_segment_tree.go](1650_segment_tree.go) | Go 1.14 x64 | segment_tree | Expected O(I+(n+k)log(C+1)); O(n+k+C) records plus retained input/names/output | AC | 0.171 s | 18416 KB | 11288517 |
| [1650_segment_tree.java](1650_segment_tree.java) | Java 1.8 | segment_tree | Expected O(I+(n+k)log(C+1)); O(n+k+C) records plus retained input/names/output | AC | 0.203 s | 27324 KB | 11288519 |
| [1650_segment_tree.py](1650_segment_tree.py) | Python 3.12 x64 | segment_tree | Expected O(I+(n+k)log(C+1)); O(n+k+C) records plus retained input/names/output | AC | 1.062 s | 27776 KB | 11288518 |
| [1650_segment_tree.rs](1650_segment_tree.rs) | Rust 1.75 x64 | segment_tree | Expected O(I+(n+k)log(C+1)); O(n+k+C) records plus retained input/names/output | AC | 0.046 s | 13036 KB | 11304019 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1650_segment_tree_optimized.cpp](1650_segment_tree_optimized.cpp) | G++ 13.2 x64 | segment_tree | Expected O(I+n+S+k log(S+1)+C log(C+1)); O(n+C+S) records plus names/output | AC | 0.187 s | 8912 KB | 11326653 |
| [1650_segment_tree_optimized.go](1650_segment_tree_optimized.go) \* | Go 1.14 x64 | segment_tree | Expected O(I+n+S+k log(S+1)+C log(C+1)); O(n+C+S) records plus names/output | AC | 0.093 s | 18224 KB | 11307269 |
| [1650_segment_tree_optimized.java](1650_segment_tree_optimized.java) | Java 1.8 | segment_tree | Expected O(I+n+S+k log(S+1)+C log(C+1)); O(n+C+S) records plus names/output | AC | 0.234 s | 14596 KB | 11307271 |
| [1650_segment_tree_optimized.py](1650_segment_tree_optimized.py) \* | Python 3.12 x64 | segment_tree | Expected O(I+n+S+k log(S+1)+C log(C+1)); O(n+C+S) records plus names/output | AC | 1.046 s | 16232 KB | 11307267 |
| [1650_greedy.py](1650_greedy.py) | Python 3.12 x64 | greedy | Expected/amortized O(I+(n+k)log(C+1)+C log(C+1)); O(n+C+1024) records plus names/output | AC | 0.39 s | 14828 KB | 11327774 |
| [1650_segment_tree_parsing_optimized.go](1650_segment_tree_parsing_optimized.go) | Go 1.14 x64 | segment_tree, parsing | Expected O(I+n+S+k log(S+1)+C log(C+1)); O(n+C+S) records plus names/output | AC | 0.093 s | 15588 KB | 11328883 |

\* Accepted；尚未达到 [RATING_CRITERIA.md](../../RATING_CRITERIA.md) 中的排名目标，可继续优化。
