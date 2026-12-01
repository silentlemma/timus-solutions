# 1891. Ocean 语言

[Timus 1891](https://acm.timus.ru/problem.aspx?space=1&num=1891) · 难度 710 · parsing

原题作者 Alex Samsonov，出自 NEERC 2011 东部分区赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

对一系列变量声明进行类型检查。可用的类型为 `int`、`real` 和
`string`。每个声明用一次函数调用的返回值初始化新变量。声明类型可以
是上述三者之一，也可以是 `auto`，表示采用函数的返回类型。

函数可以重名。调用根据函数名和有序的参数类型列表选择函数，参数数量
也必须相同。实参只能是此前各行已声明的变量。类型必须完全一致，没有
隐式转换。函数名和变量名属于不同的命名空间，因此可以相同。

找出第一个错误的声明。同一行中按以下优先级检查错误：

- `Double declaration`：变量名已经声明；
- `Unknown variable`：至少一个实参尚未声明；
- `No such function`：不存在名字及参数类型均匹配的函数；
- `Invalid initialization`：显式声明的类型与返回类型不同。

如果整个程序正确，按声明顺序列出所有 `auto` 变量推断出的类型。
时间限制为 1 秒，内存限制为 64 MB。

## 输入

首先是函数头数量 f，1 ≤ f ≤ 100。随后 f 行的格式为
`name(type, ..., type) : type`，参数列表可以为空。不存在两个名字和
有序参数类型列表都相同的函数头。

接着是声明数量 n，1 ≤ n ≤ 100。随后 n 行的格式为
`type variable = name(argument, ..., argument)`，其中 `type` 也可以是
`auto`，实参为变量名。每个函数头或调用至多有 10 个参数。

名字由 1 到 20 个字母组成。变量名仅含小写英文字母；函数名还可以含有
大写英文字母，并且区分大小写。`int`、`real`、`string` 和 `auto`
不能作为名字。空格格式与样例一致；语法保证正确，只需检查上述语义错误。

## 输出

出现错误时输出 `Error on line k: message`，其中 k 是从 1 开始的声明
行号，message 必须是上述错误信息之一。此时不输出任何推断类型，即使
此前的声明正确。

否则对每个 `auto` 变量按声明顺序输出 `name : type`。如果没有 `auto`
声明，则输出为空。

## 评测方式

输出按记号逐一比较。

## 样例

### 样例 1

输入：

```
3
Digit() : int
Promote(int) : real
Echo(real) : string
4
auto count = Digit()
real value = Promote(count)
auto label = Echo(value)
int saved = Digit()
```

输出：

```
count : int
label : string
```

### 样例 2

输入：

```
1
Fresh() : string
2
auto item = Fresh()
int item = Missing(later)
```

输出：

```
Error on line 2: Double declaration
```

### 样例 3

输入：

```
3
MakeInt() : int
MakeText() : string
Combine(string, int) : real
3
auto number = MakeInt()
auto text = MakeText()
real result = Combine(number, text)
```

输出：

```
Error on line 3: No such function
```

## 解法

解析函数头，建立从函数签名到返回类型的映射。签名由函数名和有序的
形参类型列表组成，空列表表示无参数函数。另用一个映射保存已声明变量
的名字和类型。标点符号只用于分隔字段，不会出现在名字内部。

按顺序处理声明。首先检查新变量名是否已存在，再查询每个实参。只要
有实参未声明，就在函数匹配之前报告 `Unknown variable`。根据实参类型
构造签名，在函数表中查找。若找到，则比较返回类型和显式声明类型；
如果声明为 `auto`，就采用返回类型。

只有所有检查都成功后才加入新变量。对于 `auto`，还把名字和推断类型
加入输出列表。整个程序检查成功后才打印该列表；如果后面出现错误，
则只输出错误信息。

每行开始前，变量表恰好保存此前所有正确声明确定的类型，因此实参查询
只会使用允许的变量。签名查询精确实现重载匹配规则，返回类型比较检查
初始化是否合法。按要求的顺序执行这些步骤，即可得到最早错误行中
优先级最高的错误。

设 L 为输入总长度。使用哈希表时，解析、构造签名和查找的期望时间
为 `O(L)`，空间为 `O(L)`。

第一个自编例推断 count 为 int、label 为 string，显式的 value、saved 不输出。第二例第 2 行重复声明 item，Double declaration 优先于未知实参及未知函数。第三例 Combine 要求 (string, int)，却传入 (int, string)，第 3 行报错，之前两个推断类型也不输出。

注意事项：

- 参数顺序和函数名的大小写都必须保留；
- 未知实参的错误优先于函数不存在；
- 先检查重复声明，再检查右侧表达式；
- 新变量在完成声明前不能引用自身；
- `auto` 会变成具体类型，不会出现在调用签名中；
- 不要把 `int` 隐式转换为 `real`；
- 无参数函数以及正确程序的空输出都是合法情况。

独立验证用保留标点的锚定语法生成 AST，线性搜索函数/变量列表，确定可能错误后按优先级选取。判定器不使用打包签名或签名哈希键。覆盖最后一条声明的已知/未知/自身/重复名字、参数顺序/数量、大小写、空输出、最长名字、槽冲突及若干 auto 后的错误。

## 优化解法

只有优化 C++、Go、Rust 将参数类型编码为两位。非零代码 1/2/3 保留顺序及长度，最多十参数占 20 位，空参数为零。返回类型另存，不用于重载选择。C++ 从当前行读取 string_view 名字，名字仍用字符串，参数编码放在嵌套映射中。

Go 把名字精确装入两个 uint64，Rust 装入一个 u128。每字母是非零六位数字 1..52，二十字母最多 120 位，区分长度、大小写、前缀。函数和变量各有独立固定表，探测时比较完整键，哈希碰撞不等于名字相等。Go 每表 256 槽，Rust 128，最多 100 条，必有空槽。参数编码适合 uint32/u32。类型零为空槽；成功 auto 先取得具体类型再插入，不保存 auto 类型。

Python 则逐行读字节串，标点翻译为空格，以函数名及参数类型的字节串元组为键，不使用两位参数编码或打包名字。基础 Python 对全部输入用正则分词，键为字符串元组。所有版本保留错误优先级，并仅在全程序成功后输出推断列表。

C++ #11317599 为 0.015 s / 444 KB，基础 #11321281 为 0.015 s / 512 KB：显示时间相同，内存更少。Go #11322931 为 0.031 s / 332 KB，基础 #11322077 为 0.015 s / 1300 KB；Rust #11323109 为 0.046 s / 212 KB，基础 #11322078 为 0.031 s / 480 KB。紧凑 Go/Rust 内存下降，但显示时间上升，不能称为实测时间加速。Python #11322360 为 0.078 s / 576 KB，基础 #11321164 为 0.093 s / 652 KB；一次时钟步长差异不证明稳定因果加速。保留有意义的基础版本，包括唯一 Java #11321204。每对指标来自各自同一次 Accepted。

## 各语言说明

设 L 为输入字节数，f/n 为函数/声明数，M 为最长行，U 为延迟输出字节数。名字/十参数有界时普通哈希版本期望 O(L)，不保证哈希最坏常数。统一保守空间 O(L)。基础 Python、Rust 保留全输入；C++/Go/Java 和优化 Python 逐行处理，存映射及输出，在名字/参数边界下占 O(f+n+M+U)。

固定 Go/Rust 是确定性的线性探测，不是随机期望保证。设槽数 T（256/128），最坏时间 O(L+(f+n)T)，每声明最多十次实参查找计入常数。空间 O(T+M+U) 加固定 I/O 缓冲，不保存全部输入。Go 用 4096 字节 syscall 读取并重试 EINTR，初始 512 字节行缓冲可 append 扩大。Rust 用锁定 BufRead/read_until、初始 512 容量 Vec。规定空格下每声明换行前最多 370 字符。两者输出容量为 100·(20+3+6+1)=3000 字节。Go 部分写入后前移并重试 EINTR，Rust 成功才写 Cursor 使用的前缀。后续错误只输出错误：Go 重置前缀，Rust 不发送暂存结果。测试填满 3000 字节，制造 100 个同槽的 20 字母键，并在另例第 100 行错误前保留 99 条 auto；标识符跨 4096/8192 输入边界，未引入不合法空格。

[统一标准](../../RATING_CRITERIA.md)：本方严格低于 1024 KB 只比时间，否则两项；精确 1–10 小组使用选定参考及规定时间容差，替代普通排名。C++ 排除四条低于 0.015 s 后有 16 当前对手，两版时间 1/17 通过。Java 九条精确对手，第三 #6682630 为 0.124 s / 1948 KB，允许 0.14260 s / 2240.20 KB，本方 0.109 s / 1224 KB 两项通过。Python 七条当前族内有四条精确 CPython，第三 #10889211 为 0.093 s / 800 KB，限 0.109 s，两版 0.093/0.078 只比时间都过。Rust 无当前对手，明确回退一条 Rust 1.45，两版时间 2/2 按普通前十通过，不比较低于 1024 KB 的内存。

Go 完整族缓存没有合格对手：紧凑版数值排名未知，并非实测失败。保留原星号并解释未知状态。未变基础 Go 和 Accepted C++ 参考支持私有账本中的逐份人工定性复核，覆盖语言但不给任一 Go 虚构名次，也不用 30% 改进豁免。此前模型辅助批次的来源另保留。均为保存快照，非新实时查询；源字节及 Accepted 指标/ID 配对未改。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|----|----|----|-----|------|----|----|---|
| [1891_parsing.cpp](1891_parsing.cpp) | G++ 13.2 x64 | parsing | O(L) expected time; O(L) space | AC | 0.015 s | 512 KB | 11321281 |
| [1891_parsing.go](1891_parsing.go) | Go 1.14 x64 | parsing | O(L) expected time; O(L) space | AC | 0.015 s | 1300 KB | 11322077 |
| [1891_parsing.java](1891_parsing.java) | Java 1.8 | parsing | O(L) expected time; O(L) space | AC | 0.109 s | 1224 KB | 11321204 |
| [1891_parsing.py](1891_parsing.py) | Python 3.12 x64 | parsing | O(L) expected time; O(L) space | AC | 0.093 s | 652 KB | 11321164 |
| [1891_parsing.rs](1891_parsing.rs) | Rust 1.75 x64 | parsing | O(L) expected time; O(L) space | AC | 0.031 s | 480 KB | 11322078 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|----|----|----|-----|------|----|----|---|
| [1891_parsing_optimized.cpp](1891_parsing_optimized.cpp) | G++ 13.2 x64 | parsing | O(L) expected time; O(L) space | AC | 0.015 s | 444 KB | 11317599 |
| [1891_parsing_optimized.go](1891_parsing_optimized.go) \* | Go 1.14 x64 | parsing | O(L + (f + n) T) worst time; O(T + M + U) space | AC | 0.031 s | 332 KB | 11322931 |
| [1891_parsing_optimized.rs](1891_parsing_optimized.rs) | Rust 1.75 x64 | parsing | O(L + (f + n) T) worst time; O(T + M + U) space | AC | 0.046 s | 212 KB | 11323109 |
| [1891_parsing_optimized.py](1891_parsing_optimized.py) | Python 3.12 x64 | parsing | O(L) expected time; O(L) space | AC | 0.078 s | 576 KB | 11322360 |

\* Go：Accepted，但没有合格对手建立数值排名。保留星号表示未知，不是实测失败；定性覆盖使用另行复核的未变基础源码。
