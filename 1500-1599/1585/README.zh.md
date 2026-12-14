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

仅三种名称，计数器/映射及种类名为O(1)辅助状态。

保留实现的空间（包括输入与输出）：C++/Go/Java (基础版): `O(1)`; Python/Rust (基础版): `O(I)`; C++/Java (单独保留的替代版): `O(1)`. 这里 I 为输入字节数，N 为物种名称的数量。物种名称长度有界，因此 I = Θ(N)：读取全部输入的 Python 和 Rust 使用 Θ(N) 空间，流式实现和三个计数器使用 O(1) 空间。数学算法及表格时间界保持不变。

## 优化解法

三个物种分别以不同的大写 E、L、M 开头。Penguin 和 N 的数字不含这些大写字母，所以对整份输入统计它们即可准确计数。C++ 优化版使用 getchar 和 puts，替代 iostream 单词解析；Java 优化版读取固定 256 字节块时统计这些字母。题目保证最大计数唯一。

记录的两份 C++ 时间相同，直接计数版占用更少内存。记录的 Java 变体时间和内存都更低。这些测量不能证明跨平台必然加速：统计大写字母依赖题目限定的三种物种名称的固定拼写。

## 各语言说明

采用统一[排名标准](../../RATING_CRITERIA.md)：五个语言族均为前十或前 15%，内存低于 1024 KB 时仅比较时间。同一编译器有 1–10 个合格对手时，以第一/第二/第三参考及 15% 容差替代排名，时间至少允许一个显示刻度。对手低于 0.015 s 的运行在选择样本前排除；候选本身低于 0.015 s 则按 0.015 s 比较。并列共享名次。

易读基础实现已为 Python 提供满足标准且源代码已验证的语言族覆盖，因此这些语言族不需要额外快速文件。表格保留每个剩余实现自己的Accepted及成对测量。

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
