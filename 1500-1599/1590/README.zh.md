# 1590. 不同子串的数量

[Timus 1590](https://acm.timus.ru/problem.aspx?space=1&num=1590) · 难度 186 · strings

原题作者 Alexey Zhevak，出自 2007 年 10 月 27 日在叶卡捷琳堡举行的 ACM ICPC 2007–2008 NEERC 东部分区赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

给定一个非空小写拉丁字母字符串，长度 `N ≤ 5000`。求不同非空连续子串的数量。时间限制：2 秒。内存限制：64 MB。

## 输入

字符串。

## 输出

不同子串的个数。

## 评测方式

仓库仅去掉末尾空白后比较完整输出。输出一个十进制整数计数。前导空白、内部空格变化及多余词元有意义；此为精确文本比较，不是任意空白分词比较。

## 样例

### 样例 1

输入:

```
aaba
```

输出:

```
8
```

## 解法

推荐的简单算法按字典序排序所有后缀。位置 `i` 的后缀有 `N−i` 个非空前缀。
已出现的恰好是与前一个后缀的最长公共前缀所覆盖的长度：具有同一前缀的后缀在排序后连续出现。
因此答案为 `N(N+1)/2` 减去相邻后缀的 LCP 长度之和。首个后缀贡献全部前缀，
每个不同子串恰好计算一次。

五份 `sorting_strings` 实现该直接算法。一次比较可能读 `O(N)` 字符，
最坏时间为 `O(N² log N)`。C++ string_view、Go 切片和 Rust 借用切片仅需
`O(N)` 辅助空间。Java 8 子串和 Python bytes 切片会复制字符，需 `O(N²)` 空间。
Python 对前缀相等性二分搜索 LCP，使用 C 层字节比较，仍满足上述时间界。
五种实现均通过评测。

五份原后缀自动机也全部保留。状态按子串的结束位置集合分组，贡献
`len(v)−len(link(v))` 种不同长度。对非根状态求和即为答案；固定 26 字母时，
时间和空间均为 `O(N)`。克隆复制转移并继承旧后缀链接。

## 优化解法

`1590_strings_optimized.py`. 保留后缀自动机、精确克隆重定向及 len(v)−len(link(v)) 求和。N<=5000 时至多 2N+1 个状态适合 16 位编号。每状态固定 26 转移放在一个稠密无符号 16 位数组，零为缺失；长度及有符号后缀链接另用 16 位数组。克隆正好复制 26 项。转移表最多 520052 字节，并非进程总内存。固定字母表时间/空间 O(26N)。本次 1120 KB，旧优化版 1084 KB，但时间更快；保留所有后缀排序和易读自动机版。

精确源代码 CPython 3.12 Accepted #11326686：0.093 s / 1120 KB。2026-11-20 保存的当前语言族编译器组比较：时间排名 4/64，内存排名 1/64。至少 1024 KB：两个严格指标均须通过，两项已通过。

- `1590_strings_optimized.py`: 0.093 s / 1120 KB; 保留的教学基础版 `1590_sorting_strings.py` (Python 3.12 x64): 0.109 s / 14664 KB; 时间变化 -14.7%; 内存变化 -92.4%.

教学基础算法排序后缀，用子串出现总数减去相邻后缀的最长公共前缀。紧凑 C++ 只排序后缀起点，不复制每个后缀，减少存储，但最坏长字符串比较成本不变。紧凑 Java、Rust 自动机使用扁平边表，克隆须先复制自己的表再重定向。当前紧凑 Python 自动机则改用上述稠密 16 位转移表。它们是不同算法，命名和测量比较分别保留。节省内存可能伴随时间增加，反之亦然。

- `1590_strings.java`: 0.093 s / 2412 KB; 基础版 `1590_sorting_strings.java`: 0.187 s / 28464 KB; 相对基础版的变化: 时间 -50.3%, 内存 -91.5%.
- `1590_strings.py`: 0.109 s / 3132 KB; 基础版 `1590_sorting_strings.py`: 0.109 s / 14664 KB; 相对基础版的变化: 时间 -0.0%, 内存 -78.6%.
- `1590_strings.rs`: 0.015 s / 2272 KB; 基础版 `1590_sorting_strings.rs`: 0.046 s / 300 KB; 相对基础版的变化: 时间 -67.4%, 内存 +657.3%.
- `1590_strings_optimized.java`: 0.109 s / 748 KB; 基础版 `1590_sorting_strings.java`: 0.187 s / 28464 KB; 相对基础版的变化: 时间 -41.7%, 内存 -97.4%.

- `1590_strings_optimized.rs`: 0.015 s / 504 KB; 基础版 `1590_sorting_strings.rs`: 0.046 s / 300 KB; 相对基础版的变化: 时间 -67.4%, 内存 +68.0%.
- `1590_sorting_strings_optimized.cpp`: 0.031 s / 152 KB; 基础版 `1590_sorting_strings.cpp`: 0.015 s / 508 KB; 相对基础版的变化: 时间 +106.7%, 内存 -70.1%.

## 语言说明

采用统一[排名标准](../../RATING_CRITERIA.md)：五个语言族均为前十或前 15%，内存低于 1024 KB 时仅比较时间。同一编译器有 1–10 个合格对手时，以第一/第二/第三参考及 15% 容差替代排名，时间至少允许一个显示刻度。对手低于 0.015 s 的运行在选择样本前排除；候选本身低于 0.015 s 则按 0.015 s 比较。并列共享名次。30% 改善或单独的语言第一名目标已不是准入路径。

2026年11月1–2日历史对比：紧凑C++记录为119条其他作者提交中时间43、内存1，不能据此作为当前覆盖源码。旧Go/Java名次及空Rust样本只是历史，不是现行第一名要求或形式覆盖证据；无对手不产生数值名次。另存11月20日Python快照仍为精确CPython #11326686时间4/64、内存1/64，与上文一致。

当前C++覆盖使用首选教学后缀排序1590_sorting_strings.cpp：精确Accepted #11308193，0.015 s / 508 KB，只评时间。独立紧凑排序#11309286为0.031 s / 152 KB，未达当前时间目标并保留星号，两文件均保留。Go用精确排序基础#11308194；Java用达标后缀自动机#11287997或紧凑#11308188，复制后缀教学版保留。Python用稠密紧凑自动机#11326686，0.093 s / 1120 KB需两指标，旧自动机#11287994保留星号。Rust精确排序及自动机均达标。各实现保留自身Accepted指标，无需相同优化副本。

## 解答

简单表包含优先教学源码和保留的 Accepted 替代实现。各语言族的优先基础版见语言说明。

### 简单版本

| 解法 | 语言 | 方法 | 复杂度 | 结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1590_sorting_strings.cpp](1590_sorting_strings.cpp) | G++ 13.2 x64 | sorting, strings | O(N² log N) time, O(N) space for suffix views | AC | 0.015 s | 508 KB | 11308193 |
| [1590_sorting_strings.go](1590_sorting_strings.go) | Go 1.14 x64 | sorting, strings | O(N² log N) time, O(N) space for suffix views | AC | 0.031 s | 1192 KB | 11308194 |
| [1590_sorting_strings.java](1590_sorting_strings.java) | Java 1.8 | sorting, strings | O(N² log N) time, O(N²) space for copied Java 8 suffix strings | AC | 0.187 s | 28464 KB | 11308195 |
| [1590_sorting_strings.py](1590_sorting_strings.py) | Python 3.12 x64 | sorting, strings | O(N² log N) time, O(N²) space for copied suffixes; prefix equality tested by binary search | AC | 0.109 s | 14664 KB | 11308191 |
| [1590_sorting_strings.rs](1590_sorting_strings.rs) | Rust 1.75 x64 | sorting, strings | O(N² log N) time, O(N) space for suffix slices | AC | 0.046 s | 300 KB | 11308196 |
| [1590_strings.cpp](1590_strings.cpp) | G++ 13.2 x64 | strings | O(n) | AC | 0.015 s | 1428 KB | 11287986 |
| [1590_strings.go](1590_strings.go) | Go 1.14 x64 | strings | O(n) | AC | 0.015 s | 2328 KB | 11287991 |

