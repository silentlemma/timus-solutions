# 1786. 桑德罗传记

[Timus 1786](https://acm.timus.ru/problem.aspx?space=1&num=1786) · 难度 110 · strings

原题作者 Olga Soboleva，出自 2010 年乌拉尔地区团体程序设计竞赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

一段由拉丁字母组成的文本需要修改，使其中出现单词 "Sandro"。把一个字母换成同样大小写的另一个字母需要 5 枚金币，改变一个字母的大小写也需要 5 枚。求最小花费。

时间限制：1.0 秒。内存限制：64 MB。

## 输入

文本，长度为 6 到 200 个字母。

## 输出

最少的金币数。

## 评测方式

要求恰好一个标准写法的非负整数词元。忽略空白，错误值、不同拼写、分数、多余或缺少词元均失败。答案唯一，是 0..60 内的 5 的倍数，无数值容差。

## 样例

### 样例 1

输入：

```
xxsAndrqxx
```

输出：

```
15
```

## 解法

枚举起点 0..n−6，把该窗口六个字母独立改成 Sandro。忽略大小写后的字母不同需 5，大小写不同再需 5。每种操作保持另一属性，因此两笔费用既必要又充分。不同位置互不影响，窗口内求和再对所有窗口取最小即最优。每窗口最多 60，最多 195 个窗口、1170 次字符比较。

C++/Go/Java/Rust 基础版时间 O(n)，保留文本 O(n)。Python 基础版每起点复制 text[start:]，累计复制 Θ(n²) 字符；峰值存活空间仍为 O(n)，不是 O(n²)。即使 zip 只消耗六个字符，复制费用仍存在。除保留文本外各基础版工作状态为 O(1)；若另计输入空白，Python/Rust 完整输入还占 O(I) 物理字节。

优化 C++ 在最多 200 字母限制下使用固定 201 字节数组，额外空间 O(1)。优化 Java 仍保留 StringBuilder，空间 O(n)。优化 Python 用六张 256 字节表生成六条对齐费用流，时间 O(n)，文本及费用流空间 O(n)，表为常量。优化 Rust 只保留六字节环及固定数字临时区，时间 O(n)，额外空间 O(1)，另有 C 运行库缓冲。因此不能把所有实现都笼统说成 O(n) 空间。

自编样例最佳窗口 sAndrq：s→S、A→a 各 5，q→o 再 5，共 15。sANDRO 需 30，zZZZZZ 需最大值 60。测试覆盖首尾窗口、最大长度及两种费用。独立地在 52 字母合法操作图上求最短路，再核对完整文本，不预先假设费用公式。

## 优化解法

五份基础源码及实质注释保留。优化 C++ 用有界 scanf("%200s")、201 字节数组，并以 'Z' 比较及 'a'−'A' 偏移处理 ASCII 大小写。Accepted #11304276 为 0.015 s / 120 KB，基础 #11304047 为 0.015 s / 380 KB（内存少 68.42%）。Java 用相同 ASCII 检查并直接读取 System.in 字节，仍保留 StringBuilder：#11304277 为 0.078 s / 392 KB，基础 #11304048 为 0.109 s / 1576 KB（时间少 28.44%、内存少 75.13%）。

Python 为每目标位置建 256 字节表。合法 ASCII 字母用位32区分大小写，OR32归一化，表值为 0、5、10。翻译全文后截取 offset..offset+windows，使六条流对齐各目标位置的费用，列和覆盖全部 n−5 个窗口。#11325470 为 0.078 s / 400 KB，基础 #11304049 为 0.109 s / 408 KB；没有强制解释器退出。

Rust 通过 C getchar 读取，只在环中保留最近六字母。size 增加后 (size+offset)%6 指向最旧字母及后续字母，每个完整窗口做六次检查。C putchar 配合固定 20 字节数字区输出，正常返回 C 入口会刷新运行库输出。#11325109 为 0.062 s / 64 KB，基础 #11289809 为 0.031 s / 216 KB：更慢但更省内存。指标各自配对，不能合并，也不按缩减比例准入。

## 各语言说明

使用统一[标准](../../RATING_CRITERIA.md)：所有语言族前十或前15%，低于1024 KB只看时间；1–10份精确编译器外部结果采用规定稀疏参考及相对/一刻度中较大时间限。排除快于0.015 s外部时间。第一名与资源降低30%均非独立准入条件。

缓存 C++ 有87个对手，两版时间1/88通过。Java 有83个，优化版1/84通过，基础版时间19/84及内存47/84不通过。Python 当前语言族31个（15 CPython、16 PyPy），优化版时间2/32通过，基础20/32不通过；两者低于1024 KB均忽略内存。Go 有三个精确对手，第三参考 #9181619 为0.031 s / 1012 KB，限0.046 s / 1163.80 KB。唯一可读源码0.031 s / 1088 KB两项均通过，尽管内存排名4/4。

Rust 没有当前编译器外部结果，但同语言回退有一份Rust1.25。两份当前源码时间均2/2，按该回退的排名规则通过，低于1024 KB不比较内存。精确编译器稀疏参考规则不适用于旧编译器回退。因此Rust是数值准入，并非未知或因省内存准入，不需手工例外或基础副本。名次是缓存观察，Accepted成对指标保持不变。

## 解答

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1786_strings.cpp](1786_strings.cpp) | G++ 13.2 x64 | strings | O(n) | AC | 0.015 s | 380 KB | 11304047 |
| [1786_strings.go](1786_strings.go) | Go 1.14 x64 | strings | O(n) | AC | 0.031 s | 1088 KB | 11289804 |
| [1786_strings.java](1786_strings.java) | Java 1.8 | strings | O(n) | AC | 0.109 s | 1576 KB | 11304048 |
| [1786_strings.py](1786_strings.py) | Python 3.12 x64 | strings | O(n^2) | AC | 0.109 s | 408 KB | 11304049 |
| [1786_strings.rs](1786_strings.rs) | Rust 1.75 x64 | strings | O(n) | AC | 0.031 s | 216 KB | 11289809 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1786_strings_optimized.cpp](1786_strings_optimized.cpp) | G++ 13.2 x64 | strings | O(n) | AC | 0.015 s | 120 KB | 11304276 |
| [1786_strings_optimized.java](1786_strings_optimized.java) | Java 1.8 | strings | O(n) | AC | 0.078 s | 392 KB | 11304277 |
| [1786_strings_optimized.rs](1786_strings_optimized.rs) | Rust 1.75 x64 | strings | O(N) | AC | 0.062 s | 64 KB | 11325109 |
| [1786_strings_optimized.py](1786_strings_optimized.py) | Python 3.12 x64 | strings | O(L) time; O(L) space | AC | 0.078 s | 400 KB | 11325470 |
