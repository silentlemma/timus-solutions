# 1226. 把每个单词倒着写

[Timus 1226](https://acm.timus.ru/problem.aspx?space=1&num=1226) · 难度 114 · strings

原题出自 2002 年 10 月在雷宾斯克举行的 ACM ICPC 2002–2003 俄罗斯中部赛区四分之一决赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

题面让读者从样例中猜出变换方式：一段最多 1000 行、每行最多 255 个可打印字符的
文本，要把每个单词的字母倒序后原样输出。单词是由大写或小写拉丁字母组成的最长连续
段；其他所有字符保持原位。

时间限制：1 秒。内存限制：64 MB。

## 输入

文本。

## 输出

每个单词都倒序后的文本。

## 检查

配置的 exact 比较在解码时统一换行，随后删除整个输出的末尾空白。内部空格、标点、大小写及空行仍有意义。另由 `tests/verify.py` 用独立 ASCII 单词反转核验完整原始输出，保留末尾空格、行结束符和缺少最终换行。样例围栏内的有意义空格保留。

## 样例

### 样例 1

输入：

```
Signal 42: Keep LETTERS,  reverse words!  

Data_links stay-separated.
```

输出：

```
langiS 42: peeK SRETTEL,  esrever sdrow!  

ataD_sknil yats-detarapes.
```

## 解法

从头扫描文本：每遇到一段字母，就找到它的结尾并翻转。数字、标点、空格和换行都不
动，因此文本保持原有的排版。`L` 为字符数时 `O(L)`。

令L为全部输入字节、W为最长单词（≤255）、H为含结束符的最长行、B为库I/O缓冲。基础C++/Go/Rust保留并修改全文，空间O(L)。基础Python保存不可变输入并生成新的替换结果，临时保存匹配/反转词，活跃空间O(L+W)加regex/运行时缓冲，不是原地修改。基础Java流式读取Latin-1字符，只存当前词和缓冲，O(W+B)。优化C++分配固定255字节词缓冲；优化Python保存当前行、bytearray及切片，O(H+B)。优化Java同时保留ByteArrayOutputStream及复制字节数组和64 KiB读取缓冲，O(L+B)，并非只存单词。全部工作O(L)，单词不跨行。

注意事项：

- 行尾可能有空格，必须保留，所以不能把文本拆成单词再拼回去；
- 单词在任何非字母处结束，包括数字和下划线：`abc123` 变成 `cba123`；
- 最后一行可能没有换行符，不能补上。

运行器结束后，`tests/verify.py` 用独立的逐字节单词反转核验每份程序的保留输出。它检查完整长度及所有分隔符，包括末尾空格、换行和缺少最终换行，不裁剪空白。

## 优化解法

优化的 C++ 解法用 `getchar` 读取文本，只在 255 字节的缓冲区中保存当前单词——这已
足够，因为单词不会跨行，而一行最多 255 个字符；一旦遇到非字母结束单词，就把它倒
序输出，而不是把整个文本收集到 `std::string` 中：{C++ 优化版}。

优化的 Java 解法按 64 KB 分块把全部输入读成字节，在这个字节数组中就地翻转每段字
母，而不是通过 reader 和 writer 解码字符并为每个单词创建字符串：
{Java 优化版}。

优化的 Python 解法每次在一个 `bytearray` 中处理一行，用切片翻转每段字母，而不是
导入正则表达式模块并在整个文本上替换；单词不会跨行，所以这样做是安全的。这样省内
存，但对每个字符的循环在 Python 中执行，要多花时间：
{Python 优化版}。

## 各语言说明

- Python 对原始字节上正则表达式的每个匹配做翻转；C++、Go 和 Rust 读入全部输入，
  就地翻转每段字母；Java 以 Latin-1 编码逐字符读取文本（这种编码原样保留每个
  字节），遇到非字母结束一个单词时把它翻转后输出。

精确源码缓存按统一[排名标准](../../RATING_CRITERIA.md)确认八份历史凭据达标。所有行低于1024 KB，只比时间；Go/Rust使用适用精确编译器参照。有意义基础版不标星、不复制保留，无独立第一名或仅改进准入。

基础 Python 用正则替换反转 ASCII 字母段。替换返回新的 bytes，并非原地修改原字节串。说明注释及当前确切源码提交反映此行为；保留独立优化版本。

## 解答

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1226_strings.cpp](1226_strings.cpp) | G++ 13.2 x64 | strings | O(L) | AC | 0.015 s | 156 KB | 11283715 |
| [1226_strings.go](1226_strings.go) | Go 1.14 x64 | strings | O(L) | AC | 0.031 s | 916 KB | 11283716 |
| [1226_strings.java](1226_strings.java) | Java 1.8 | strings | O(L) | AC | 0.093 s | 720 KB | 11304343 |
| [1226_strings.py](1226_strings.py) | Python 3.12 x64 | strings | O(L) | AC | 0.093 s | 512 KB | 11331061 |
| [1226_strings.rs](1226_strings.rs) | Rust 1.75 x64 | strings | O(L) | AC | 0.015 s | 224 KB | 11283719 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1226_strings_optimized.cpp](1226_strings_optimized.cpp) | G++ 13.2 x64 | strings | O(L) | AC | 0.015 s | 84 KB | 11304344 |
| [1226_strings_optimized.java](1226_strings_optimized.java) | Java 1.8 | strings | O(L) | AC | 0.093 s | 468 KB | 11304346 |
| [1226_strings_optimized.py](1226_strings_optimized.py) | Python 3.12 x64 | strings | O(L) | AC | 0.078 s | 380 KB | 11304345 |