### 优化版本

| 解法 | 语言 | 方法 | 复杂度 | 结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1590_strings.java](1590_strings.java) | Java 1.8 | strings | O(N) | AC | 0.093 s | 2412 KB | 11287997 |
| [1590_strings.py](1590_strings.py) \* | Python 3.12 x64 | strings | O(N) | AC | 0.109 s | 3132 KB | 11287994 |
| [1590_strings.rs](1590_strings.rs) | Rust 1.75 x64 | strings | O(N) | AC | 0.015 s | 2272 KB | 11287999 |
| [1590_strings_optimized.java](1590_strings_optimized.java) | Java 1.8 | strings | O(N) | AC | 0.109 s | 748 KB | 11308188 |
| [1590_strings_optimized.py](1590_strings_optimized.py) | Python 3.12 x64 | strings | O(26N) time and space | AC | 0.093 s | 1120 KB | 11326686 |
| [1590_strings_optimized.rs](1590_strings_optimized.rs) | Rust 1.75 x64 | strings | O(N) | AC | 0.015 s | 504 KB | 11308189 |
| [1590_sorting_strings_optimized.cpp](1590_sorting_strings_optimized.cpp) \* | G++ 13.2 x64 | sorting, strings | O(N^2 log N) | AC | 0.031 s | 152 KB | 11309286 |

\* Accepted；尚未达到排名目标，此实现仍可继续优化。
