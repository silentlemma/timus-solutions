# 1685. 拼写

[Timus 1685](https://acm.timus.ru/problem.aspx?space=1&num=1685) · 难度 184 · strings

原题作者 Eugene Krokhalev，出自 2009 年 2 月 28 日第十届乌拉尔国立大学个人公开赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

文本按如下方式加密：先写出它的中间字符（n 个字符中的第 (1 + n) div 2 个），
然后加密它左边的部分，再加密右边的部分。给出加密后的行，还原原文。

时间限制：0.5秒。内存限制：64MB。长度n可为零；偶数非空区间取靠左的中点。

## 输入

一行，至多 20000 个字符：拉丁字母、空格和标点。

## 输出

输出原文并以换行结束，空串也输出换行。保留所有原始空格，包括首尾空格。

## 评测方式

清单为`judging: exact`，实现是`output.rstrip() == expected.rstrip()`。比较开头/内部空格、大小写、标点，但忽略全部末尾空白，因此漏掉原文末尾空格或必要换行仍可能通过。题目要求不变，另用逐字节编码/解码往返测试验证。展示两个自编样例，旧例保留为测试10和11。

## 样例

### 样例 1

输入：

```
 aRed iths!
```

输出：

```
Read  this!
```

### 样例 2

输入：

```
   A,!B  
```

输出：

```
  A, B!  
```

## 解法

加密按固定顺序访问文本的位置：区间的中点，然后左区间，然后右区间。
这个顺序只取决于 n，所以重放这个顺序，把密文的第 i 个字符放到第 i 个被访问的位置。
对从 0 开始编号的区间 lo..hi，中点是 (lo + hi) div 2。用显式栈代替递归，尽管递归深度只有约 log n。`O(n)`。

辅助空间：输入/输出字符O(n)。教学显式栈只保留一条平衡根叶路径上的待处理右邻居，O(log(n+1)+1)项，而非O(n)。也压入空区间，累计处理2n+1区间但不同时存活。C++用整数对vector，Go用native int对，Rust用i64对。Python另存n个答案列表引用和join字符串。Java全程分配2n+1个小int[]区间对象，同时待处理仅对数个，另有输入/答案字符及最终String。Rust String::from_utf8消耗输出Vec，无需另一份内容拷贝。教学版时间O(n)，总辅助空间O(n+1)，含空串。

注意事项：

- 行首或行尾可能有空格，它们也是文本的字符：只能去掉换行符；
- 文本中可能有连续的多个空格（测试 05）。

独立本地检查编码已知原文，并逐字节比较解码输出，含空格及末尾换行。

## 优化解法

优化的 C++ 解法用 `fgets` 把这一行读进 20003 字节的静态缓冲区（足够放下 20000 个
字符、回车、换行和结尾的零），并填写一个 20000 字节的静态输出数组，用 `fwrite`
输出，而不是用 `std::string` 和 `iostream`。它在半开区间上用普通递归重放顺序，而
不是用存放二元组的向量，因为 20000 个字符时深度最多约 15 层：
[1685_strings_optimized.cpp](1685_strings_optimized.cpp)。

优化的 Java 解法在半开区间上用普通递归重放顺序（20000 个字符时深度最多约
15 层），而不是用为每个字符分配两个 `int[]` 区间的 `ArrayDeque`：
[1685_strings_optimized.java](1685_strings_optimized.java)。

n≤20000时平衡递归最多同时16次调用，含空区间基例。C++始终静态预留20003+20000=40003字节内容，即使短串，另有O(log(n+1)+1)调用帧及stdio。Java保留输入String、n字符输出数组和递归帧，println(char[])不显式构造新输出String。Rust始终自动存储两20000字节数组（40000字节内容）及递归帧。固定容量由题定上限保证，区别于按实际长度动态分配。各版均保留空格并追加换行。

### 实测改进

以下成对测量说明历史资源差异，不定义当前准入规则。保留简单源码。负减少率表示开销增加。当前覆盖见下文。

- `1685_strings_optimized.cpp`: 时间降低 +0.00%; 内存降低 +71.13%; 基础版本: `1685_strings.cpp`.

- `1685_strings_optimized.java`: 时间降低 +14.68%; 内存降低 +60.05%; 基础版本: `1685_strings.java`.

`1685_strings_optimized.rs`. 保留一行编码文本，对输出切片递归回放中间、左、右的平衡遍历。保留首尾空格，只去掉 CR/LF。两个各 20000 字节的固定数组替代 String、动态输出和显式区间栈。每个字符访问一次，时间 O(n)。显式存储为 40000 字节加 O(log(n+1)) 递归帧；题目上界保证数组容量足够。 Rust 版本通过 C 运行库读写，不保留解码后的输入 String，也不构造格式化的输出 String。保留简单版本及其 Accepted。

与 `1685_strings.rs` 相比：时间 0.062 s → 0.046 s；内存 248 KB → 88 KB。

## 各语言说明

采用统一[排名规则](../../RATING_CRITERIA.md)，无单独第一或提升30%准入。除Go/教学Java外，展示结果都低于1024KB只比时间。C++两版时间1/68均合格；Java由递归版覆盖（时间4/125），教学版未达联合名次但保留清晰正确用途。

Go有两个精确版本对手，第二#10517455（0.031 s / 1292 KB）给出上限0.046 s / 1485.80 KB，我方0.031 s / 1228 KB两项合格。CPython八个精确对手，第三#11125646（0.078 s / 832 KB）给出时间上限0.093 s，我方0.078 s / 536 KB只比时间合格。普通前十不能替代小样本比较。Rust当前版无对手，同语言旧版回退有三个，两版按普通时间名次4/4合格，不是空样本或改进准入。教学C++/Go/Python/Rust可覆盖无需同源副本，保留现有不同替代。Accepted/编译器/时间/内存对及标记全部保留。

## 解答

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1685_strings.cpp](1685_strings.cpp) | G++ 13.2 x64 | strings | O(n) | AC | 0.015 s | 388 KB | 11288861 |
| [1685_strings.go](1685_strings.go) | Go 1.14 x64 | strings | O(n) | AC | 0.031 s | 1228 KB | 11288862 |
| [1685_strings.java](1685_strings.java) | Java 1.8 | strings | O(n) | AC | 0.109 s | 1672 KB | 11288864 |
| [1685_strings.py](1685_strings.py) | Python 3.12 x64 | strings | O(n) | AC | 0.078 s | 536 KB | 11288863 |
| [1685_strings.rs](1685_strings.rs) | Rust 1.75 x64 | strings | O(n) | AC | 0.062 s | 248 KB | 11288865 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1685_strings_optimized.cpp](1685_strings_optimized.cpp) | G++ 13.2 x64 | strings | O(n) | AC | 0.015 s | 112 KB | 11307312 |
| [1685_strings_optimized.java](1685_strings_optimized.java) | Java 1.8 | strings | O(n) | AC | 0.093 s | 668 KB | 11307316 |
| [1685_strings_optimized.rs](1685_strings_optimized.rs) | Rust 1.75 x64 | strings | O(n) | AC | 0.046 s | 88 KB | 11325106 |
