# 2073. 比赛记录汇总表

[Timus 2073](https://acm.timus.ru/problem.aspx?space=1&num=2073) · 难度 242 · implementation

原题作者 Kirill Borozdin（由 Kirill Borozdin 和 Alexey Danilyuk 整理），出自 2015 年乌拉尔地区程序设计团体赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

给出 1 ≤ n ≤ 100 场比赛的记录：由 1 到 30 个拉丁字母、数字和空格组成的名称，日期 DD.MM.YY，题目数 1 ≤ p ≤ 13 和提交数 0 ≤ s ≤ 100，然后 s 条提交，每条为题目字母和评测结果。用 `+`、`-`、`|` 画出表格：一行表头，每场比赛一行，包括补齐到 30 个字符的名称、日期（8 个字符）和 13 个标记，对应字母 A … M。若题目至少通过一次，标记为 `o`；提交过但从未通过为 `x`；比赛中有该题但未提交为 `.`；比赛中没有该题则为空格。时间限制 1 秒，内存限制 64 MB。

## 输入

先读1<=n<=100。每场名称为1–30个 ASCII 拉丁字母、数字、空格，保证首尾没有空格；日期 DD.MM.YY 为有效日历日期，00..99对应2000..2099年；然后1<=p<=13、0<=s<=100及恰好 s 行提交。每行是题号字母、一个空格、一个评测结果。题号仅限前 p 个大写英文字母。六种结果：`Accepted`, `Wrong Answer`, `Runtime Error`, `Time Limit Exceeded`, `Memory Limit Exceeded`, `Compilation Error`。

## 输出

按输入顺序输出比赛，日期文字逐字保留。三列宽30、8、13，名称向右补空格；表头精确为 Contest name、Date、ABCDEFGHIJKLM。表头前后及每场后都有边框，见自编例。

## 评测方式

本地检查器统一换行符并忽略输出末尾的空白。开头的空格和多余的词元会影响结果。

## 样例

### 样例 1

输入：

```
2
Byte Cafe 9
04.03.26
3 5
A Wrong Answer
B Accepted
A Accepted
B Runtime Error
C Compilation Error
Practice Lab
17.08.25
5 3
E Time Limit Exceeded
C Memory Limit Exceeded
E Wrong Answer
```

输出：

```
+------------------------------+--------+-------------+
|Contest name                  |Date    |ABCDEFGHIJKLM|
+------------------------------+--------+-------------+
|Byte Cafe 9                   |04.03.26|oox          |
+------------------------------+--------+-------------+
|Practice Lab                  |17.08.25|..x.x        |
+------------------------------+--------+-------------+
```

## 解法

每场比赛先放 p 个点和 13 − p 个空格。结果为 `Accepted` 的提交把对应标记设为 `o`；其他结果在标记还不是 `o` 时设为 `x`。然后输出各行，名称用空格补齐到 30 个字符。时间复杂度为 O(input)。

名称按整行读取，内部空格有意义，题目禁止首尾空格。不能修剪13个生成标记，右边框前空格属于表格内部。自编例首行为 oox加十个空格，次行为 ..x.x加八个空格。A、B即使另有失败提交也保留通过标记，各比赛重新初始化。

I、W为输入／输出字节数，L为最长文本行。全部时间 O(I+W)。基础 C++、Go 已逐场流式处理，空间 O(L)；基础 Java 流式读入但保存全输出，O(W+L)；基础 Python、Rust 保存全输入输出，O(I+W)。四个优化版本仅保留当前比赛 O(L) 空间，字段有界时为常数，不随全部记录增长。

## 优化解法

差异须按语言说明。优化 C++ 用有界 fgets 字段和固定 ASCII 行／边框数组替换流式 iostream 字符串，基础本就不保存全输入。Java 用字节解析和缓冲逐行输出替代累积 StringBuilder。Python 用二进制 readline/write和13字节标记替换完整输入／输出列表。Rust 用 BufRead、有界名称日期副本、13字节标记及 BufWriter 格式化替代完整输入输出 String，并没有 C++／Java 的固定 ASCII 行缓冲。合法结果中仅 Accepted 首字母 A。数字独立于64字节文本缓冲解析。名称最多30字节、日期8、提交23，CRLF加 C 终止零也可放入64。每输出行55个 ASCII字符加 LF，W=56*(3+2*n)<=11368，保留日期、内部空格及填充。

## 语言说明

Go 基础版逐行输出。只有 Accepted 以 A 开头，因此 Python 优化版只检查判定的首字节。

四个优化版本实测内存都比各自的基础版少。Java、Python 和 Rust 的记录时间分别相同。C++ 显示的两个时间不同，但按仓库的比较下限都计为 0.015 秒。

## 解答

### 简单版本

| 解法 | 语言 | 方法 | 复杂度 | 结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [2073_implementation.cpp](2073_implementation.cpp) | G++ 13.2 x64 | implementation | O(I+W) time; O(L) space | AC | 0.001 s | 356 KB | 11309231 |
| [2073_implementation.go](2073_implementation.go) | Go 1.14 x64 | implementation | O(I+W) time; O(L) space | AC | 0.015 s | 1832 KB | 11294474 |
| [2073_implementation.java](2073_implementation.java) | Java 1.8 | implementation | O(I+W) time; O(W+L) space | AC | 0.093 s | 2224 KB | 11309232 |
| [2073_implementation.py](2073_implementation.py) | Python 3.12 x64 | implementation | O(I+W) time; O(I+W) space | AC | 0.062 s | 1196 KB | 11309233 |
| [2073_implementation.rs](2073_implementation.rs) | Rust 1.75 x64 | implementation | O(I+W) time; O(I+W) space | AC | 0.015 s | 732 KB | 11309234 |

### 优化版本

| 解法 | 语言 | 方法 | 复杂度 | 结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [2073_implementation_optimized.cpp](2073_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(I+W) time; O(L) space | AC | 0.015 s | 112 KB | 11308727 |
| [2073_implementation_optimized.java](2073_implementation_optimized.java) | Java 1.8 | implementation | O(I+W) time; O(L) space | AC | 0.093 s | 440 KB | 11308732 |
| [2073_implementation_optimized.py](2073_implementation_optimized.py) | Python 3.12 x64 | implementation | O(I+W) time; O(L) space | AC | 0.062 s | 496 KB | 11341953 |
| [2073_implementation_optimized.rs](2073_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(I+W) time; O(L) space | AC | 0.015 s | 224 KB | 11308736 |
