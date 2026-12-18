# 1446. 按学院稳定分组

[Timus 1446](https://acm.timus.ru/problem.aspx?space=1&num=1446) · 难度 91 · implementation

原题作者 Stanislav Vasiliev，出自 2006 年 3 月 24–25 日第十届乌拉尔大学生团体程序设计锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

N 名新生（1 ≤ N ≤ 1000）被分进各学院；按分院仪式的顺序，每名新生先有一行名字
（拉丁字母、空格和连字符，不超过 200 个字符），下一行是学院。按斯莱特林、赫奇帕
奇、格兰芬多、拉文克劳的顺序输出名单：学院名加冒号，然后按仪式顺序每行一个学
生，名单之间空一行。每个学院至少分到一名学生。

时间限制：1 秒。内存限制：64 MB。

## 输入

N，然后 2N 行：每名学生的名字和学院。

## 输出

四份名单。

## 评测方式

专用检查器规范化 CRLF/CR 换行，允许末尾换行字符，但保留每个姓名中的空格，包括最后一个姓名。学院顺序、冒号、姓名拼写、分院顺序和学院之间的空行必须完全一致。

## 样例

### 样例 1

输入:

```
6
Mira Stone
Ravenclaw
Leon North
Slytherin
Iris Vale
Ravenclaw
Owen Fox
Gryffindor
Nora Reed
Hufflepuff
Zed Lake
Slytherin
```

输出:

```
Slytherin:
Leon North
Zed Lake

Hufflepuff:
Nora Reed

Gryffindor:
Owen Fox

Ravenclaw:
Mira Stone
Iris Vale
```

## 解法

因为名字里有空格，所以按行读入，把每个名字追加到所属学院的名单里；然后按要求的
顺序输出名单。名字只去掉换行符，内部的空格原样保留。共 `O(N)` 行。

简单版辅助空间 O(N+S)，S 为所有名字字符总数；输出前保留每个名字和学院列表项。全量读取输入的版本还保留 I 字节。处理为 O(I+O) 字节操作；表中 O(N) 将 200 字符名字上限视作常量。

注意事项：

- 按单词读入会把名字拆开（测试 01、03、04）；
- 学生的名字可能和学院同名（测试 03）；
- 输出中学院的顺序不是字母顺序。

## 优化解法

Python 为每个学院保存一个 bytearray，保持分院顺序。缓存二进制 readline，只从名字末尾去掉 CR/LF，不拆分整个输入。直接退出解释器前刷新答案。时间 O(I+O)，姓名存储 O(I)，其中 I、O 为输入和输出字节数。

Rust 逐行读取，在四个固定名称中查找学院，直接把姓名加入对应字节缓冲区，无需映射。Java 按 4 KB 块读取，用不同的首字母识别学院，把姓名字节复制到各学院的流，不创建姓名 String。C++ 用固定字符数组保存姓名，按学院分组指针。这些版本仍使用稳定分组算法，文本存储为线性规模。

## 语言说明

整行读取保留姓名中的空格和连字符；基础版本优先使用易读的字符串和容器。与确切源码对应的成对测量见表，采用共享[标准](../../RATING_CRITERIA.md)。C++ 小于时钟刻度的实测时间保留在表中，比较时按标准采用时间下限。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1446_implementation.cpp](1446_implementation.cpp) | G++ 13.2 x64 | implementation | O(N) | AC | 0.031 s | 520 KB | 11286303 |
| [1446_implementation.go](1446_implementation.go) | Go 1.14 x64 | implementation | O(N) | AC | 0.015 s | 1672 KB | 11286304 |
| [1446_implementation.java](1446_implementation.java) | Java 1.8 | implementation | O(N) | AC | 0.125 s | 2324 KB | 11286306 |
| [1446_implementation.py](1446_implementation.py) | Python 3.12 x64 | implementation | O(N) | AC | 0.062 s | 1520 KB | 11286305 |
| [1446_implementation.rs](1446_implementation.rs) | Rust 1.75 x64 | implementation | O(N) | AC | 0.015 s | 980 KB | 11286307 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1446_implementation_optimized.java](1446_implementation_optimized.java) | Java 1.8 | implementation | O(N) | AC | 0.062 s | 1180 KB | 11303748 |
| [1446_implementation_optimized.py](1446_implementation_optimized.py) | Python 3.12 x64 | implementation | O(N) | AC | 0.046 s | 792 KB | 11335938 |
| [1446_implementation_optimized.rs](1446_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(N) | AC | 0.015 s | 492 KB | 11303607 |
| [1446_implementation_optimized.cpp](1446_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(N) | AC | 0.001 s | 416 KB | 11303747 |
