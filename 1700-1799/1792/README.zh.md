# 1792. 纠正七位奇偶校验字

[Timus 1792](https://acm.timus.ru/problem.aspx?space=1&num=1792) · 难度 84 · implementation

原题作者 Sofia Tekhazheva（由 Olga Soboleva 准备），出自 2010 年乌拉尔地区团体程序设计竞赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

**当前注释修订的 Accepted。** `1792_bitmask_optimized.py` — #11335771, 0.078 s / 780 KB. 可执行算法未改变。每组时间与内存来自对应精确源码的同一次提交；下方此前的比较仅作历史记录。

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

## 优化解法

五份简单文件与实质注释保留。逐字符 C++/Java 保持试翻转。C++ #11303639 为0.031 s /84 KB，基础 #11303512 为0.015 s /396 KB：更慢但更省内存，旧文“相同时间”错误，星号保留。Java #11303516 为0.109 s /380 KB，基础 #11303513 为0.156 s /1604 KB，输出一个14字节数组。

Rust #11324860 用固定七字节及三位综合征，比对受影响校验列。C getchar/putchar 避免全文 String 和格式化输出；自身0.046 s /60 KB对基础 #11303515 的0.046 s /228 KB。相同显示时间不证明加速。

**仅修改注释并重新提交之前的历史测量。** PyPy #11325479（1792_bitmask.py）从七整数算综合征，定位单/双/全校验列，刷新 stdout 后 os._exit(0)。其0.14 s /264 KB慢于基础 #11303514 的0.093 s /464 KB。CPython #11327532（1792_bitmask_optimized.py）把同样位打包成整数，掩码求奇偶并翻相同列；restore 返回14字节模板，main 原始写入后 _exit(0)，没有待刷新的缓冲 stdout。独立指标0.078 s /828 KB更快但比基础内存更多。掩码和七列不是128输入答案表，不保证跨环境启动/退出收益。

Go #11328650 保留试翻转并用 ioutil.ReadAll 读全文：O(L)空间，不是补充流。类型化解析及64字节输出容量替换 fmt，fastWord 临时格式化固定七元素。其0.031 s /988 KB与基础 #11289857 的0.031 s /1168 KB独立配对。逻辑状态常量，物理输入存储不是。

## 各语言说明

统一[标准](../../RATING_CRITERIA.md)：所有语言族前十或前15%，低于1024 KB仅时间；1–10份精确编译器对手采用规定稀疏参考及相对/一刻度较大限。排除低于0.015 s外部时间，无额外第一名或30%改进规则。

**仅修改注释并重新提交之前的历史测量。** 缓存 C++111对手，基础时间1/112通过，逐字符82/112不通过并保留星，尽管84 KB内存1/112。Java102，优化13/103进入前15%，基础时间78/103及内存58/103不通过。Python 当前语言族68（41CPython、27PyPy），选定打包CPython时间1/69通过，828 KB下内存68/69忽略；实际无星号，旧文声称保留星号错误。基础Python17/69及旧PyPy63/69不通过，独立PyPy替代版保留星。

Go有一个精确对手 #9091365，为0.031 s /984 KB，限0.046 s /1131.60 KB。基础0.031 s /1168 KB内存失败；优化0.031 s /988 KB自身低于1024 KB，按时间通过。Rust无当前对手，同语言回退有一Rust1.58，两版时间2/2按排名通过并忽略内存，旧编译器回退不适用精确编译器稀疏相对规则。Rust数值准入，非未知或因内存降低准入。均为缓存观察，不混合真实指标对。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1792_implementation.cpp](1792_implementation.cpp) | G++ 13.2 x64 | implementation | O(1) | AC | 0.015 s | 396 KB | 11303512 |
| [1792_implementation.go](1792_implementation.go) | Go 1.14 x64 | implementation | O(1) | AC | 0.031 s | 1168 KB | 11289857 |
| [1792_implementation.java](1792_implementation.java) | Java 1.8 | implementation | O(1) | AC | 0.156 s | 1604 KB | 11303513 |
| [1792_implementation.py](1792_implementation.py) | Python 3.12 x64 | implementation | O(1) logical work; O(L) input time/storage | AC | 0.093 s | 464 KB | 11303514 |
| [1792_implementation.rs](1792_implementation.rs) | Rust 1.75 x64 | implementation | O(1) logical work; O(L) input time/storage | AC | 0.046 s | 228 KB | 11303515 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1792_implementation_optimized.cpp](1792_implementation_optimized.cpp) \* | G++ 13.2 x64 | implementation | O(1) | AC | 0.031 s | 84 KB | 11303639 |
| [1792_implementation_optimized.java](1792_implementation_optimized.java) | Java 1.8 | implementation | O(1) | AC | 0.109 s | 380 KB | 11303516 |
| [1792_bitmask.rs](1792_bitmask.rs) | Rust 1.75 x64 | bitmask | O(1) | AC | 0.046 s | 60 KB | 11324860 |
| [1792_bitmask.py](1792_bitmask.py) \* | PyPy 3.10 x64 | bitmask | O(1) logical work; O(L) input time/storage | AC | 0.14 s | 264 KB | 11325479 |
| [1792_bitmask_optimized.py](1792_bitmask_optimized.py) | Python 3.12 x64 | bitmask | O(1) logical work; O(L) input time/storage | AC | 0.078 s | 780 KB | 11335771 |
| [1792_implementation_optimized.go](1792_implementation_optimized.go) | Go 1.14 x64 | implementation | O(1) logical work; O(L) input time/storage | AC | 0.031 s | 988 KB | 11328650 |

\* Accepted；尚未达到 [RATING_CRITERIA.md](../../RATING_CRITERIA.md) 中的排名目标，可继续优化。
