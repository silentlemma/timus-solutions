# 1585. 出现最多的企鹅种类

[Timus 1585](https://acm.timus.ru/problem.aspx?space=1&num=1585) · 难度 38 · implementation

原题作者 Vladimir Yakovlev，出自 2007 年 10 月 27 日在叶卡捷琳堡举行的 ACM ICPC 2007–2008 NEERC 东部分区赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

笔记本里记了 1 ≤ N ≤ 1000 只企鹅，每只记为“Emperor Penguin”“Little Penguin”或“Macaroni Penguin”。输出出现次数最多的种类；
它是唯一的。

时间限制：1 秒。内存限制：64 MB。

## 输入

N，然后每行一个种类。

## 输出

出现最多的种类。

## 评测方式

仓库仅去掉末尾空白后比较完整输出。精确输出Emperor Penguin、Little Penguin或Macaroni Penguin之一，保留大写及一个内部空格。前导空白、文本变化及多余词元有意义；最高次数保证唯一。

## 样例

### 样例 1

输入:

```
8
Emperor Penguin
Little Penguin
Emperor Penguin
Macaroni Penguin
Little Penguin
Emperor Penguin
Little Penguin
Little Penguin
```

输出:

```
Little Penguin
```

## 解法

按第一个单词统计记录，输出次数最多的种类，后面加上“Penguin”。`O(N)`。

注意事项：

- 每条记录中间有空格，所以要么按整行读，要么按两个单词读；
- 某个种类可能根本不出现（测试 03）。

仅三种名称，计数器/映射及种类名为O(1)辅助状态。教学C++/Go/Java增量读取有界词元；Python保留O(I)全文/词元，Rust保留O(I)文本，I为输入字节。优化C++流式读字符，Java加固定256字节缓冲，Python保留O(I)原始字节并以bytes.count扫描三次。三个定长名称使有效输入上O(I)=O(N)工作，并不使Python/Rust输入存储恒定。

## 优化解法

三个物种分别以不同的大写 E、L、M 开头。Penguin 和 N 的数字不含这些大写字母，所以对整份输入统计它们即可准确计数。C++ 优化版使用 getchar 和 puts，替代 iostream 单词解析；Java 优化版读取固定 256 字节块时统计这些字母。题目保证最大计数唯一。

两份 Python 实现有实际区别：易读基础版统计企鹅记录，字节计数版在保留的输入字节中统计每个完整物种名称的出现次数，并选出最多的名称。基础版已提供合格覆盖。独立字节计数版已获 Accepted，但未达到当前时间目标，因此保留星号。

## 各语言说明

采用统一[排名标准](../../RATING_CRITERIA.md)：五个语言族均为前十或前 15%，内存低于 1024 KB 时仅比较时间。同一编译器有 1–10 个合格对手时，以第一/第二/第三参考及 15% 容差替代排名，时间至少允许一个显示刻度。对手低于 0.015 s 的运行在选择样本前排除；候选本身低于 0.015 s 则按 0.015 s 比较。并列共享名次。30% 改善或单独的语言第一名目标已不是准入路径。

简单 C++、Go、Python 和 Rust 已提供合格覆盖；Java 使用独立大写字母计数实现。读取首词、完整名称或不同的大写首字母都统计相同的三个物种。统一标准下 Python 基础版合格，独立字节计数版保留星号。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1585_implementation.cpp](1585_implementation.cpp) | G++ 13.2 x64 | implementation | O(N) | AC | 0.015 s | 388 KB | 11287935 |
| [1585_implementation.go](1585_implementation.go) | Go 1.14 x64 | implementation | O(N) | AC | 0.015 s | 1132 KB | 11287937 |
| [1585_implementation.java](1585_implementation.java) | Java 1.8 | implementation | O(N) | AC | 0.171 s | 4576 KB | 11287943 |
| [1585_implementation.py](1585_implementation.py) | Python 3.12 x64 | implementation | O(N) | AC | 0.062 s | 512 KB | 11287941 |
| [1585_implementation.rs](1585_implementation.rs) | Rust 1.75 x64 | implementation | O(N) | AC | 0.015 s | 440 KB | 11287944 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1585_implementation_optimized.cpp](1585_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(N) | AC | 0.015 s | 88 KB | 11303626 |
| [1585_implementation_optimized.java](1585_implementation_optimized.java) | Java 1.8 | implementation | O(N) | AC | 0.109 s | 328 KB | 11303761 |
| [1585_implementation_optimized.py](1585_implementation_optimized.py) \* | Python 3.12 x64 | implementation | O(N) | AC | 0.078 s | 348 KB | 11303762 |

\* 未进入当前评测机上该语言解法的前 10 名或前 15%，可能还能进一步优化。
