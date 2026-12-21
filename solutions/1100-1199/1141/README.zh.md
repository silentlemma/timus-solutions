# 1141. 通过分解模数解密小规模 RSA 消息

[Timus 1141](https://acm.timus.ru/problem.aspx?space=1&num=1141) · 难度 364 · number_theory

原题作者：Mikhail Medvedev。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

对最多 `K ≤ 2000` 组询问 `e, n, c ≤ 32000`，其中 `n = p·q` 为两个不同奇素数
之积，`1 ≤ e < (p − 1)(q − 1)` 且与 `(p − 1)(q − 1)` 互素，求满足
`m^e ≡ c (mod n)` 的消息 `m`。

时间限制：1 秒。内存限制：64 MB。

## 输入

`K`，然后 `K` 行，每行是 `e`、`n` 和 `c`。

## 输出

每行一个 `m`。

## 评测方式

仓库按 `tests/tests.json` 精确比较 token。每次询问输出一个
与参考解密一致的整数，空白无关。检查器并非只验证模相等，
不接受任意同余代表值。

## 样例

### 样例 1

输入：

```
3
9 187 129
11 221 56
7 391 204
```

输出：

```
7
23
17
```

## 解法

这是模数极小的 RSA，可以直接破解。从 3 开始用奇数试除，最多 `√n < 179` 步
就能找到 `p`，于是 `φ = (p − 1)(q − 1)`。由于 `e` 与 `φ` 互素，它在模 `φ` 下
有逆元 `d`，用扩展欧几里得算法求出。于是 `c^d ≡ m^(e·d) ≡ m (mod n)`：对
整除 `n` 的每个素数 `r`，`e·d = 1 + t·φ` 等于 `1` 加上 `r − 1` 的倍数，由费马
小定理得 `m^(e·d) ≡ m (mod r)`，即使 `r` 整除 `m` 也成立，再用中国剩余定理
合并两个素数。所以 `m = c^d mod n`，用快速幂求出。每组询问
`O(√n + log n)`。

试除、迭代扩展 Euclid 及幂模每次只需 O(1) 个活跃有界整数
字，无递归。简单 Go 经固定缓冲流式输出。简单 C++/Java/Rust
保留全部答案文本，在 n<=32000 下为 O(K) 字符；Python 保留
K 个答案整数及格式化输出。Python/Rust 另存 I 字节输入，
Python 还有 split 记号。故输入输出峰值 O(I+K)，不等于常数
算术状态。优化 Go/Rust 用固定读写缓冲及至178的筛/素数表，
在规定模数界下空间 O(1)，与 K 无关。字节读写另加时间。

注意事项：

- `c` 可能大于 `n` 或为负数，快速幂会先把它化为 `[0, n)` 中的规范剩余；
- 消息可能与 `n` 有公因子；由于 `n` 不含平方因子，解密仍然成立；
- 扩展欧几里得算法得到的逆元可能为负，要调整到 `[0, φ)`；
- 所有乘积都小于 `32000²`，在 64 位整数范围内。

答案已在所有测试上与枚举 `0` 到 `n − 1` 的全部 `m` 的结果比对，同时确认了
答案唯一。

## 优化解法

Go 和 Rust 一次筛出不超过 178 的奇质数，仅用这些质数分解每个 n ≤ 32000 的模数。随后用扩展欧几里得算法求逆指数，再用二进制快速幂解密。Go 使用固定字节缓冲区并直接输出十进制数字；Rust 逐步处理输入输出。质数表使用固定大小的数组。

精确源码缓存确认当前 C++/Java/Python 及两个 Rust 都通过
低于 1 MiB 的普通时间名次；这些行不比较内存。Go 在过滤
低于 0.015 s 的对手后无可比结果，数值目标未知，不等于失败
或自动通过。已存两个 Go 实现的定性审查与名次证据分开。使用统一
[排名标准](../../../docs/RATING_CRITERIA.md)，教学行不加星号，
合格基础版直接复用，不创建相同副本。

## 各语言说明

以下说明针对基础实现。

- 所有语言用同样的方式分解、求逆和求幂；Python 用内置的
  `pow(e, -1, phi)` 求逆元。

## 解答

加入有符号 ciphertext 规范化后，已逐项对照当前 Accepted C++ 参考实现重新验证两个 Go 实现。当前 Accepted 哈希与全部 14 个仓库测试均绑定在私有复核记录中。这些是算法定性评估，不代表数值名次。

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1141_number_theory.cpp](1141_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(K (√n + log n)) | AC | 0.015 s | 208 KB | 11344368 |
| [1141_number_theory.go](1141_number_theory.go) | Go 1.14 x64 | number_theory | O(K (√n + log n)) | AC | 0.031 s | 1168 KB | 11344369 |
| [1141_number_theory.java](1141_number_theory.java) | Java 1.8 | number_theory | O(K (√n + log n)) | AC | 0.078 s | 592 KB | 11344370 |
| [1141_number_theory.py](1141_number_theory.py) | Python 3.12 x64 | number_theory | O(K (√n + log n)) | AC | 0.046 s | 992 KB | 11279446 |
| [1141_number_theory.rs](1141_number_theory.rs) | Rust 1.75 x64 | number_theory | O(K (√n + log n)) | AC | 0.015 s | 344 KB | 11344371 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1141_number_theory_optimized.go](1141_number_theory_optimized.go) | Go 1.14 x64 | number_theory | O(K (√n + log n)) | AC | 0.001 s | 796 KB | 11344372 |
| [1141_number_theory_optimized.rs](1141_number_theory_optimized.rs) | Rust 1.75 x64 | number_theory | O(K (√n + log n)) | AC | 0.001 s | 208 KB | 11344373 |
