# 1404. 解码字母的累积位移

[Timus 1404](https://acm.timus.ru/problem.aspx?space=1&num=1404) · 难度 80 · implementation

原题作者 Vladimir Yakovlev，出自 2005 年 10 月 15 日第十二届斯维尔德洛夫斯克州中学生团体程序设计锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

一个不超过 100 个小写字母的单词这样加密：字母变为 0 到 25 的数，第一个数加 5，
之后每个数加上前一个数的新值，然后所有值对 26 取模再变回字母。给出密文，求原
来的单词。

时间限制：1 秒。内存限制：64 MB。

## 输入

加密后的单词。

## 输出

原来的单词。

## 检查

exact 文本运行器读取期望和实际输出时统一 CRLF、CR 为 LF，对各完整文本执行 rstrip() 后比较余下内容。开头和内部空白、大小写及所有解码字符仍有意义，不是 token 比较。

## 样例

### 样例 1

输入:

```
mqbma
```

输出:

```
hello
```

## 解法

第 k 个密文值等于第 k − 1 个密文值加上第 k 个字母，对 26 取模不会破坏这个关
系。所以每个字母就是它的编码减去前一个编码再对 26 取模，第一个编码之前视为 5。
`O(n)`。

注意事项：

- 差可能为负，需要调回 0 … 25（测试 03，z 加密成 e 再解回来）；
- 加密时的和在取模前会超过 25，但输入中的编码已经取过模，这就足够了。

基于明文的用例通过加密构造。生成用例 13 则直接抽取密文字符段，其期望明文由声明的 C++ 参考解码器计算。运行器删除输出末尾空白后精确比较完整答案。

## 优化解法

Python 优化版. Python 保留原地逆序一阶差分。从最后一个密文字节向前处理，保证前一密文字节未被改写；差值模 26，首字母另去掉初始偏移五。二进制输入和 bytearray 替代 Unicode 解码与重新编码；加换行后一次写出，并在 main 内退出，不使用 TextIO 打印或刷新。时间 O(N)，存储 O(N)。不创建 zip 整数列表或答案表，保留教学版。

C++、Java 替代版随 getchar、System.in.read 读取逐字母解码，不保存密文。C++ 用 putchar 立即输出；Java 收集到101字节数组后一次写出。调整后的模26差非负，仍是相同一阶差分算法。

以下版本使用统一的[排名标准](../../RATING_CRITERIA.md)，并具有精确源码的 Accepted 证据。此前的性能讨论记录历史提交及快照，不构成另一套现行准入规则。有意义的简单版本及此前不同的实现均保留。

Go 优化版. 仅通过 fastScan/fastPrint 的字符串分支读入一个字符串词元并输出解密字符串，删除不用的通用转换。解码仍取模 26 的一阶差分，不输出数值。

## 各语言说明

解密时间 O(n)。简单版保留单词及/或答案，空间 O(n)；完整读取的 Rust 和优化 Go 另存 I 输入字节。流式优化 C++ 状态 O(1)，Java 使用固定上限 101 字节输出数组，优化 Python 保留 O(n) bytearray，在 os._exit(0) 前单次 os.write。Go 快速输入输出在此仅支持字符串，不处理十进制字段。

采用[公共标准](../../RATING_CRITERIA.md)。两个 C++ 均达标；Java、Python 以独立替代版覆盖性能，保留易读基础。Rust 和两个 Go 经稀疏群体比较达标；基础 Go 须比较两项，紧凑 Go 低于免比内存阈值。精确成对测量保留表中。

表中的成对提交显示优化 Python 的记录时间更短，但内存更高。一次有利测量并不能证明普遍加速。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1404_implementation.cpp](1404_implementation.cpp) | G++ 13.2 x64 | implementation | O(n) | AC | 0.015 s | 360 KB | 11286038 |
| [1404_implementation.go](1404_implementation.go) | Go 1.14 x64 | implementation | O(n) | AC | 0.031 s | 1068 KB | 11286039 |
| [1404_implementation.java](1404_implementation.java) | Java 1.8 | implementation | O(n) | AC | 0.093 s | 1612 KB | 11286041 |
| [1404_implementation.py](1404_implementation.py) | Python 3.12 x64 | implementation | O(n) | AC | 0.078 s | 352 KB | 11286040 |
| [1404_implementation.rs](1404_implementation.rs) | Rust 1.75 x64 | implementation | O(n) | AC | 0.015 s | 208 KB | 11286042 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1404_implementation_optimized.cpp](1404_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(n) | AC | 0.015 s | 84 KB | 11303604 |
| [1404_implementation_optimized.java](1404_implementation_optimized.java) | Java 1.8 | implementation | O(n) | AC | 0.093 s | 328 KB | 11303464 |
| [1404_implementation_optimized.py](1404_implementation_optimized.py) | Python 3.12 x64 | implementation | O(N) time; O(N) storage | AC | 0.062 s | 624 KB | 11335767 |
| [1404_implementation_parsing_optimized.go](1404_implementation_parsing_optimized.go) | Go 1.14 x64 | implementation, parsing | O(n) | AC | 0.015 s | 912 KB | 11330992 |
