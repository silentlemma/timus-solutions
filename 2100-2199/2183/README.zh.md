# 2183. 翻转一段的符号以提高最小值

[Timus 2183](https://acm.timus.ru/problem.aspx?space=1&num=2183) · 难度 687 · binary_search, dp

原题作者 Artyom Abaturov，出自 2024 年乌拉尔团体程序设计竞赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

把数组中恰好一个非空区间内所有数的符号取反，使数组的最小值尽可能大，输出这个最小值。数组中有负数。时间限制 1 秒，内存限制 256 MB。

## 输入

两行：整数 n，1≤n≤100000；n个整数−10⁹≤aᵢ≤10⁹，至少一个严格负数。必须恰好翻转一个非空连续段，不能不操作或翻多个分离段。

## 输出

最大可能的最小值。

## 评测方式

清单 exact，run_tests.py 对双方完整输出 rstrip() 后比较。忽略末尾空白，不规范化开头空白、前导零、加号、小数写法或额外 token。输出唯一最优最小值的一个十进制整数。

## 样例

### 样例 1

输入：

```
3
-1 4 -3
```

输出：

```
-1
```

### 样例 2

输入：

```
3
2 -6 -9
```

输出：

```
2
```

## 解法

问最小值能否至少为 x。所有小于 x 的数都必须翻转，所以区间要覆盖它们全部，而区间内的每个数翻转后都必须至少为 x，即本身至多为 −x。更长的区间只会增加条件，所以只需检查最短的那个——从第一个到最后一个小于 x 的数。若没有数小于 x，仍然要翻转某个至多为 −x 的数，只要最小的数至多为 −x 就成立。

定义 V=10⁹，C=2V+1=2000000001，为[−V,V]整数阈值数。上中点二分至多31次判定。完整时间 O(I+n log C)，I为输入字节；C++/Go/Java保留数组 O(n)，Rust另保留完整输入String，O(I+n)。单一输出数长度有界。值、取反和DP最小值均在[−V,V]，32位DP安全；二分用64位，并非无界数值精度搜索。

自制例−1,4,−3最优−1：仅翻最后−3得−1,4,3；包含两负数必翻4成−4。第二例2,−6,−9翻两负数得2,6,9，未翻2限制最优2。

## 各语言说明

统一[标准](../../RATING_CRITERIA.md)：普通前10或前15%，并列共享、百分比上取整；精确编译器1–10他人提交以第一/第二/第三参考替代名次，15%且至少一显示tick。我们内存<1024KB忽略，否则两项。选组前排除本作者、他人<0.015秒，仅给我们更快时间下限。无第一名、30%收益或无对手准入。

C++优化DP96KB时间1/55通过，二分基础964KB与普通DP116KB时间46/55失败，免比内存。Java精确1.8两个，第二#10920939，上限0.12535秒/1812.40KB；基础0.14秒/1296KB和DP0.14秒/416KB时间失败，优化二分0.109秒/1208KB两项通过，较高内存可接受。Python精确CPython3.12一个#11243065，上限0.59225秒/13873.60KB，我们0.109秒/8144KB两项通过。Rust精确1.75两个，第二#10884266，上限0.078秒/8027.00KB；基础二分0.046秒/3660KB两项通过，DP0.046秒/208KB仅时间通过。合格基础无需副本。

Go完整缓存中所有编译器版本均无合格他人提交，数值排名未知，不是已知失败或第一名。选定未变GoDP Accepted#11317402已按完整当前条件与未变C++优化DP#11326641完成独立个别定性复核；旧模型辅助批审逐字保留为历史证据。保留Go原星号，不造数值名次；普通C++DP/JavaDP星号表示已知时间失败。所有标记不变。

## 优化解法

流式数值DP：U未翻前缀最小值，E非空翻转段结束于当前位置时最佳前缀最小值，W前缀任处已用一次翻转的最佳最小值。初始U=a₁,E=W=−a₁保证n=1也非空。新值v：E′=min(−v,max(E,U))，W′=max(E′,min(v,W))，U′=min(v,U)。分别延长/开始翻转，或保持活跃/在v前结束。全序上的max/min分配性保证仅存最优状态足够，答案W。C++/Go/Java/Rust直接实现；Python另存当前元素之前已结束状态，先更新它再更新活跃态，最后max(active,ended)，等价且不重复翻v。

DP完整 O(I+n)。原生流式O(1)状态加固定输入缓冲；Python完整read().split()实际峰值O(I+n)，不能由三个数推导总空间常数。C++普通DP用scanf，优化fread16384字节，仍printf输出；声明的Output未用，不分配其对象。GoDP用bufio.Reader，JavaDP用BufferedInputStream，RustDP锁定BufRead且跨缓冲保留负号，无数组。

Java二分基础实际StreamTokenizer套BufferedReader/InputStreamReader，并非Scanner。优化版改用真实4096字节GoalInput缓冲，保留long[]、possible(x)与二分。nextToken把有界整数放double nval，因绝对值≤10⁹<2⁵³仍精确。两版都System.out.println且无Formatter，不声称去掉Formatter收益。无末换行EOF支持；额外GoalInput方法非主路径。

全部11Accepted源码、注释和五基础保留，包括简短C++DP。配对不变：C++优化#11326641 0.015秒/96KB，对普通DP#11317399 0.093秒/116KB；Java优化二分#11328647 0.109秒/1208KB，对基础#11321932 0.14秒/1296KB。是评测观察，不保证可移植加速。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|----|----|----|-----|------|----|----|---|
| [2183_binary_search.cpp](2183_binary_search.cpp) | G++ 13.2 x64 | binary_search | O(I+n log C) | AC | 0.093 s | 964 KB | 11321929 |
| [2183_binary_search.go](2183_binary_search.go) | Go 1.14 x64 | binary_search | O(I+n log C) | AC | 0.031 s | 3500 KB | 11322055 |
| [2183_binary_search.java](2183_binary_search.java) | Java 1.8 | binary_search | O(I+n log C) | AC | 0.14 s | 1296 KB | 11321932 |
| [2183_binary_search.rs](2183_binary_search.rs) | Rust 1.75 x64 | binary_search | O(I+n log C) | AC | 0.046 s | 3660 KB | 11321934 |
| [2183_dp.py](2183_dp.py) | Python 3.12 x64 | dp | O(I+n) | AC | 0.109 s | 8144 KB | 11321738 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|----|----|----|-----|------|----|----|---|
| [2183_dp.cpp](2183_dp.cpp) \* | G++ 13.2 x64 | dp | O(I+n) | AC | 0.093 s | 116 KB | 11317399 |
| [2183_dp_optimized.cpp](2183_dp_optimized.cpp) | G++ 13.2 x64 | dp | O(I+n) | AC | 0.015 s | 96 KB | 11326641 |
| [2183_dp.go](2183_dp.go) \* | Go 1.14 x64 | dp | O(I+n) | AC | 0.031 s | 1008 KB | 11317402 |
| [2183_dp.rs](2183_dp.rs) | Rust 1.75 x64 | dp | O(I+n) | AC | 0.046 s | 208 KB | 11317407 |
| [2183_dp.java](2183_dp.java) \* | Java 1.8 | dp | O(I+n) | AC | 0.14 s | 416 KB | 11317412 |
| [2183_binary_search_optimized.java](2183_binary_search_optimized.java) | Java 1.8 | binary_search | O(I+n log C) | AC | 0.109 s | 1208 KB | 11328647 |

\* Accepted。普通 C++ DP、Java DP 未达已知时间目标。Go DP 无合格他人提交，数值排名未知；绑定源码的定性复核另计，保留原标记。
