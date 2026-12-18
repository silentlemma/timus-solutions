# 2100. 统计宾客并避开十三

[Timus 2100](https://acm.timus.ru/problem.aspx?space=1&num=2100) · 难度 29 · implementation

原题作者 Alexey Danilyuk，出自 2016 年乌拉尔联邦大学青少年锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

一对新人邀请了 n 位朋友；回复 `name+one` 表示这位朋友带一位伴侣来。所有人与新人坐在同一张桌子旁，如果恰好有 13 人，就加一个假人。每个座位 100 美元。输出晚宴的花费。时间限制 1 秒，内存限制 64 MB。

## 输入

首行是整数n，1 ≤ n ≤ 20。接下来的n行各有一条回复`name[+one]`：名字最多20个拉丁字母，可附加小写字面后缀`+one`。两位主人另计；伴侣不属于原来邀请的朋友。最长回复24字符。

## 输出

以美元计的花费。

## 评测方式

本地采用精确比较：run_tests.same对完整实际与期望文本执行rstrip()后比较，仅忽略整个输出末尾空白。开头空白、额外输出、内部空格及不同整数表示仍有区别。输出一个整数费用；没有浮点容差。

## 样例

### 样例 1

输入：

```
4
Ada
Boris
Cleo
Drew
```

输出：

```
600
```

### 样例 2

输入：

```
8
Eve+one
Faye
Gale+one
Hale
Ira
Juno
Kira+one
Liam
```

输出：

```
1400
```

## 解法

从两位主人开始，以 `+one` 结尾的回复加 2，否则加 1，把 13 变成 14，再乘以 100。

第一个自编样例有四位不带伴侣的朋友及两位主人，费用600。第二个有八位朋友、三位伴侣及两位主人：加假人前13人，之后付14个座位的钱，即1400。

设I为输入字节数，T为最长行／词元跨度。 各版本读取O(I)，回复长度有界时为O(n)，人数状态为常数。

保留实现的空间（包括输入与输出）：Rust (基础版): `O(I)`; Python/C++/Go (基础版): `O(T)`; Java (基础版): `O(I)`; C++/Go/Java/Rust (单独保留的替代版): `O(1)`. 这里 n 为回复数量，I 为输入字节数，T 为最长行或词元的长度。规范且有界的字段可使输入项为常量。数学算法及表格时间界保持不变。

最多42个付费座位共4200；替换人数13只增加一个虚拟座位。

## 优化解法

优化的 C++ 解法用 `scanf` 代替 `iostream`，把回复读入 25 字节的缓冲区，并统计含 有 `+` 的回复，因为只有以 `+one` 结尾的回复才含有它.

优化的 Java 解法按 1 KB 分块读入，并和 C++ 解法一样逐字节统计回复中的 `+`，而不 是使用 `Scanner` 和字符串.

逐字节扫描邀请名单，每遇到加号就多计一位来宾。

**Rust。** 以有界字节流读取邀请，仅保留识别 +one 所需的四字节后缀。 不保存完整输入或邀请字符串，人数规则不变。 在当前输入块内遍历连续数字，游标保持为局部变量，直到词元或块边界才更新共享位置，从而避免逐位调用字节读取函数。负值累积支持有符号最小值，无须逐位判断符号；保留 EOF 和可选符号处理。

Go 优化版逐字节扫描邀请记号并统计加号。名字只含拉丁字母且不允许其他后缀，因此数加号等价于检查 +one。

## 各语言说明

易读基础实现已为 Python 提供满足标准且源代码已验证的语言族覆盖，因此这些语言族不需要额外快速文件。表格保留每个剩余实现自己的Accepted及成对测量。

应用统一时间下限后的表内成对比较：C++: 记录时间和内存均更低; Java: 记录时间和内存均更低; Go: 比较时间相同且记录内存更低; Rust: 记录时间和内存均更低。这些观察支持保留的角色；专用解析与输出增加实现细节，单次运行不能证明可重复的因果加速。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [2100_implementation.cpp](2100_implementation.cpp) | G++ 13.2 x64 | implementation | O(I) time; O(T) space | AC | 0.031 s | 396 KB | 11303533 |
| [2100_implementation.go](2100_implementation.go) | Go 1.14 x64 | implementation | O(I) time; O(T) space | AC | 0.031 s | 1076 KB | 11294707 |
| [2100_implementation.java](2100_implementation.java) | Java 1.8 | implementation | O(I) time; O(I) space | AC | 0.140 s | 1572 KB | 11303534 |
| [2100_implementation.py](2100_implementation.py) | Python 3.12 x64 | implementation | O(I) time; O(T) space | AC | 0.078 s | 420 KB | 11294708 |
| [2100_implementation.rs](2100_implementation.rs) | Rust 1.75 x64 | implementation | O(I) time; O(I) space | AC | 0.046 s | 236 KB | 11294714 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [2100_implementation_optimized.cpp](2100_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(I) time; O(1) space | AC | 0.015 s | 128 KB | 11303968 |
| [2100_implementation_optimized.java](2100_implementation_optimized.java) | Java 1.8 | implementation | O(I) time; O(1) space | AC | 0.093 s | 364 KB | 11303969 |
| [2100_implementation_optimized.go](2100_implementation_optimized.go) | Go 1.14 x64 | implementation | O(I) time; O(1) space | AC | 0.031 s | 900 KB | 11334929 |
| [2100_parsing_optimized.rs](2100_parsing_optimized.rs) | Rust 1.75 x64 | parsing | O(I) time; O(1) space | AC | 0.031 s | 48 KB | 11334940 |
