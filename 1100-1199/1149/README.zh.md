# 1149. 写出嵌套的正弦表达式

[Timus 1149](https://acm.timus.ru/problem.aspx?space=1&num=1149) · 难度 61 · strings

原题作者 Vladimir Gladkov，出自 2001 年 4 月在彼尔姆举行的乌拉尔团体程序设计锦标赛热身赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

令 `Aₙ = sin(1−sin(2+sin(3−…sin(n)…)))`，其中符号减、加交替，并令
`S_N = (…((A₁+N)A₂+N−1)A₃+…+2)A_N+1`。对 `1 ≤ N ≤ 200`，按样例的格式原样输出
`S_N` 的文本，不含空格。

时间限制：1 秒。内存限制：64 MB。

## 输入

`N`。

## 输出

表达式 `S_N`。

## 评测方式

仓库按 `tests/tests.json` 精确比较 token。表达式须作为一个
token 与参考相同，首尾空白忽略，表达式内部空白会拆分 token
而失败。不计算正弦的数值。

## 样例

### 样例 1

输入：

```
6
```

输出：

```
(((((sin(1)+6)sin(1-sin(2))+5)sin(1-sin(2+sin(3)))+4)sin(1-sin(2+sin(3-sin(4))))+3)sin(1-sin(2+sin(3-sin(4+sin(5)))))+2)sin(1-sin(2+sin(3-sin(4+sin(5-sin(6))))))+1
```

## 解法

只要求输出文本，不需要计算。`Aₙ` 是 `sin(1`，然后对每个后续的 `k` 写出符号
（奇数后面是减号，偶数后面是加号）和 `sin(k`，最后是 `n` 个右括号。`S_N` 以
`N − 1` 个左括号开头；然后对 `i` 从 1 到 `N` 依次写出 `Aᵢ`、加号、数
`N − i + 1`，除最后一部分外每部分后面跟一个右括号。输出约有 `4·N²` 个
字符，`N = 200` 时为 16.5 万，用一个字符串拼成。`O(N²)`。

设 D 为输出字符数。五个基础版都保留完整答案，辅助空间
O(D+N) 字符/列表项，含 Python parts 与连接后的字符串；
N<=200 时临时正弦串有 O(N) 字符。Rust 另存 I 字节输入，
Python 保存输入行。优化 Python 虽分段输出，仍保留增长前缀和
当前片段，O(N) 字符，并非 O(1)。优化 C++ 用固定数值/stdio
状态流式输出；Java 用固定 4096 字节缓冲和至多三层数字输出
递归。输出工作 O(D)，表内 O(N²) 使用参数至多三位数的限制。
若十进制宽度无界，D=Theta(N² log(N+1))。

注意事项：

- `k` 后面的符号取决于 `k` 本身，而不是正弦的嵌套深度；
- 最后一部分 `A_N+1` 后面没有右括号；
- `N = 1` 时答案就是 `sin(1)+1`；
- 任何地方都没有空格。

答案已在所有测试上与另一种构造方式比对：从内向外包裹表达式 `(S)Aᵢ+…`，
`Aᵢ` 用递归构造。

## 优化解法

优化的 C++ 解法用 `scanf`、`printf` 和 `putchar` 代替 `iostream`，逐段输出
表达式，而不是先拼成 `std::string`，因此很长的答案从不整个放在内存里：128 KB，
而不是 768 KB。

优化 Java 直接写入 4096 字节缓冲并逐字节解析，替代 Scanner：
基础 0.125 s / 4356 KB，优化 0.046 s / 372 KB。优化 Python
延伸前一个正弦前缀并输出片段：基础 0.046 s / 780 KB，优化
0.062 s / 384 KB，记录时间多一个刻度，并非相同。两个 Python
源码均通过低于 1 MiB 的普通时间名次，配对内存减少不是
独立准入规则。

## 各语言说明

- 简单的 Python 解法拼接片段列表；其他简单解法使用字符串或构建器。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1149_strings.cpp](1149_strings.cpp) | G++ 13.2 x64 | strings | O(N²) | AC | 0.015 s | 768 KB | 11280016 |
| [1149_strings.go](1149_strings.go) | Go 1.14 x64 | strings | O(N²) | AC | 0.015 s | 2976 KB | 11280150 |
| [1149_strings.java](1149_strings.java) | Java 1.8 | strings | O(N²) | AC | 0.125 s | 4356 KB | 11280213 |
| [1149_strings.py](1149_strings.py) | Python 3.12 x64 | strings | O(N²) | AC | 0.046 s | 780 KB | 11280177 |
| [1149_strings.rs](1149_strings.rs) | Rust 1.75 x64 | strings | O(N²) | AC | 0.015 s | 636 KB | 11280243 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1149_strings_optimized.cpp](1149_strings_optimized.cpp) | G++ 13.2 x64 | strings | O(N²) | AC | 0.015 s | 128 KB | 11303572 |
| [1149_strings_optimized.java](1149_strings_optimized.java) | Java 1.8 | strings | O(N²) | AC | 0.046 s | 372 KB | 11303716 |
| [1149_strings_optimized.py](1149_strings_optimized.py) | Python 3.12 x64 | strings | O(N²) | AC | 0.062 s | 384 KB | 11303717 |
