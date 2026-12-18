# 1685. 按中点遍历顺序解码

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

检查器要求一行 ASCII 字符，以 LF 或 CRLF 结尾。它将答案重新编码后与输入逐字节比较，保留首尾空格。测试包括空行、嵌套的偶数长度区间以及最大长度。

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
   A, B! ?
```

输出：

```
  A, B!  ?
```

## 解法

加密按固定顺序访问文本的位置：区间的中点，然后左区间，然后右区间。
这个顺序只取决于 n，所以重放这个顺序，把密文的第 i 个字符放到第 i 个被访问的位置。
对从 0 开始编号的区间 lo..hi，中点是 (lo + hi) div 2。用显式栈代替递归，尽管递归深度只有约 log n。`O(n)`。

辅助空间：输入/输出字符O(n)。教学显式栈只保留一条平衡根叶路径上的待处理右邻居，O(log(n+1)+1)项，而非O(n)。也压入空区间，累计处理2n+1区间但不同时存活。C++用整数对vector，Go用native int对，Rust用i64对。Python另存n个答案列表引用和join字符串。Java全程分配2n+1个小int[]区间对象，同时待处理仅对数个，另有输入/答案字符及最终String。Rust String::from_utf8消耗输出Vec，无需另一份内容拷贝。教学版时间O(n)，总辅助空间O(n+1)，含空串。

注意事项：

- 行首或行尾可能有空格，它们也是文本的字符：只能去掉换行符；
- 文本中可能有连续的多个空格（测试 05）。

检查器测试允许 LF 和 CRLF 两种行尾，拒绝缺少换行符、多出一行或改动首尾空格的答案。

## 优化解法

三个版本都用递归代替存放区间端点对的显式栈。非空半开区间 [lo, hi) 的左中点为 (lo + hi − 1) div 2。每个子区间的长度至多为原来的一半，即使有 20000 个字符，算上空叶子也最多同时有 16 层调用。遍历耗时 O(n+1)，占用 O(1+log(n+1)) 的栈空间。

C++ 用 20003 字节的静态输入缓冲区，留出 CRLF 和终止符的位置，只写出 20000 字节静态输出数组的有效部分。Rust 通过 C 运行库逐字节读写，使用两个各 20000 字节的局部数组，在第二个数组的切片中解码。Java 读入整行，直接填充字符数组，无需为每个区间分配对象。

## 各语言说明

表中 C++ 的耗时相同，内存更少。Java 和 Rust 两项指标均有改善。Go 和 Python 的基础版已满足标准。本题使用 ASCII 字符，可以按字节确定位置。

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
