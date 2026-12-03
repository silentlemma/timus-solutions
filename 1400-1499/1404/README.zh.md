# 1404. 解码字母的累积位移

[Timus 1404](https://acm.timus.ru/problem.aspx?space=1&num=1404) · 难度 80 · implementation

原题作者 Vladimir Yakovlev，出自 2005 年 10 月 15 日第十二届斯维尔德洛夫斯克州中学生团体程序设计锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

**当前注释修订的 Accepted。** `1404_implementation_optimized.py` — #11335767, 0.062 s / 624 KB. 可执行算法未改变。每组时间与内存来自对应精确源码的同一次提交；下方此前的比较仅作历史记录。

**当前源码验证。** 下方当前解法表已将修改后的文件与源码验证通过的Accepted提交关联。此前关于待提交或历史表项的审查记录描述重新提交前的阶段；其中等待Accepted的说明已由本次验证取代。每行的时间和内存均来自该行列出的同一次提交。独立简单版本为便于理解而保留，不作为优化目标。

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

仓库测试去掉完整输出末尾的空白后作精确比较。开头与内部空白、大小写及所有解密字母仍有意义；这不是词元比较。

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

`1404_implementation_optimized.py`. Python 保留原地逆序一阶差分。从最后一个密文字节向前处理，保证前一密文字节未被改写；差值模 26，首字母另去掉初始偏移五。二进制输入和 bytearray 替代 Unicode 解码与重新编码；加换行后一次写出，并在 main 内退出，不使用 TextIO 打印或刷新。时间 O(N)，存储 O(N)。不创建 zip 整数列表或答案表，保留教学版。

**仅修改注释并重新提交之前的历史测量。** 精确源代码 Python 3.12 x64 Accepted #11327543：0.062 s / 648 KB。2026-11-20 保存的编译器组比较：时间 1/66、内存 47/66。低于 1024 KB 时严格收录只看时间：前十或前 15%，相同指标共享名次，百分比名额向上取整。时间名次 1/66 满足统一的仅时间标准，无星号行正确，没有两项必须第一的独立目标。此前记录的优化运行 #11324337（Python 3.12 x64）为 0.078 s / 316 KB，是独立历史指标对，并非本源代码的当前测量。保留教学版不变。

**仅修改注释并重新提交之前的历史测量。** - `1404_implementation_optimized.py`: 0.062 s / 648 KB; 保留教学基础版 `1404_implementation.py`: 0.078 s / 352 KB.

优化解法（C++、Java）用 `getchar` 和 `System.in.read`（而不是 `iostream` 和
`Scanner`）一边读一边逐个解密字母，不把单词存成字符串：C++ 用 `putchar` 立即输出
每个字母，Java 把它们收集到 101 字节的数组中一次写出。模 26 的差取为
`(code − previous + 26) % 26`，它永远不会是负数。C++ 为 84 KB，而不是 360 KB；
Java 为 328 KB，而不是 1612 KB；两者时间都不变。

### 新的已通过版本

以下版本使用统一的[排名标准](../../RATING_CRITERIA.md)，并具有精确源码的 Accepted 证据。此前的性能讨论记录历史提交及快照，不构成另一套现行准入规则。有意义的简单版本及此前不同的实现均保留。

`1404_implementation_parsing_optimized.go`. 仅通过 fastScan/fastPrint 的字符串分支读入一个字符串词元并输出解密字符串，删除不用的通用转换。解码仍取模 26 的一阶差分，不输出数值。

Accepted #11328873 (Go 1.14 x64): **0.015 s / 908 KB**. 历史对照: `1404_implementation.go` (Go 1.14 x64) — 0.031 s / 1068 KB (#11286039).

## 各语言说明

解密时间 O(n)。简单版保留单词及/或答案，空间 O(n)；完整读取的 Rust 和优化 Go 另存 I 输入字节。流式优化 C++ 状态 O(1)，Java 使用固定上限 101 字节输出数组，优化 Python 保留 O(n) bytearray，在 os._exit(0) 前单次 os.write。Go 快速输入输出在此仅支持字符串，不处理十进制字段。

统一[标准](../../RATING_CRITERIA.md) 仅严格低于 1024 KB 时忽略内存，排除快于 0.015 s 的对手，仅自己的时间设下限。缓存 C++ 两版时间 1/295 通过。优化 Java 时间 8/122 通过且不比较内存，简单版内存 75/122 不通过。优化 Python 时间 1/66 通过，简单版 16/66 不满足前十或前 15% 门槛 10。Rust 通过三个对手的有效时间限额 0.046 s。Go 有六个精确对手，简单版通过 0.031 s / 1113.20 KB 限额，优化版 912 KB 仅比较时间，通过 0.031 s。历史成对运行仍是独立观察。

此前 Go 注释移动已由精确源码 Accepted #11330992（0.015 s / 912 KB）验证。原有注释 “added to the first letter” 从 import 块移到 `shift` 前，执行逻辑不变。此前 #11328873（0.015 s / 908 KB）为历史提交；各组时间和内存分别来自各自的一次提交。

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
