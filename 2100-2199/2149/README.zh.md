# 2149. 把 ASCII 鸽子转成整齐的图案

[Timus 2149](https://acm.timus.ru/problem.aspx?space=1&num=2149) · 难度 148 · implementation

原题作者 Kirill Borozdin，出自 2019 年乌拉尔程序设计团体赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

n 只鸽子排成一排（n 为偶数），每只朝左或朝右，用 ASCII 字符画出。当左半边朝一个方向、右半边朝另一个方向，或者偶数位置的鸽子朝一个方向、奇数位置的朝另一个方向时，这一排就是整齐的。求最少需要转身的鸽子数。时间限制 0.5 秒，内存限制 256 MB。

## 输入

n（2 ≤ n ≤ 100），然后是三行、每行 5n − 1 个字符的鸽子图：朝左的鸽子为 `<@..`、`.OO=`、`./\.`，朝右的为 `..@>`、`=OO.`、`./\.`，相邻鸽子之间用一列点隔开。

## 输出

最少的转身次数。

## 评测方式

tests.json 使用 exact：执行器对双方完整输出应用 rstrip() 后比较。忽略末尾空白，但不忽略开头空白、前导零、额外 token 或不同数字写法。输出唯一最小值的普通十进制整数。

## 样例

### 样例 1

输入：

```
10
..@>...@>...@>...@>...@>...@>...@>...@>...@>.<@..
=OO..=OO..=OO..=OO..=OO..=OO..=OO..=OO..=OO...OO=
./\.../\.../\.../\.../\.../\.../\.../\.../\.../\.
```

输出：

```
4
```

### 样例 2

输入：

```
6
<@.....@>.<@.....@>...@>...@>
.OO=.=OO...OO=.=OO..=OO..=OO.
./\.../\.../\.../\.../\.../\.
```

输出：

```
1
```

## 解法

只需要第一行：鸽子和字符均从 0 编号，鸽子 i 朝左当且仅当位置 5i 上的字符是 `<`。检查四个候选整齐图案，分成两对互为相反的图案。统计与"左半边朝左、右半边朝右"不同的鸽子数；与之相反的图案恰好在其余鸽子上不同，所以需要 n 减去这个数。"偶数位置朝左、奇数位置朝右"同理。答案是这四个数中的最小值，用时 O(n)。

I 为输入字节数。完整时间 O(I+n)，规范四行图画为 O(n)。方向计数器只需 O(1) 字，但输入存储另计：基础 C++/Go/Java/Python 保留顶行 O(n)，Rust 保留完整 String O(I)。优化 Python 保留 bytes 顶行并建立 row[::10] 切片，峰值 O(n)，不是常数。优化 C++ 实际分配 row[500]、row_format[16]，为 O(MAX_N)，MAX_N=100，在本题上限下为常数。优化 Java 使用4096字节读取缓冲和21字节输出数组，工作空间 O(1)，独立于 n。任意开头空白影响读取字节数，不增加鸽子；不能省略读取成本。

第一个自制样例有十只鸽子，最小四次；第二个有六只，末两位置之一破坏某个合适图案，最小一次。两个图画均自行构造并精确保存在测试中。

## 优化解法

所有版本计算四个目标的汉明距离。优化 C++ 用 scanf 和500字节数组替代 iostream/string，容纳最多499字符及 NUL，并显式读完下两行。基础 C++/Go/Java/Python 只用顶行，Rust 读完整输入。优化 Java 通过实际4096字节补充缓冲直接读顶行，相邻首字符之间前进五列，最后一只后四列，避免 Scanner、顶行 String 和格式化数字输出；无需显式读完下两行，缓冲可能已读入。

优化 Python 统计朝左总数 L、前半区 F、零起偶数位置 E。h=n/2 时，半区相反图案最小值 h−|2F−L|，交替相反图案 h−|2E−L|，答案 h−max(|2F−L|,|2E−L|)。row[::10] 选择隔一个的首字符；合法顶行无其他小于号。这是计数差别，不证明 PyPy 本身更快。

Accepted 配对不变：C++ 基础#11304075 0.015秒/392KB，优化#11304538 0.015秒/104KB；Java 基础#11304076 0.125秒/1576KB，优化#11327419 0.093秒/360KB。旧优化 Java#11304539 0.14秒/392KB 是另一历史测量，不是当前文件回执。Python 基础#11295006 0.078秒/412KB 使用 CPython3.12，优化#11323575 0.125秒/244KB 使用 PyPy3.10。跨运行时内存差不证明实现加速或当前准入；删除旧30%规则。五个基础和三个有意义的不同版本均保留。

## 各语言说明

所有家族使用统一[标准](../../RATING_CRITERIA.md)，没有独立语言目标或第一名要求。普通前10或前15%，相等共享名次、百分比向上取整。精确编译器有1–10个合格他人提交时，以第一/第二/第三参考替代名次，容许15%退化且时间至少一显示 tick；我们内存低于1024KB忽略，否则两项都比较。选组前排除本作者和他人低于0.015秒；仅给我们更快时间加下限。没有30%收益或无对手自动准入。

当前缓存 C++ 基础/优化均时间1/134通过，基础内存66/134不比较。Java 优化时间1/54通过；基础时间7/54通过但内存14/54既非前10亦非前15%，保留教学。Python 基础时间2/79通过、内存免比；PyPy时间64/79失败，即使内存1/79，保留原星号。CPython基础已覆盖该家族，无需副本。Go 精确1.14有三个对手，第三#10538521 0.031秒/1064KB给出上限0.046秒/1223.60KB，我们0.015秒/1100KB两项通过。Rust 精确1.75有一个对手#11187940 0.046秒/464KB，时间上限0.062秒，我们0.046秒/240KB仅比时间通过。这些是缓存观察，不是实时排名或可移植加速证明。

## 解答

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2149_implementation.cpp](2149_implementation.cpp) | G++ 13.2 x64 | implementation | O(I+n) | AC | 0.015 s | 392 KB | 11304075 |
| [2149_implementation.go](2149_implementation.go) | Go 1.14 x64 | implementation | O(I+n) | AC | 0.015 s | 1100 KB | 11295005 |
| [2149_implementation.java](2149_implementation.java) | Java 1.8 | implementation | O(I+n) | AC | 0.125 s | 1576 KB | 11304076 |
| [2149_implementation.py](2149_implementation.py) | Python 3.12 x64 | implementation | O(I+n) | AC | 0.078 s | 412 KB | 11295006 |
| [2149_implementation.rs](2149_implementation.rs) | Rust 1.75 x64 | implementation | O(I+n) | AC | 0.046 s | 240 KB | 11295008 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2149_implementation_optimized.cpp](2149_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(I+n) | AC | 0.015 s | 104 KB | 11304538 |
| [2149_implementation_optimized.java](2149_implementation_optimized.java) | Java 1.8 | implementation | O(I+n) | AC | 0.093 s | 360 KB | 11327419 |
| [2149_implementation_optimized.py](2149_implementation_optimized.py) \* | PyPy 3.10 x64 | implementation | O(I+n) | AC | 0.125 s | 244 KB | 11323575 |

\* 已接受；尚未达到排名目标，此版本仍可继续优化。
