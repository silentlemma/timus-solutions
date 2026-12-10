# 1786. 目标子串的最低修改费用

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

基础 C++/Go/Java/Rust 用 O(n) 时间并保留 O(n) 文本。基础 Python 为每个窗口复制 text[start:]，总复制量 Θ(n²)，除原文本外还占 O(n) 的活动后缀空间；只有计数器及迭代器为常量大小，其他基础版文本之外的工作状态也是常量。若另计填充空白，Python/Rust 整体读入还保留 O(I) 输入字节。

优化 C++ 在最多 200 字母限制下使用固定 201 字节数组，额外空间 O(1)。优化 Java 仍保留 StringBuilder，空间 O(n)。替代 Python 用六张 256 字节表生成六条对齐费用流，时间 O(n)，文本及费用流空间 O(n)，表为常量。替代 Rust 只保留六字节环及固定数字临时区，时间 O(n)，额外空间 O(1)，另有 C 运行库缓冲。因此不能把所有实现都笼统说成 O(n) 空间。

示例最佳窗口 sAndrq 中，s→S、A→a 各 5，q→o 为 5，共 15。sANDRO 需 30，zZZZZZ 需 60。存储答案覆盖这些费用、首尾窗口及最大长度。生成用例与易读 C++ 参考程序比较。52 字母操作图的最短路可作为另一种独立验证方法，但本测试套件未声称执行过它。

## 优化解法

优化 C++ 把最多200字符读入201字节数组，以 ASCII 比较和偏移处理大小写。Java 直接从 System.in 读字节、保留 StringBuilder，并采用相同的字母与大小写独立费用。保留基础版本。

Python 为目标每个位置运行时构造256字节费用表。合法 ASCII 字母的位32区分大小写，OR32归一化，费用为0、5或10。translate 后切片对齐各窗口，合计六个位置费用。表由目标现场计算，并非预生成答案；使用正常解释器退出。

Rust 用 C getchar 读取，在环中保留最后六个字母。递增大小后，(size+offset)%6 指向最旧字母及其后继。每个完整窗口做六次独立费用检查；C putchar 和固定20字节数字暂存输出答案。C 入口正常返回时刷新运行库输出。

## 各语言说明

使用统一[标准](../../RATING_CRITERIA.md)：所有语言族前十或前15%，低于1024 KB只看时间；1–10份精确编译器外部结果采用规定稀疏参考及相对/一刻度中较大时间限。排除快于0.015 s外部时间。第一名与资源降低30%均非独立准入条件。

Rust 没有当前编译器外部结果，但同语言回退有一份Rust1.25。两份当前源码时间均2/2，按该回退的排名规则通过，低于1024 KB不比较内存。精确编译器稀疏参考规则不适用于旧编译器回退。因此Rust是数值准入，并非未知或因省内存准入，不需手工例外或基础副本。名次是缓存观察，Accepted成对指标保持不变。

表格角色遵循[实现规则](../../IMPLEMENTATION_POLICY.md)。基础表保留易读实现与有用的不同算法；达标基础版已覆盖对应语言。单独优化行先按记录时间、同时间再按更小内存选择。历史调优文件名不改变当前表格角色。

## 解答

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1786_strings.cpp](1786_strings.cpp) | G++ 13.2 x64 | strings | O(n) | AC | 0.015 s | 380 KB | 11304047 |
| [1786_strings.go](1786_strings.go) | Go 1.14 x64 | strings | O(n) | AC | 0.031 s | 1088 KB | 11289804 |
| [1786_strings.java](1786_strings.java) | Java 1.8 | strings | O(n) | AC | 0.109 s | 1576 KB | 11304048 |
| [1786_strings.py](1786_strings.py) | Python 3.12 x64 | strings | O(n^2) | AC | 0.109 s | 408 KB | 11304049 |
| [1786_strings.rs](1786_strings.rs) | Rust 1.75 x64 | strings | O(n) | AC | 0.031 s | 216 KB | 11289809 |
| [1786_strings_optimized.rs](1786_strings_optimized.rs) | Rust 1.75 x64 | strings | O(N) | AC | 0.046 s | 60 KB | 11338276 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1786_strings_optimized.cpp](1786_strings_optimized.cpp) | G++ 13.2 x64 | strings | O(n) | AC | 0.015 s | 120 KB | 11304276 |
| [1786_strings_optimized.java](1786_strings_optimized.java) | Java 1.8 | strings | O(n) | AC | 0.078 s | 392 KB | 11304277 |
| [1786_strings_optimized.py](1786_strings_optimized.py) | Python 3.12 x64 | strings | O(L) time; O(L) space | AC | 0.093 s | 380 KB | 11338275 |
