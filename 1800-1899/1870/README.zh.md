# 1870. Zinium 2

[Timus 1870](https://acm.timus.ru/problem.aspx?space=1&num=1870) · 难度 714 · constructive

原题作者 Igor Chevdar（由 Eugene Kurpilyanskiy 准备），出自 2011 年乌拉尔联邦大学开放团体程序设计锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

在 n × n 的环面棋盘上（最上一行与最下一行粘合，最左一列与最右一列粘合，所以对角线会绕回来）放置 n 个皇后，使任意两个皇后互不攻击，或者说明这不可能。

时间限制：1.0 秒。内存限制：64 MB。

## 输入

一个整数 n（4≤n≤100000）。

## 输出

"Yes"，以及 x = 1, …, n 时第 x 列皇后所在的行；或者 "No"。任何合法放置均可。

## 评测方式

manifest 使用 checker.py而非逐字比较。存储或生成的参考答案提供是否存在：仅当参考为No才接受No。Yes必须恰有n个整数行号，是1..n的排列，且所有(x+y) mod n及(x-y) mod n各不重复。因此不同合法布局也通过，空白可变，Yes/No大小写严格。列从0计、行从1计只平移对角余数，不影响唯一性。独立数学证明和小棋盘搜索另行确认参考存在标记，不循环依赖同一实现。

## 样例

### 样例 1

输入：

```
7
```

输出：

```
Yes
2 4 6 1 3 5 7
```

### 样例 2

输入：

```
12
```

输出：

```
No
```

## 解法

行和列从 0 开始编号。在环面上，两个皇后的 x、y、x + y mod n 或 x − y mod n 之一相同时就互相攻击，所以这几个量都必须恰好取遍每个值一次。

若 n 与 6 互素，把第 i 列的皇后放在第 2i mod n 行。行 2i、和 3i 与差 −i 都两两不同，因为 2 和 3 在模 n 下可逆。

否则不存在放置。若 n 为偶数，把所有皇后的 x + y 相加。由于这些和取遍每个余数一次，总和为 n(n − 1)/2 ≡ n/2 (mod n)。但它又等于 Σx + Σy = n(n − 1) ≡ 0，矛盾。若 3 整除 n（且 n 为奇数），改为把平方相加。由于 (x + y)² + (x − y)² = 2x² + 2y²，所有余数的平方和 S 满足 S + S ≡ 2S + 2S，即 2S ≡ 0 (mod n)。而 S = (n − 1)n(2n − 1)/6，这要求 3 整除 (n − 1)(2n − 1)，但两个因子模 3 都余 2。`O(n)`。

自制n=7样例的行2、4、6、1、3、5、7是循环行偏移；程序可输出1、3、5、7、2、4、6，同样合法。第二例n=12不可能。

注意事项：

- 答案取决于 n 模 6，而不是 n 是否为素数：35 有放置，9 和 8 没有；
- 步长 2 是最小可行的；步长 1 会把所有皇后放在同一条对角线上；
- 输出多达 10⁵ 个数，可以通过缓冲区分批写出。

对 4 到 400 的每个 n 以及最大的 n，放置都通过了检查器，"No" 的判断与一个独立的已通过实现一致。

**简单版本的 Timus 提交记录**

G++ 13.2 x64 №11321969 · Java 1.8 №11321970 · Go 1.14 x64 №11322301 · Python 3.12 x64 №11322302 · Rust 1.75 x64 №11322303.

可行n时，L为输出字符数、I为输入字节。各版转换O(n)个行号，计字符时间O(I+L)。题目值域下每数至多六位，L=O(n)，故O(I+n)。不可能时只需O(I)读取与常数算术。简单C++/Java保留完整输出，峰值分别O(L)、O(I+L)。简单Python为join物化数字字符串，O(n+L+I)；简单Rust保留Vec<String>、合并/格式化答案和输入String，O(n+L+I)。简单Go已用固定bufio输出，有界输入词元下O(1)。不保存n×n棋盘。

## 优化解法

奇数可行n时，y=2i mod n变一基行号就是1,3,...,n,2,4,...,n-1。紧凑版无需布局数组。C++以to_chars写8192字节数组，数字前保留ROW_SPACE=8，足够六位、分隔及最终换行；Go用bufio和复用六字节AppendInt临时数组；Java用BufferedOutputStream和复用六位数组；Rust用BufWriter与六字节局部数组。输出缓冲与n无关。

紧凑Python每次join最多BATCH_SIZE=1024个行号，再丢弃该批；输出空间O(BATCH_SIZE·D)、D≤6，固定常数下O(1)，不是整布局。Java/Rust/Python读完整唯一输入行，计任意行字节时峰值O(I+1)；C++/Go在有界词元下O(1)。标准I≤7，所有紧凑版常数辅助空间。可行时间O(I+L)，这里O(I+n)，输出本身就需要这些工作。

历史配对：C++0.015s/1504KB→0.015s/112KB；Go0.031s/1632KB→0.031s/924KB；Java0.109s/5368KB→0.093s/504KB；Python0.093s/6424KB→0.109s/824KB；Rust0.031s/5812KB→0.015s/200KB。Python更小但更慢，C++/Go时间持平，不能说所有紧凑版更快。保留简单版、注释、Accepted编号与同次时间内存配对。

## 各语言说明

简单Go已经流式输出，紧凑版主要改解析/格式开销。C++/Java基础构造器保留全文，Python join消费数字串，Rust保留字符串向量及最终答案。紧凑C++提前留足空间，Go/Java复用数字，Rust格式有限块，Python每批最多1024个数。奇偶次序与样例循环偏移均满足相同环面对角线。

统一[排名规则](../../RATING_CRITERIA.md)：前十或前15%，低于1024KB只看时间；1–10精确对手用规定第一/第二/第三参考、15%与至少一个显示时间刻度。选样前剔除小于0.015s的他人时间，注明旧编译器。C++有16现代对手，基础时间1/17但1504KB内存14/17失败，紧凑112KB时间1/17通过。Java六精确对手，第三7168418为0.093s/5180KB，界0.109s/5957KB；基础0.109s/5368KB两项通过，紧凑0.093s/504KB只按时间。

CPython三个精确对手，第三10589248为0.281s/788KB，界0.32315s及需内存时906.20KB。基础0.093s/6424KB内存失败，紧凑0.109s/824KB尽管配对更慢仍按时间通过。Rust无现代、一条Rust1.45x64历史对手，普通回退基础时间1/2、内存2/2前十通过；紧凑200KB时间1/2通过，旧编译器明确。

Go全版本无有效对手，数值排名未知。保留历史紧凑星号；另有基于未变Accepted紧凑C++的逐份绑定源码审查定性覆盖，不捏造名次或改善百分比例外。生成参数5/4实际给99997、0/4给99999，确为最大可行及最大奇数，现有备注正确。显式大小模式用于输出批边界，但确定性seed不必须改用显式值。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|----|----|----|-----|------|----|----|---|
| [1870_constructive.cpp](1870_constructive.cpp) | G++ 13.2 x64 | constructive | O(I+L) time; O(L) space | AC | 0.015 s | 1504 KB | 11321969 |
| [1870_constructive.go](1870_constructive.go) | Go 1.14 x64 | constructive | O(I+L) time; O(1) space | AC | 0.031 s | 1632 KB | 11322301 |
| [1870_constructive.java](1870_constructive.java) | Java 1.8 | constructive | O(I+L) time; O(I+L) space | AC | 0.109 s | 5368 KB | 11321970 |
| [1870_constructive.py](1870_constructive.py) | Python 3.12 x64 | constructive | O(I+L) time; O(n+L+I) space | AC | 0.093 s | 6424 KB | 11322302 |
| [1870_constructive.rs](1870_constructive.rs) | Rust 1.75 x64 | constructive | O(I+L) time; O(n+L+I) space | AC | 0.031 s | 5812 KB | 11322303 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|----|----|----|-----|------|----|----|---|
| [1870_constructive_optimized.rs](1870_constructive_optimized.rs) | Rust 1.75 x64 | constructive | O(I+L) time; O(I+1) space | AC | 0.015 s | 200 KB | 11322002 |
| [1870_constructive_optimized.py](1870_constructive_optimized.py) | Python 3.12 x64 | constructive | O(I+L) time; O(I+1) space | AC | 0.109 s | 824 KB | 11322003 |
| [1870_constructive_optimized.go](1870_constructive_optimized.go) \* | Go 1.14 x64 | constructive | O(I+L) time; O(1) space | AC | 0.031 s | 924 KB | 11322004 |
| [1870_constructive_optimized.java](1870_constructive_optimized.java) | Java 1.8 | constructive | O(I+L) time; O(I+1) space | AC | 0.093 s | 504 KB | 11322005 |
| [1870_constructive_optimized.cpp](1870_constructive_optimized.cpp) | G++ 13.2 x64 | constructive | O(I+L) time; O(1) space | AC | 0.015 s | 112 KB | 11322006 |

\* Go没有有效对手，数值名次未知。保留历史标记，未变紧凑Accepted有独立绑定源码的定性审查。
