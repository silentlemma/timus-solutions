# 1933. 奇数人数的循环配对矩阵

[Timus 1933](https://acm.timus.ru/problem.aspx?space=1&num=1933) · difficulty 408 · constructive

Original problem from Open Ural FU Championship 2012 | by Alexander Ipatov (prepared by Oleg Dolgorukov).

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

**当前源码验证。** 下方当前解法表已将修改后的文件与源码验证通过的Accepted提交关联。此前关于待提交或历史表项的审查记录描述重新提交前的阶段；其中等待Accepted的说明已由本次验证取代。每行的时间和内存均来自该行列出的同一次提交。独立简单版本为便于理解而保留，不作为优化目标。

## 任务

有R=2n+1名参与者与R轮。每轮安排n对互不相交的搭档，剩下一名担任
负责人。每对搭档不能重复，每人恰好负责一次。构造对称矩阵，记录
每对搭档在哪一轮合作。限制：1秒，64MB。

## 输入

一个整数n，1≤n≤100。

## 输出

R行，每行R个0..R整数。对角线为零，非对角项(i,j)表示成员i、j
配对的轮号1..R。总配对名额nR=C(R,2)，不允许重复就意味着每对
恰好合作一次。任何满足全部条件的安排都正确。

## 评测方式

checker.py读取R²个整数，检查对角线、范围、对称性、每轮n对无重复
参与者的搭档、每轮恰好一名负责人以及所有负责人不同。不同的合法
安排，包括轮号重排与成员重排，都被接受。

## 样例

```
2
```

```
0 2 4 1 3
2 0 1 3 5
4 1 0 5 2
1 3 5 0 4
3 5 2 4 0
```

## 解法

行列使用从零开始的i、j。对角线填0，其余填
A[i][j]=((i+j+R−1) mod R)+1。加R保证各语言中表达式非负。
对称性与轮号范围显然满足。

固定成员i，让j遍历全部R个编号，公式恰好给出每个轮号一次。
排除j=i后，真实搭档的轮号互不相同，仅缺少
L_i=((2 i+R−1) mod R)+1。R为奇数，因此模R乘以2可逆，所有
缺失轮号L_i互不相同，即使R是合数也成立。故每轮恰好一人不配对，
其余每人出现一次，由对称性组成n对。不配对者负责；每人缺少一轮，
且缺失轮次各异，所以每人恰好负责一次。每个无序搭档只获一个矩阵
标签，不会重复。由此证明全部要求。

时间O(n²)，与输出项数一致。实现保存完整矩阵，含输出缓冲总空间O(n²)。

只需R为奇数，无需素数。零只应在对角线，搭档轮号在两个对称位置
相同。每轮一名负责人还不够，还要每人负责一次。轮号或成员重排
会改变矩阵却保持正确性，应检查结构属性而非与保存的矩阵逐字比较。

## 优化解法

C++/Go/Rust逐项输出同一模构造，不存矩阵。第i行从i开始（0用R），每列包括对角0之后均递增回绕；输出仍Theta(n^2)。C++重复使用固定804字节行缓冲；Go同样804容量及bufio，另有Scanner词元B；Rust向有限BufWriter写出却仍保存全部输入String L。规范1..3位n及n<=100下辅助空间O(1)，一般文本则C++O(1)、GoO(B)、RustO(L)。历史成对测量：C++ 0.015秒/492 KB→0.015秒/104 KB；Go 0.031秒/1836 KB→0.031秒/912 KB；Rust 0.031秒/640 KB→0.031秒/232 KB。显示时间相同、内存减少，不证明加速。Go基础配对是下述输入修订前历史记录。

相同Java/Python基础文件兼任快速，无需复制。Java 32当前对手，时间10/33和内存8/33两项过前十，单靠前15%截止5会失败。Python 11当前含六个精确CPython 3.12及五PyPy；第三#11044619为0.093秒/2680 KB，时间限0.109秒，自身0.093/700仅比时间通过（严格低于1024 KB），不以普通语言族2/12和1/12为依据。简单Java/Python不标为优化目标；优化Go/Rust保留数值未知星号，另有绑定源码的定性批准，不是数值失败。

## 各语言说明

全部基础版存R=2 n+1的完整矩阵，Java/Rust另建完整输出String；Python逐行join仍保留矩阵及整个输入。标签<=201最多三位，矩阵/输出O(n^2)。L输入字节、B最长数字词元：基础C++O(n^2)、修订GoO(n^2+B)、Java保守O(L+n^2)、Python/RustO(L+n^2)。时间O(L+n^2)。快速减少保存状态，不减少必需输出项。R<=201、i+j+R-1<=600，整数安全。

一行至多3 R数字字节、R-1空格、1换行，共4 R<=804。C++to_chars字段及末尾换行有空间，fwrite不需NUL；Goappend含换行不超804底层容量。对角仅一位，估计有余量。固定输出缓冲不消除Rust read_to_string的L输入；Go Scanner保存B词元并Atoi十进制转换。

简单Go改读字符串及strconv.Atoi十进制。整数fmt.Fscan按前导零猜八进制，合法9写0009会留下0，输出1 x 1而非19 x 19。只改输入，保留简单完整矩阵。#11291741及指标是历史Accepted，新字节待新Accepted。其余七份源码、编译器/ID/时间/内存对及两个优化未知标记不变。

[统一标准](../../RATING_CRITERIA.md)：所有语言前十或前15%，1..10精确对手改用参考与计时步长；其他作者严格低于0.015秒先排除，仅自身更低时间置下限；内存严格低于1024 KB只比时间。无另设第一/30%豁免/空组自动名次。C++排除2条后31当前对手，两版1/32仅比时间通过。Java/精确Python依据见上。Go/Rust所有版本零其他作者，数值未知及单独定性批准，勿自动改优化星号。教学版和独立快速版保留。

自制n 2样例用虚拟成员表示轮空并旋转，矩阵不同于源码模公式。有限n 1..100仍完全覆盖，包括必要下界1，不另复制样例。检查器读取整数（前导零/加号允许，小数拒绝），忽略传入参考文件。独立验证每行R-1个不同有效标签、缺失标签为排列、矩阵对称，足以证明每轮一位负责人及n对。另以虚拟成员旋转构造替代，不用i+jmodR。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1933_constructive.cpp](1933_constructive.cpp) | G++ 13.2 x64 | constructive | O(L+n^2) time; O(n^2) space | AC | 0.015 s | 492 KB | 11291736 |
| [1933_constructive.go](1933_constructive.go) | Go 1.14 x64 | constructive | O(L+n^2) time; O(n^2+B) space | AC | 0.031 s | 1788 KB | 11333315 |
| [1933_constructive.java](1933_constructive.java) | Java 1.8 | constructive | O(L+n^2) time; O(L+n^2) space | AC | 0.125 s | 2592 KB | 11291752 |
| [1933_constructive.py](1933_constructive.py) | Python 3.12 x64 | constructive | O(L+n^2) time; O(L+n^2) space | AC | 0.093 s | 700 KB | 11328323 |
| [1933_constructive.rs](1933_constructive.rs) | Rust 1.75 x64 | constructive | O(L+n^2) time; O(L+n^2) space | AC | 0.031 s | 640 KB | 11291760 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1933_constructive_optimized.cpp](1933_constructive_optimized.cpp) | G++ 13.2 x64 | constructive | O(L+n^2) time; O(1) space | AC | 0.015 s | 104 KB | 11310472 |
| [1933_constructive_optimized.go](1933_constructive_optimized.go) \* | Go 1.14 x64 | constructive | O(L+n^2) time; O(B) space | AC | 0.031 s | 912 KB | 11310477 |
| [1933_constructive_optimized.rs](1933_constructive_optimized.rs) \* | Rust 1.75 x64 | constructive | O(L+n^2) time; O(L) space | AC | 0.031 s | 232 KB | 11310484 |

\* Accepted；完整Go/Rust榜在全部版本无其他作者记录，数值名次未知。另有绑定源码的定性审查批准未改快速算法与Accepted C++对照，不虚构名次或失败。
