# 1352. 按序查询已知梅森素数指数

[Timus 1352](https://acm.timus.ru/problem.aspx?space=1&num=1352) · 难度 132 · number_theory

原题作者 Vladimir Yakovlev，出自 2005 年 3 月中学生锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

梅森素数是形如 2^p − 1 的素数。给出 T 个询问，每个询问一个数 N ≤ 38，输出按从小到大顺序第 N 个梅森素数的
指数 p。

时间限制：1 秒。内存限制：64 MB。

## 输入

T，然后是 T 行，每行一个 N。

## 输出

T 行，每行一个指数。

## 评测方式

仓库测试精确比较输出记号，记号之间的空白分隔不影响结果。

## 样例

### 样例 1

输入：

```
4
1
4
8
38
```

输出：

```
2
7
31
6972593
```

## 解法

没有程序能在一秒内找到这些素数：第 38 个指数是 6 972 593，即使检验一个这么大的数也需要巨大的计算量。前 38 个
梅森素数的顺序早已确定，所以解答把它们的指数列表存为常量表，每个询问直接按下标查表。`O(T)`。

注意事项：

- N 从 1 开始计数：第一个梅森素数是 2² − 1 = 3，指数为 2（测试 03）；
- 所有指数都能放进 32 位整数。

保留的表是已命名科学序列 [OEIS A000043](https://oeis.org/A000043) 的前 38 项，即梅森素数指数。它来自已识别的公开序列，并非自定义预生成答案；本实现不声称在运行时搜索这些素数。

## 优化解法

当前 Java 成对记录的时间和内存都低于基础版本。Go 的比较时间相同，实测内存更低；Rust 在应用统一的 0.015 秒下限后也与基础版本时间相同，实测内存更低。每次比较都使用表格中对应精确源文件的 Accepted 时间与内存对。这些是完整程序的观测结果，不证明在所有硬件上都有稳定加速。

优化 Rust 使用同一固定指数表及 C 运行库的直接整数输入输出。易读 Rust 使用标准库缓冲行迭代与格式化输出。两者现在都流式处理查询批次；各自源码的成对测量列于表中。

以下版本使用统一的[排名标准](../../RATING_CRITERIA.md)，并具有精确源码的 Accepted 证据。此前的性能讨论记录历史提交及快照，不构成另一套现行准入规则。有意义的简单版本及此前不同的实现均保留。

Go 优化版. 在 256 字节补充缓冲上直接进行类型化转换，并完整写出紧凑输出。负整数直接以负值累积，覆盖有符号最小值，无需反射式输入或通用输出分派。 词元转换及数值输出按实际类型专门化，移除未使用的通用分支，保留算法和注释。 在当前输入块内转换完整数字段，仅在词元或块边界提交局部游标。负值累积支持有符号最小值，去掉逐位符号分支或读取调用，保留 EOF 和可选符号。

Java 优化版. 保留相同的 38 个梅森素数指数及 OEIS 引用。查询解析和答案格式化使用可复用的 1 KiB 字节缓冲，避免 StreamTokenizer、字符解码和临时十进制字符串。Runtime.halt(0) 前写完剩余字节。查询流不受缓冲大小限制，保留易读的标准库实现。

每份不同的优化源码必须凭自身精确字节的 Accepted 满足标准。时间和内存保持同一次实际提交的配对。评测计时波动不能证明稳定的普遍加速。

## 各语言说明

易读 CPython 实现现在逐行处理查询并逐步输出答案。其当前精确源码提交列在表中；早期保留全部输入的运行不能证明修订后字节。达标基础实现即可覆盖 Python，无需优化副本。

Rust 使用同语言旧编译器回退，包含三个合格对手。每份 Rust 源码按自身当前表格测量评估；样本并非为空，不需要无对手的定性例外。

固定的 38 项表占 O(1) 空间。所有版本逐步处理查询和回答，不保留 O(T) 输出容器。C++/Go/Java 使用有界流缓冲。基础 Python 和 Rust 仅保留当前行，输入输出峰值空间 O(B+W)，其中 B 为有界流缓冲，W 为最长物理输入行，包含计数行。C++ 和 Java 消费计数但不将其缩窄，基础 Python/Rust 跳过计数行；在合法输入中，剩余记录恰是 T 个查询。查表工作 O(T)，完整字节处理工作 O(I+T)，I 为输入字节数。

计数不会转换为定长整数循环上界：基础 Go 将计数词元读为字符串，优化 Go/Rust 跳过该词元，然后读取到 EOF；合法输入中恰好有 T 条查询。基础 Go 可能保存长度 W 的计数字符串，需 O(W) 字节；优化解析器只保留有界缓冲区。

## 解答

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1352_number_theory.cpp](1352_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(T) | AC | 0.015 s | 116 KB | 11340287 |
| [1352_number_theory.go](1352_number_theory.go) | Go 1.14 x64 | number_theory | O(T) | AC | 0.015 s | 1124 KB | 11340838 |
| [1352_number_theory.java](1352_number_theory.java) | Java 1.8 | number_theory | O(T) | AC | 0.078 s | 592 KB | 11340288 |
| [1352_number_theory.py](1352_number_theory.py) | Python 3.12 x64 | number_theory | O(T) | AC | 0.062 s | 384 KB | 11340295 |
| [1352_number_theory.rs](1352_number_theory.rs) | Rust 1.75 x64 | number_theory | O(T) | AC | 0.015 s | 220 KB | 11340290 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1352_number_theory_optimized.rs](1352_number_theory_optimized.rs) | Rust 1.75 x64 | number_theory | O(T) time; O(1) auxiliary space | AC | 0.015 s | 56 KB | 11340841 |
| [1352_parsing_optimized.go](1352_parsing_optimized.go) | Go 1.14 x64 | parsing | O(T) | AC | 0.015 s | 796 KB | 11340847 |
| [1352_number_theory_parsing_optimized.java](1352_number_theory_parsing_optimized.java) | Java 1.8 | number_theory, parsing | O(T) time; O(1) auxiliary space | AC | 0.046 s | 476 KB | 11340291 |

**当前测量。** 解法表记录所保留精确源码的选定 Accepted 结果。此前的性能比较描述历史提交；当前准入遵循统一的[排名标准](../../RATING_CRITERIA.md)。
