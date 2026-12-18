# 1792. 纠正七位奇偶校验字

[Timus 1792](https://acm.timus.ru/problem.aspx?space=1&num=1792) · 难度 84 · implementation

原题作者 Sofia Tekhazheva（由 Olga Soboleva 准备），出自 2010 年乌拉尔地区团体程序设计竞赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

合法七位字为 d₁,d₂,d₃,d₄,p₁,p₂,p₃，满足 p₁=d₂⊕d₃⊕d₄、p₂=d₁⊕d₃⊕d₄、p₃=d₁⊕d₂⊕d₄。每值为0或1，⊕表示异或。合法字中至多一位被改动，恢复汉明距离至多一的合法字。这些方程完整给出原图编号顺序，无需查看图。

时间限制：1.0秒。内存限制：64MB。

## 输入

一行包含七个以空格分隔的二进制整数（0 或 1）：先是四个数据位，再是三个校验位，顺序如上所述。

## 输出

一个正确编码的七个比特，与输入至多有一处不同。

## 评测方式

按原顺序恰好输出七个标准0/1词元。恢复字唯一，因此精确比较词元。忽略空白，多余/缺少词元、错误位、显式符号或前导零与期望写法不同时失败，无数值容差。

## 样例

### 样例 1

输入：

```
1 0 1 0 1 1 1
```

输出：

```
1 0 1 0 1 0 1
```

### 样例 2

输入：

```
0 1 1 0 0 1 1
```

输出：

```
0 1 1 0 0 1 1
```

## 解法

基础实现先尝试原字，再尝试七种单比特翻转，三条方程全成立才合法。Python/Rust 构造八个候选列表/向量，C++/Go/Java 原位翻转并撤销。固定七位域下两者逻辑时间/状态均 O(1)。

按综合征位0,1,2编号，d₁,d₂,d₃,d₄,p₁,p₂,p₃ 的列为6,5,3,7,1,2,4，即全部互异非零三位模式。一位或两位改变均不能保持所有校验，故不同合法字距离至少三。16个合法字的半径一邻域互不相交，各有8字，覆盖全部128输入；每个输入都有唯一距离≤1答案。独立最近码字枚举不使用综合征解码即可验证。

首个自编样例仅把 p₂ 从1改0，四个数据位保留；第二个非均匀合法字不变。不要将位置换成另一种习惯的汉明码布局。

L 为含空白的物理输入长度。所有 Python、基础 Rust 及优化 Go 读取全文，输入时间/空间 O(L)，尽管字逻辑 O(1)。候选副本仅为八个七元素字。基础 C++/Java/Go 与原生逐字符/综合征版本用有界存储增量读取，但读取 L 字节仍需 O(L) 时间。答案包含七个 ASCII 数字、六个空格及行结束符：使用 LF 时为 14 字节，CRLF 时为 15 字节。Java 和 Python 的显式答案字节数组使用 LF。

基础 PyPy 综合征替代版由七个整数算综合征，定位受影响列，刷新 stdout 后 os._exit(0)。

## 优化解法

单独的Java字符输入实现保留逐位翻转尝试，并写出14字节答案数组。改变的是有界I/O和表示，不是纠错规则。五种易读基础实现及其注释均保留。

Rust 使用固定七字节字和三位综合征，与各受影响校验列比较。C运行时 getchar/putchar 避免保存整个输入 String 和构造格式化输出。

独立打包 CPython 将七位存于一个整数，以掩码计奇偶并翻转相同列。restore 返回14字节模板，直接写字节后退出，无需刷新 TextIO。掩码和七列解码器来自校验方程，不是128种输入的答案表。进程收尾无可移植性能保证。

Go 替代版保留试翻位，用 ioutil.ReadAll 读全部字节，输入存储有意为 O(L)。类型化 token 转换和64字节输出容量代替 fmt，fastWord 临时格式化固定七元素字。逻辑状态为常数，物理输入存储并非如此。

记录对比：Java：时间和内存均更低; Rust：时间相同、内存更少; Python：时间更低但内存更多; Go：时间相同、内存更少. 这些来自评测的成对测量，不保证跨平台加速。

## 各语言说明

统一[标准](../../RATING_CRITERIA.md)：所有语言族前十或前15%，低于1024 KB仅时间；1–10份精确编译器对手采用规定稀疏参考及相对/一刻度较大限。排除低于0.015 s外部时间。

Go 替代版内存低于豁免阈值，按时间达标；基础版未过必需内存比较。Rust 无当前编译器对手，明确回退同族历史版本，两个版本按普通数值排名达标，不对该回退套精确编译器小群体规则。依据保存审计，非实时排名或因内存节省准入。

易读基础实现已为 C++ 提供满足标准且源代码已验证的语言族覆盖，因此这些语言族不需要额外快速文件。表格保留每个剩余实现自己的Accepted及成对测量。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|---|---|---|---|---|---|---|---|
| [1792_implementation.cpp](1792_implementation.cpp) | G++ 13.2 x64 | implementation | O(1) | AC | 0.015 s | 396 KB | 11303512 |
| [1792_implementation.go](1792_implementation.go) | Go 1.14 x64 | implementation | O(1) | AC | 0.031 s | 1168 KB | 11289857 |
| [1792_implementation.java](1792_implementation.java) | Java 1.8 | implementation | O(1) | AC | 0.156 s | 1604 KB | 11303513 |
| [1792_implementation.py](1792_implementation.py) | Python 3.12 x64 | implementation | O(1) logical work; O(L) input time/storage | AC | 0.093 s | 464 KB | 11303514 |
| [1792_implementation.rs](1792_implementation.rs) | Rust 1.75 x64 | implementation | O(1) logical work; O(L) input time/storage | AC | 0.046 s | 228 KB | 11303515 |
| [1792_bitmask.py](1792_bitmask.py) | PyPy 3.10 x64 | bitmask | O(1) logical work; O(L) input time/storage | AC | 0.171 s | 264 KB | 11338193 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|---|---|---|---|---|---|---|---|
| [1792_implementation_optimized.java](1792_implementation_optimized.java) | Java 1.8 | implementation | O(1) | AC | 0.109 s | 380 KB | 11303516 |
| [1792_bitmask_optimized.rs](1792_bitmask_optimized.rs) | Rust 1.75 x64 | bitmask | O(1) | AC | 0.046 s | 60 KB | 11324860 |
| [1792_bitmask_optimized.py](1792_bitmask_optimized.py) | Python 3.12 x64 | bitmask | O(1) logical work; O(L) input time/storage | AC | 0.078 s | 780 KB | 11335771 |
| [1792_implementation_optimized.go](1792_implementation_optimized.go) | Go 1.14 x64 | implementation | O(1) logical work; O(L) input time/storage | AC | 0.031 s | 988 KB | 11328650 |
