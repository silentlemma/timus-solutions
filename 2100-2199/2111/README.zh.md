# 2111. 与顺序无关的运费

[Timus 2111](https://acm.timus.ru/problem.aspx?space=1&num=2111) · 难度 74 · math

原题作者 Anna Khanova，出自 2019 年大学学术信息学奥林匹克。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

n个城市各有且仅有一条通往首都的道路，长dᵢ公里；没有其他道路。城市i恰需dᵢ吨。卡车在首都一次装完所有货物，随后可按任意顺序访问城市、每次交付一部分，但只能沿路行驶。运m吨走l公里费用m·l。求完成全部交付的最低总税额。限制1秒、256MB。

## 输入

首行整数n，1 ≤ n ≤ 10⁵。第二行恰好n个以空格分隔的整数d₁,…,dₙ，1 ≤ dᵢ ≤ 10⁴，按城市顺序。每个dᵢ同时是路长和需求。

## 输出

仅一行输出最低总税额，整数。

## 评测方式

本地判定用 exact 文本：运行器统一 CRLF、CR 为 LF，对各完整输出执行 rstrip() 后比较余下字符串。开头和内部空白、正号、前导零、小数写法和额外答案均有意义，无浮点容差。

## 样例

### 样例 1

输入：

```
4
1 2 1 2
```

输出：

```
36
```

## 解法

星形道路使不同城市之间必须经过首都。访问城市i前载重L、交付x吨，往返费用(2L−x)·dᵢ。交付不超过该城总需求，0≤x≤dᵢ，故费用至少(2L−x)·x=L²−(L−x)²。势能差从初始S=Σdᵢ望远镜相消到0，因此包括分批交付的任意路线都至少花S²。每城一次交付全部dᵢ可取等号；最后空车返程费用0，可有可无。所以最低S²，任何完整交付顺序均最优。

自编样例S=1+2+1+2=6，答案36。

设I为输入字节，所有程序时间O(I+n)，通常有界数字宽度下O(n)，除读写存储外只留总和。基础C++／Go／Java及所有优化版本在本题数字范围与固定缓冲下额外空间O(1)。基础Rust留全String，O(I)；基础Python留split词元及引用切片，O(I+n)，通常O(n)。公式不需距离数组。S≤10⁹、S²≤10¹⁸均容有符号64位。

## 优化解法

所有版本都使用求和再平方的公式。替代版专用解析与输出或避免保留完整输入，改变常数开销和存储，而非数学算法。保留易读版本及有意义注释。

采用[公共标准](../../RATING_CRITERIA.md)，含同编译器小群体参考规则，以及内存严格低于1024 KB时免比内存。五种替代版均达标；基础 Python、Rust 也达标，其余独立基础版保留教学。Go、Rust 使用同编译器稀疏比较。摘要依据保存审计，非实时名次或独立语言目标。

## 各语言说明

C++用long long，Go／Rust用int64/i64，Java用long，Python用精确整数。基础Java StreamTokenizer仅将n≤100000和dᵢ≤10000暂存double，均精确；先转long再求和／乘方，不用浮点计算费用。

优化C++的fread块8192字节，Java System.in块4096，Go在有界bufio上补充8192字节，词元内联128字节、复用输出容量64字节。Rust经stdin().lock().fill_buf()/consume()解析而不存全输入。四个读取器均处理跨缓冲区的词元及 EOF 处的最后一个词元。Go 在转换前保留词元字节；C++、Java 和 Rust 保留部分计算的数值。基础Go bufio/Fscan与Java缓冲词法器也流式，基础Rust／Python存全输入。

优化Python读16384字节块，仅留当前块词元与未完词元。一般空间O(B+K)，B=16384、K为最长数字词元；本题通常表示K≤6，故有界O(1)。残词元先拼下一块再split，EOF只产一次。无每城输出列表。最大答案19位加换行。C++／Go／Java／优化Rust读n个距离；基础Python／Rust及优化Python求数量后所有词元之和，在恰好n个距离的合法输入下等价。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [2111_math.cpp](2111_math.cpp) | G++ 13.2 x64 | math | O(I+n) | AC | 0.078 s | 140 KB | 11294774 |
| [2111_math.go](2111_math.go) | Go 1.14 x64 | math | O(I+n) | AC | 0.062 s | 2776 KB | 11294777 |
| [2111_math.java](2111_math.java) | Java 1.8 | math | O(I+n) | AC | 0.156 s | 488 KB | 11303535 |
| [2111_math.py](2111_math.py) | Python 3.12 x64 | math | O(I+n) | AC | 0.093 s | 7368 KB | 11294779 |
| [2111_math.rs](2111_math.rs) | Rust 1.75 x64 | math | O(I+n) | AC | 0.046 s | 2140 KB | 11294783 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [2111_math_optimized.cpp](2111_math_optimized.cpp) | G++ 13.2 x64 | math | O(I+n) | AC | 0.015 s | 104 KB | 11303673 |
| [2111_math_optimized.py](2111_math_optimized.py) | Python 3.12 x64 | math | O(I+n) | AC | 0.093 s | 916 KB | 11303800 |
| [2111_math_optimized.rs](2111_math_optimized.rs) | Rust 1.75 x64 | math | O(I+n) | AC | 0.031 s | 216 KB | 11303801 |
| [2111_math_optimized.java](2111_math_optimized.java) | Java 1.8 | math | O(I+n) | AC | 0.109 s | 368 KB | 11335735 |
| [2111_math_parsing_implementation_optimized.go](2111_math_parsing_implementation_optimized.go) | Go 1.14 x64 | math, parsing, implementation | O(I+n) | AC | 0.046 s | 996 KB | 11328908 |
