# 1993. 重排标记短语并修正大小写

[Timus 1993](https://acm.timus.ru/problem.aspx?space=1&num=1993) · 难度 204 · parsing, strings

原题作者 Denis Dublennykh（由 Eugene Kurpilyansky 整理）。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

重排一个已标记句子。每个简单分句恰有一个 `{花括号}` 宾语、一个 `(圆括号)` 主语和一个 `[方括号]` 动词短语，原顺序任意。每组含一个或多个词。输入是一分句，或两个以唯一逗号分隔的分句。逗号后可紧跟一个没有括号的单词连词；这是唯一可能不在括号内的词。

每个分句按宾语、主语、动词顺序输出，删除括号，保留组内词序。连词保留在第二个重排分句前。整个输出只有第一个词的第一个字母大写，其他字母均小写，包括逗号后。

输入长度至多 100 字符，单词只含拉丁字母。原输入仅第一个词首字母大写。括号不嵌套，位于词边界；词间恰有一个空格，逗号或右括号前、左括号后无空格。时间限制 1 秒，内存限制 64 MB。

## 输入

包含完整标记句子的一行。

## 输出

重排后的一行。词间一个空格，逗号前无空格、后有一个。不要增加标点。

## 评测方式

本地检查器统一换行符并忽略输出末尾的空白。开头的空格和多余的词元会影响结果。

## 样例

输入：

```
(We) [will visit] {the island}, if (you) [can find] {a boat with blue sails}
```

输出：

```
The island we will visit, if a boat with blue sails you can find
```

输入：

```
{Two lanterns} (the keeper of the lighthouse) [lit]
```

输出：

```
Two lanterns the keeper of the lighthouse lit
```

## 解法

先将整个输入转为小写，因为原首词可能移到中间，需要去掉其大写。按逗号分开分句；组内只有词，不会含逗号。

逐分句从左到右扫描。遇 `{`、`(`、`[` 时，找到相应右括号，将内部文本存入宾语、主语、动词槽，再跳到组后。括号外的字母组成可选连词，空格跳过。按可选连词、宾语、主语、动词拼接，各分句用 `, ` 连接，最后只将整个结果第一个字符转为大写。

无嵌套保证匹配右括号恰好结束当前短语，括号种类唯一确定角色，每种角色出现一次。原样保存内部文本保留全部词及组内顺序。扫描跳过完整组，所以括号外读到的字母恰为可选连词。

拼接将各短语按规定顺序输出一次，连词仍在第二分句前，逗号仍分隔相同分句。先全部小写、最后仅首字母大写，确保移动的原首词失去不合适的大写，新首词获得大写。因此词、顺序、标点及大小写均正确。

第一个例子中宾语移到开头，连词留在逗号后。第二个例子中宾语已经在前，组内词序不变。

## 优化解法

优化版在输入行中定位三种成分，按要求的顺序输出相应片段。只将输出的第一个单词首字母大写。C++ 和 Go 使用按 100 字符上限分配的固定缓冲区。Java 使用字节缓冲，Rust 使用 C 的字符输入输出。对长度 L 的行，解析和输出耗时 O(L)，含输入行在内的空间至多为 O(L)。

## 各语言说明

Python 将小写文本分成子句，把每个短语复制到对应位置。最多两个子句，每个有三种成分，复制仍只耗时 O(L)。C++ 在相同时间下减少了内存。Go 和 Rust 两项数据均下降。Java 更快但内存略高。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1993_parsing.cpp](1993_parsing.cpp) | G++ 13.2 x64 | parsing | O(L) | AC | 0.015 s | 388 KB | 11292395 |
| [1993_parsing.go](1993_parsing.go) | Go 1.14 x64 | parsing | O(L) | AC | 0.031 s | 1184 KB | 11292397 |
| [1993_parsing.java](1993_parsing.java) | Java 1.8 | parsing | O(L) | AC | 0.109 s | 472 KB | 11309216 |
| [1993_parsing.py](1993_parsing.py) | Python 3.12 x64 | parsing | O(L) | AC | 0.062 s | 504 KB | 11292399 |
| [1993_parsing.rs](1993_parsing.rs) | Rust 1.75 x64 | parsing | O(L) | AC | 0.046 s | 224 KB | 11292401 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1993_parsing_optimized.cpp](1993_parsing_optimized.cpp) | G++ 13.2 x64 | parsing | O(L) time and space | AC | 0.015 s | 76 KB | 11308436 |
| [1993_parsing_optimized.go](1993_parsing_optimized.go) | Go 1.14 x64 | parsing | O(L) time and space | AC | 0.015 s | 332 KB | 11328330 |
| [1993_parsing_optimized.java](1993_parsing_optimized.java) | Java 1.8 | parsing | O(L) | AC | 0.078 s | 528 KB | 11325023 |
| [1993_parsing_optimized.rs](1993_parsing_optimized.rs) | Rust 1.75 x64 | parsing | O(L) time; O(L) space | AC | 0.015 s | 80 KB | 11325535 |
