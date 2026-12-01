# 1493. 离幸运只差一步

[Timus 1493](https://acm.timus.ru/problem.aspx?space=1&num=1493) · 难度 47 · implementation

原题作者 Vladimir Yakovlev，出自 2006 年 10 月 14 日第十三届斯维尔德洛夫斯克州中学生团体程序设计锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

**当前源码验证。** 下方当前解法表已将修改后的文件与源码验证通过的Accepted提交关联。此前关于待提交或历史表项的审查记录描述重新提交前的阶段；其中等待Accepted的说明已由本次验证取代。每行的时间和内存均来自该行列出的同一次提交。独立简单版本为便于理解而保留，不作为优化目标。

## 任务

车票号码是六位数，前导零也算在内；若前三位与后三位的数字和相等，车票就是幸运的。
给定车票的两个和恰好相差一。若前一张或后一张车票是幸运的，输出 "Yes"，否则输出
"No"。

时间限制：1 秒。内存限制：64 MB。

## 输入

车票的六位数字。

## 输出

"Yes" 或 "No"。

## 检查

仅删除输出末尾的空白后比较完整文本。答案必须是大小写一致的 `Yes` 或 `No`；不接受开头空白、多余记号或其他字符。

## 样例

### 样例 1

输入:

```
715068
```

输出:

```
Yes
```

### 样例 2

输入:

```
445219
```

输出:

```
No
```

### 样例 3

输入:

```
012200
```

输出:

```
Yes
```

## 解法

检查前后两个整数票号，分别比较三位半号的数位和；前导零的贡献为零。原数位和不同，所以输入既非 000000 也非 999999，两个邻号均合法。重新计算邻号数位和可正确处理全部进位和借位。简单 Python 源码把每个邻号格式化为六位字符串；C++、Go、Java、Rust 使用除法和余数求和。固定六位票号下，时间及辅助算术状态均为 O(1)：最多两个邻号、六个数字及短答案。Python、Rust 的全量输入读取还保留 I 字节；双元素容器及 Python 六字符字符串均有界，不随票号数值增长。

注意事项：

- 号码可能以零开头，这些零也是数字（测试 03）；把前导 0 当作八进制前缀的读法会
  出错；
- 跨过中间的进位或借位会同时改变两半，例如从 100000 到 099999（测试 06、08、
  09）；
- 邻居 000000 和 999999 也是幸运车票（测试 04、05）。

## 优化解法

优化解法（Java、Rust）检查同样的两个相邻号码，并省去了范围检查：车票既不是
000000 也不是 999999，所以两个相邻号码都是车票。Rust 用 `write_all` 输出字节串形
式的答案：0.031 s，而不是 0.062 s，内存不变。

优化的 Java 解法直接从 `System.in` 逐字节解析六位数字，而不是使用 `Scanner`：
0.078 s，而不是 0.140 s；308 KB，而不是 1596 KB。

通过整除和取余计算数位和，无需为相邻票号构造十进制字符串。通过的提交 11302025 用时 0.078 秒、占用 372 KB；简单版用时 0.062 秒、占用 376 KB。记录的运行时间高于简单版。

### 新的已通过版本

以下版本使用统一的[排名标准](../../RATING_CRITERIA.md)，并具有精确源码的 Accepted 证据。此前的性能讨论记录历史提交及快照，不构成另一套现行准入规则。有意义的简单版本及此前不同的实现均保留。

`1493_math_parsing_optimized.go` 仅计算一次两半的数位和，之后按准确进位、借位及边界保护更新邻号的和。用有界的可补充缓冲区直接解析十进制整数。输出是选定的 `Yes`/`No` 字节片段，循环推进以完成部分写入；没有通用数值格式化器或重复使用的答案缓冲。这只是相同固定宽度票号检查的常数因子差异。

Accepted #11329147 (Go 1.14 x64): **0.015 s / 792 KB**. 历史对照: `1493_implementation.go` (Go 1.14 x64) — 0.031 s / 1064 KB (#11287207).

## 语言说明

简单 Python 使用六字符字符串，算术版本避免这些临时字符串。Java 用字节输入代替 Scanner；优化 Rust 去掉多余边界检查并写入字节字面量。这些差异不改变固定宽度算法的 O(1) 复杂度。保留下方配对测量，包括优化 Python 提交比简单版更慢的事实。

待精确源码验证：`1493_math_parsing_optimized.go` 修正输出注释，并为原有的三位半号宽度命名常量。数值及算法分支未变。Accepted #11329147 和表中指标属于先前的源码字节；本版本需要新的 Accepted。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1493_implementation.cpp](1493_implementation.cpp) | G++ 13.2 x64 | implementation | O(1) | AC | 0.015 s | 124 KB | 11287206 |
| [1493_implementation.go](1493_implementation.go) | Go 1.14 x64 | implementation | O(1) | AC | 0.031 s | 1064 KB | 11287207 |
| [1493_implementation.java](1493_implementation.java) | Java 1.8 | implementation | O(1) | AC | 0.140 s | 1596 KB | 11287209 |
| [1493_implementation.py](1493_implementation.py) | Python 3.12 x64 | implementation | O(1) | AC | 0.062 s | 376 KB | 11287208 |
| [1493_implementation.rs](1493_implementation.rs) | Rust 1.75 x64 | implementation | O(1) | AC | 0.062 s | 224 KB | 11287210 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1493_implementation_optimized.java](1493_implementation_optimized.java) | Java 1.8 | implementation | O(1) | AC | 0.078 s | 308 KB | 11303750 |
| [1493_implementation_optimized.rs](1493_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(1) | AC | 0.031 s | 224 KB | 11303611 |
| [1493_implementation_optimized.py](1493_implementation_optimized.py) | Python 3.12 x64 | implementation | O(1) | AC | 0.078 s | 372 KB | 11302025 |
| [1493_math_parsing_optimized.go](1493_math_parsing_optimized.go) | Go 1.14 x64 | math, parsing | O(1) | AC | 0.015 s | 788 KB | 11333018 |
