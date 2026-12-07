# 1796. 可购票数

[Timus 1796](https://acm.timus.ru/problem.aspx?space=1&num=1796) · 难度 111 · math

原题作者 Eugene Kurpilyansky（由 Egor Shchelkonogov 准备），出自 2010 年乌拉尔地区团体程序设计竞赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

付款使用 10、50、100、500、1000、5000 卢布纸币。金额足够买若干张票，但移除任意一张纸币后就不足。给定各面额数量及票价，列出所有可能的正整数购票数。

时间限制：1.0秒。内存限制：64MB。

## 输入

第一行给出六个非负张数，依次对应面额10、50、100、500、1000、5000，每个张数≤1000。第二行是1..1000的整数票价。保证至少一个可行的正票数，所以付款纸币非空。

## 输出

第一行输出可行票数的个数。第二行输出全部可行票数，严格递增，以空格分隔。

## 评测方式

运行器比较有序输出词元。存储用例覆盖精确支付边界、缺失面额、大总额及最大输出量。生成用例以易读 C++ 程序为参考。清单不执行逐面额删除的穷举验证或独立二分搜索验证器。

## 样例

### 样例 1

输入：

```
0 0 2 0 0 0
30
```

输出：

```
3
4 5 6
```

### 样例 2

输入：

```
3 1 0 0 0 0
11
```

输出：

```
1
7
```

## 解法

令总钱数T，实际出现的最小面额s。能买k张票要求k·price≤T。移去任意一张就不够，而移去最小纸币留下的钱最多，所以充要条件为T−s<k·price≤T。答案依次是floor((T−s)/price)+1到floor(T/price)的整数。左端严格，T−s恰能整除票价时尤其重要；张数为零的面额不能选作s。

第一个自编例T=200,s=100,票价30，可行花费120、150、180，对应4、5、6张。第二例T=80,s=10,票价11，只有7张可行。保证排除了空付款和空区间。

T≤1000·(10+50+100+500+1000+5000)=6660000，票数也≤6660000，有符号32位已够，若干源码保守使用64位。答案数A≤ceil(s/price)≤5000。每个答案最多七位；新增1000张最大面额、票价1的测试输出4995001..5000000，5000个七位数，含标题/换行共40005字节。

数字宽度有界时，表中O(A)指读取七数并写A答案；若显式计物理字节为O(I+D)，I是输入，D是输出字符。C++基础字符串、Go字符串及拼接、两份Java的StringBuilder、Rust基础字符串向量及拼接都保存O(A+D)输出。Python的range虽为常数，但print(*answers)生成O(A)位置参数。Python与两份Rust另保留O(I)完整输入。流式C++辅助缓冲有界；紧凑Rust用BufWriter避免答案集合，仍保留O(I)输入String，只有排除输入后的额外输出缓冲为有界。八份源码均未改动。

## 优化解法

紧凑C++用scanf/printf即刻输出，代替基础版收集字符串，输出内存有界。紧凑Java直接从System.in读十进制而非Scanner，仍保存StringBuilder。紧凑Rust从迭代器取七个数并用BufWriter输出，不收集字符串向量；原read_to_string仍在，整体输入空间不是常数。

## 各语言说明

共同[标准](../../RATING_CRITERIA.md)：各语言族前10或前15%，低于1024KB只看时间；1–10个精确编译器对手用规定参考与相对/一刻度较大限值，排除快于0.015秒的外部提交。以下来自缓存，不是新联网快照。

易读 C++/Go/Python 已达标，紧凑 Java 与保留的教学 Accepted 版一起覆盖 Java。两份 Rust 均经同语言其他编译器回退达标。紧凑 Java 低于内存豁免阈值，只比较时间。当前配对指标和提交编号仅保留在解答表中；采用共享[排名标准](../../RATING_CRITERIA.md)。

Rust没有当前对手，旧版回退有两个Rust1.25。基础时间1/3、紧凑3/3都按普通前10通过，低于1024KB忽略内存；精确编译器稀疏规则不用于旧版回退。不改星号，不虚构空排名或定性审查，全部源码保留Accepted证据。

## 解答

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1796_math.cpp](1796_math.cpp) | G++ 13.2 x64 | math | O(answers) | AC | 0.015 s | 452 KB | 11304050 |
| [1796_math.go](1796_math.go) | Go 1.14 x64 | math | O(answers) | AC | 0.031 s | 1288 KB | 11289894 |
| [1796_math.java](1796_math.java) | Java 1.8 | math | O(answers) | AC | 0.109 s | 1980 KB | 11304051 |
| [1796_math.py](1796_math.py) | Python 3.12 x64 | math | O(answers) | AC | 0.078 s | 720 KB | 11304052 |
| [1796_math.rs](1796_math.rs) | Rust 1.75 x64 | math | O(answers) | AC | 0.015 s | 476 KB | 11304053 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1796_math_optimized.cpp](1796_math_optimized.cpp) | G++ 13.2 x64 | math | O(answers) | AC | 0.015 s | 128 KB | 11304279 |
| [1796_math_optimized.java](1796_math_optimized.java) | Java 1.8 | math | O(answers) | AC | 0.093 s | 756 KB | 11338283 |
| [1796_math_optimized.rs](1796_math_optimized.rs) | Rust 1.75 x64 | math | O(answers) | AC | 0.031 s | 248 KB | 11304332 |
