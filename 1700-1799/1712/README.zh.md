# 1712. 读取旋转格栅

[Timus 1712](https://acm.timus.ru/problem.aspx?space=1&num=1712) · 难度 86 · implementation

原题作者 Alex Samsonov，由 Alexander Ipatov 整理，出自 NEERC 2009 东部分区赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

时间限制：0.5秒。内存限制：64MB。

一张 4 × 4 的格栅上开了四个窗口。把它放在 4 × 4 的纸上会露出四个格子，按阅读顺序在其中写下 16 个字母密码的
接下来四个字母。然后把格栅顺时针转 90°，如此重复四次，每个格子恰好写入一个字母。
给定初始位置的格栅和写满的纸，还原密码。

## 输入

格栅的四行（X 表示窗口，. 表示纸），然后是纸的四行：大小写拉丁字母。

每行恰四字符，无内部空格。保证四个孔构成合法格栅，四朝向各纸格恰暴露一次；剩余纸片按共边连通且为一整块。这些为输入保证，无需程序拒绝或修补非法格栅。

## 输出

16 个字母的密码。

## 评测方式

清单比较 token：恰好一个区分大小写的16字母密码。忽略外围空白，拒绝拆分、变换大小写或额外 token。固定测试用保存答案，生成测试用基础 C++ 遍历参考。生成器检查纸片连通。独立验证可逆旋转植入已知密码并枚举连通合法格栅；不是随附运行器执行的额外判定器。自制样例用连通角格栅与不同大小写字母。

## 样例

### 样例 1

输入：

```
XX..
XX..
....
....
AbEf
CdGh
MnIj
OpKl
```

输出：

```
AbCdEfGhIjKlMnOp
```

## 解法

重演书写过程。在四个位置中的每一个，按行、从左到右收集窗口下的字母，然后旋转格栅。
顺时针旋转把格子 (r, c) 移到 (c, 3 − r)，所以旋转后的格栅在 (r, c) 处的内容是旧格栅在 (3 − c, r) 处的内容。`O(1)`。

注意事项：

- 同一位置内的字母按窗口的阅读顺序排列，而不是按它们在上一个位置中被找到的顺序；
- 旋转方向是顺时针：反方向旋转会以不同顺序读取同样的格子（测试 04 的四个窗口都在一个角上）；
- 输入中没有空格，所以在任何语言中按单词读取都可行。

## 优化解法

`Java 优化版`以16位掩码保存孔。每次顺时针方向按阅读顺序扫描16格，同时按(r,c)->(c,3-r)建立旋转掩码。输入跳过空白而不构造格子字符串，输出为含换行的17字节数组并在结束前刷新。不使用答案表或通用文本格式化。固定4x4问题时间空间O(1)，教学遍历独立保留。

当前达标覆盖以精确源码 Accepted 和[公共标准](../../RATING_CRITERIA.md)为据。两个 C++ 均过；Go 通过精确版本小群体两项比较；优化 Java 覆盖速度并保留易读基础。基础 CPython 覆盖 Python，独立 PyPy 坐标替代版仍带星号。Rust 明确回退同族旧版本，两个文件按普通时间排名过，不套精确版本稀疏参考。测量与提交仅列于表。

Python 替代版只按(r,c)->(c,3-r)旋转洞坐标，每次读取前排序以保持行优先，不创建新格栅字符串。以一个 bytearray 收集密码字节，4x4时间空间均常数。os._exit(0)前刷新输出；进程收尾改变不保证可移植收益。保留易读遍历。

C++ 替代版逐字符将两个4x4方格读入固定数组，遍历各方向时以 putchar 输出可见字母；当前 Java 掩码实现在上文另述。

Rust 优化版. 以固定 4×4 数组表示格栅和纸面。直接读入字节，按行输出每种朝向下可见的格子，再用另一个固定数组旋转掩码。固定棋盘的四种朝向耗时和额外空间均为 O(1)，无需嵌套 Vec 分配或累积答案。 Rust 通过 C 运行库输入输出，避免完整的解码输入输出 String 和 Rust 格式化。简单且已通过评测的源代码保持不变。

## 各语言说明

所有语言按[RATING_CRITERIA.md](../../RATING_CRITERIA.md)：所需指标前10或前15%，精确版本1–10对手则改参考规则。先排除本方所有提交；另一作者的多次提交分别计数，样本是提交而非独立人数。排除低于0.015 s的对手，本方时间以此为下限；内存低于1024KB仅比时间。N个对手显示分母N+1含本方，并列共享名次；无额外第一名或降低30%要求。

PyPy 替代版与基础 CPython 属不同运行时观察，不是同解释器受控比较。Rust 回退含两个 Rust1.25提交和一个 Rust1.58提交，是数值群体而非无对手定性批准。达标基础文件无需相同优化副本。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1712_implementation.cpp](1712_implementation.cpp) | G++ 13.2 x64 | implementation | O(1) | AC | 0.015 s | 348 KB | 11303500 |
| [1712_implementation.go](1712_implementation.go) | Go 1.14 x64 | implementation | O(1) | AC | 0.031 s | 1076 KB | 11289216 |
| [1712_implementation.java](1712_implementation.java) | Java 1.8 | implementation | O(1) | AC | 0.140 s | 1568 KB | 11289222 |
| [1712_implementation.py](1712_implementation.py) | Python 3.12 x64 | implementation | O(1) | AC | 0.078 s | 492 KB | 11303501 |
| [1712_implementation.rs](1712_implementation.rs) | Rust 1.75 x64 | implementation | O(1) | AC | 0.031 s | 236 KB | 11303502 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1712_implementation_optimized.cpp](1712_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(1) | AC | 0.015 s | 84 KB | 11303634 |
| [1712_implementation_optimized.java](1712_implementation_optimized.java) | Java 1.8 | implementation | O(1), fixed 4x4 grille | AC | 0.093 s | 332 KB | 11334244 |
| [1712_implementation_optimized.rs](1712_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(1) | AC | 0.046 s | 52 KB | 11324863 |
| [1712_implementation_optimized.py](1712_implementation_optimized.py) \* | PyPy 3.10 x64 | implementation | O(1), fixed 4×4 grid | AC | 0.14 s | 256 KB | 11325478 |

\* Accepted；尚未达到排名目标，该版本仍有优化空间。
