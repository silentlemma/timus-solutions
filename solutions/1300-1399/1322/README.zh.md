# 1322. 从排序后的循环移位还原字符串

[Timus 1322](https://acm.timus.ru/problem.aspx?space=1&num=1322) · 难度 179 · strings

原题创意来自 Alexander Klepinin，由 Alexander Klepinin 和 Stanislav Vasiliev 准备，出自 2004 年 3 月 11–16 日在叶卡捷琳堡举行的第八届乌拉尔大学生团体程序设计锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

加密器取一段最多 100 000 个字符的文本，写出它的所有循环移位并排序，然后输出排好序的表格的最后一列，以及
原文所在行的编号 K。给定 K 和最后一列，还原文本。字符为字母和下划线，顺序是 A 到 Z，然后 `_`，然后 a 到 z。

时间限制：0.25 秒。内存限制：64 MB。

## 输入

第一行整数 K，第二行为长度 n 的末列字符串，1 ≤ K ≤ n ≤ 100000。行号按
字典序递增从 1 开始。保证输入是所述编码器的有效输出；周期文本的相同行可
表示同一个原文。

## 输出

原文。

## 评测方式

按词元比较（`tests/tests.json` 的 `judging: tokens`）：恰好一个解码消息词元，
保留大小写和下划线。要求输出一行，周围空白不影响比较。

## 样例

### 样例 1

输入：

```
2
_toCocCa
```

输出：

```
Coco_Cat
```

## 解法

在 Burrows–Wheeler 变换表中，将以 c 结尾的各行的末字符移到开头，组内字典序保持不变。因此末列第 j 个 c 对应首列第 j 个 c。对末列下标稳定排序就得到逆映射。行号从零开始时，order[r] 行等于第 r 行循环左移一位。

从 K−1 开始。先转到 order[r]，再输出该行末字符，即移动前的首字符。重复 n 次还原原文。相同的旋转可以互换，所以周期串即使提前回到起点也要输出恰好 n 个字符。ASCII 中下划线位于大小写字母之间。

## 优化解法

C++ 和 Java 将行号与字符打包为 32 位。小于 100000 的行号需要 17 位，ASCII 用七位。一次访问取得两者，结果流式输出。C++ 按最大长度分配列和下标数组，Java 使用定长列和 n 个打包条目。Rust 用原生入口和缓冲读取，保留完整末列、u32 下标和解码字节，最后刷新输出。C++ 按 0.015 秒的比较下限计算时耗时相同，内存减少。Rust 两项指标都改善。Java 在相同时间下节省内存。

## 各语言说明

Python 使用稳定比较排序，最坏时间 O(n log(n+1))。其余版本用 O(n+128) 计数排序。读取 I 字节和输出另需 O(I+n)。动态空间为线性加保留的输入，Python 及基础 Rust、Java 保存全部输入。容量 C = 100000 时，快速 C++ 和 Java 的数组分别占 O(C+128) 和 O(C+n+128)。测试为小样例重建旋转表并检查所有相等行。

## 解答

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1322_strings.cpp](1322_strings.cpp) | G++ 13.2 x64 | strings | O(n) | AC | 0.015 s | 1036 KB | 11284953 |
| [1322_strings.go](1322_strings.go) | Go 1.14 x64 | strings | O(n) | AC | 0.015 s | 2624 KB | 11284954 |
| [1322_strings.java](1322_strings.java) | Java 1.8 | strings | O(n) | AC | 0.093 s | 3152 KB | 11284956 |
| [1322_strings.py](1322_strings.py) | Python 3.12 x64 | strings | O(n log n) | AC | 0.078 s | 6308 KB | 11284955 |
| [1322_strings.rs](1322_strings.rs) | Rust 1.75 x64 | strings | O(n) | AC | 0.031 s | 1108 KB | 11284957 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1322_strings_optimized.cpp](1322_strings_optimized.cpp) | G++ 13.2 x64 | strings | O(n) | AC | 0.001 s | 588 KB | 11307290 |
| [1322_strings_optimized.java](1322_strings_optimized.java) | Java 1.8 | strings | O(n) | AC | 0.093 s | 924 KB | 11307302 |
| [1322_strings_implementation_optimized.rs](1322_strings_implementation_optimized.rs) | Rust 1.75 x64 | strings, implementation | O(n) | AC | 0.015 s | 620 KB | 11331105 |
