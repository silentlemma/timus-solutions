# 1110. N 次幂余数为 Y 的所有剩余

[Timus 1110](https://acm.timus.ru/problem.aspx?space=1&num=1110) · 难度 53 · bruteforce

原题出自保加利亚全国信息学奥林匹克竞赛第一天。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

给定 `N`、`M` 和 `Y`（`0 < N < 999`，`1 < M < 999`，`0 < Y < 999`），求 `[0, M − 1]` 中所有满足 `X^N mod M = Y`
的整数 `X`。

输入的 N、M、Y 都是整数。

时间限制：0.5 秒。内存限制：64 MB。

## 输入

一行 `N M Y`。

## 输出

按递增顺序输出所有这样的 `X`，用空格分隔；如果没有，输出 `-1`。

## 评测方式

输出按记号逐个比较；多余的空白字符无关紧要。

## 样例

### 样例 1

输入：

```
2 10 9
```

输出：

```
3 7
```

## 解法

候选不到一千个，所以逐个尝试 `X`，用快速幂计算 `X^N mod M`，每次乘法后都对 `M` 取余。`O(M log N)`。

快速幂保持 result*b^e 与原始 X^N 模 M 同余。奇数指数时乘入
result，再将 b 平方、e 减半，保持该不变量；e=0 得到精确余数。
0..M-1 的每个 X 恰检查一次，因此保留全部且仅有的根，并已升序。
结果为空时输出 -1。N=1 时每个候选仅需常数工作。

幂函数只用O(1)算术字。简单C++存O(M)个整数根；简单Go/Rust存根字符串和连接答案，简单Java存答案构建器。简单Python存整数根及格式化输出。若输出P字节，这些答案占O(M+P)；这里每根最多三位，故为O(M)。Python/Rust另存I字节输入。优化C++直接输出，只用O(1)状态；优化Java存O(M)标记/输出字节；优化Python存根字符串与连接答案。优化Go直接把十进制根追加到一个O(M)字节答案，使用固定4096字节输入缓冲，不保存全文或独立根字符串。库缓冲另计。

注意事项：

- `Y` 可能等于或大于 `M`；余数不可能如此，这时答案是 `-1`；
- `X^N` 本身大得惊人：每一步都要取余，乘积保持在 `M²` 以下，32 位整数放得下；
- 当 `N = 1` 时，只要 `Y < M`，答案就只有 `Y`。

答案经过验证：与朴素的重复乘法比对，对每个 `X` 做 `N` 次乘法。

## 优化解法

Java 优化版. Java 保留重复平方的穷举模根搜索，但将 x 与 M-x 配对：N 为偶数时两者幂相同，奇数时互为模 M 的相反数。因此一次幂计算检查两个余数；零单独处理，Y>=M 时无根。布尔数组标记根，再用有界字节缓冲区按升序输出，或输出 -1。M<999，每个根至多三位十进制数字，4*M 字节答案缓冲区足够。时间 O(M log N)，辅助空间 O(M)。保留直接整数解析，无答案表或另一数论求根算法。

Python 优化版。两个 Python 版本都已使用三参数
pow 和一次连接输出。优化版直接保存根字符串，而非整数列表再
在打印时转换；使用 stdin.buffer，写出时不加末尾换行，显式
刷新后调用 os._exit(0)。根测试及升序不变，空列表仍输出 -1。
变化在输出和运行时结束处理，不是穷举模幂算法。 表中的成对提交显示优化 Python 用更高内存换取了更短时间。单个显示刻度本身不能证明普遍加速。

C++ 优化版在升序搜索找到模根时立即输出，不把根收集到向量中。输出仍保持递增顺序；没有根时输出 -1。

以下版本使用统一的[排名标准](../../RATING_CRITERIA.md)，并具有精确源码的 Accepted 证据。此前的性能讨论记录历史提交及快照，不构成另一套现行准入规则。有意义的简单版本及此前不同的实现均保留。

Go替代版以固定4096字节缓冲区增量读取词元，不保存全文。用strconv在一个字节缓冲区中构造答案并一次写出，避免fmt及通用值接口。升序枚举模根与平方求幂不变。答案至多含M个有界宽度数，除固定输入缓冲外占O(M)空间。时间O(I+M log N)，I为输入字节数。

## 语言说明

- Python 使用内置的三参数 `pow`；其他语言自带一个小的幂函数。

上述源码修订均已取得各自的 Accepted。解答表列出与最终源码对应的提交编号及同次运行的时间和内存；较早的观察对应此前的修订。所有有教学价值的简单实现均保留。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1110_bruteforce.cpp](1110_bruteforce.cpp) | G++ 13.2 x64 | bruteforce | O(M log N) | AC | 0.015 s | 196 KB | 11279202 |
| [1110_bruteforce.go](1110_bruteforce.go) | Go 1.14 x64 | bruteforce | O(M log N) | AC | 0.015 s | 1104 KB | 11279203 |
| [1110_bruteforce.java](1110_bruteforce.java) | Java 1.8 | bruteforce | O(M log N) | AC | 0.109 s | 1568 KB | 11279205 |
| [1110_bruteforce.py](1110_bruteforce.py) | Python 3.12 x64 | bruteforce | O(M log N) | AC | 0.078 s | 352 KB | 11279204 |
| [1110_bruteforce.rs](1110_bruteforce.rs) | Rust 1.75 x64 | bruteforce | O(M log N) | AC | 0.015 s | 212 KB | 11279206 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1110_bruteforce_optimized.cpp](1110_bruteforce_optimized.cpp) | G++ 13.2 x64 | bruteforce | O(M log N) | AC | 0.015 s | 128 KB | 11303557 |
| [1110_bruteforce_optimized.java](1110_bruteforce_optimized.java) | Java 1.8 | bruteforce | O(M log N) time; O(M) auxiliary space | AC | 0.078 s | 324 KB | 11335478 |
| [1110_bruteforce_optimized.py](1110_bruteforce_optimized.py) | Python 3.12 x64 | bruteforce | O(M log N) | AC | 0.062 s | 624 KB | 11335534 |
| [1110_bruteforce_optimized.go](1110_bruteforce_optimized.go) | Go 1.14 x64 | bruteforce | O(M log N) | AC | 0.015 s | 812 KB | 11339554 |
