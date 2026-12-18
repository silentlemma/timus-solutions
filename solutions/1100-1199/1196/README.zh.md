# 1196. 学生写的年份中有多少出现在老师的列表里

[Timus 1196](https://acm.timus.ru/problem.aspx?space=1&num=1196) · 难度 52 · binary_search, hashing

原题为民间流传的题目，出自 2002 年 3 月 2 日第五届中学生团体程序设计锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

老师有一个已排序的 `1 ≤ N ≤ 15000` 个年份的列表，学生以任意顺序写下
`1 ≤ M ≤ 10⁶` 个年份；两个列表都可能有重复，每个年份在 1 到 `10⁹` 之间。统计学生
列表中有多少条也出现在老师的列表里。

时间限制：1.5 秒。内存限制：64 MB。

## 输入

`N` 和老师的年份（每行一个），然后是 `M` 和学生的年份。

## 输出

匹配的条数。

## 评测方式

仓库测试精确比较整数答案词元，忽略词元间空白和换行，不要求特定的外围空白格式。

## 样例

### 样例 1

输入：

```
3
1400
1700
2001
6
1700
1400
1700
1600
2001
1999
```

输出：

```
4
```

## 解法

老师的列表已经排好序，所以学生的每个年份都用二分查找；每次匹配都计数，包括学生
一方的重复，而老师一方的重复不影响结果。`O(N + M log(N + 1))`。含两个计数，最多读取 1 015 002 个整数。缓冲解析改变输入开销；完整程序的计时不能单独确定读取和查找的成本。

二分工作O(N+M log(N+1))，另有O(I)读取。C++/Go/Java保存O(N)教师年份及有界读取缓冲。Rust保存输入String及教师向量，空间O(I+N)。两个Python版本均流式处理学生年份，保存U个不同教师年份和最长L字节行，空间O(U+L)；哈希集合期望时间O(N+M)，并非碰撞最坏保证。

注意事项：

- 学生写了两次的年份要计两次；
- 输入约有一百万行，在某些语言中逐行慢速读取可能超时。

答案已在所有测试上与另一份使用哈希集合的独立解答比对。

## 优化解法

优化 C++ 用 `fread` 按 64 KB 分块读取，再手工解析至多 1 015 002 个整数 token，而不是为每个 token 调用 `scanf`。二分查找不变。

Go替代版使用4KB缓冲解析、int32教师年份及自行实现的二分。Python替代版逐行转换日期并用map计数。Rust由易读源码覆盖，保留输入String及教师年份向量。

## 各语言说明

- Python 把老师的年份放进集合；其他语言在排序数组上二分查找。
- Python 逐行读取学生的年份。若一次性切分全部输入，内存中会同时存在一百万个小字符串，约 62 MB，
  这样的版本在测试 8 上超出了 64 MB 的限制。

Java 优化版直接从字节缓冲解析年份，在有序基本类型数组中二分查找，避免装箱。

上述源码修订均已取得各自的 Accepted。解答表列出与最终源码对应的提交编号及同次运行的时间和内存；较早的观察对应此前的修订。所有有教学价值的简单实现均保留。

表格角色遵循[实现规则](../../IMPLEMENTATION_POLICY.md)。基础表保留易读实现与有用的不同算法；达标基础版已覆盖对应语言。单独优化行先按记录时间、同时间再按更小内存选择。历史调优文件名不改变当前表格角色。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|---|---|---|---|---|---|---|---|
| [1196_binary_search.cpp](1196_binary_search.cpp) | G++ 13.2 x64 | binary_search | O(N + M log(N + 1)) | AC | 0.687 s | 256 KB | 11283484 |
| [1196_binary_search.go](1196_binary_search.go) | Go 1.14 x64 | binary_search | O(N + M log(N + 1)) | AC | 0.171 s | 5576 KB | 11283485 |
| [1196_binary_search.java](1196_binary_search.java) | Java 1.8 | binary_search | O(N + M log(N + 1)) | AC | 0.328 s | 592 KB | 11303453 |
| [1196_binary_search.rs](1196_binary_search.rs) | Rust 1.75 x64 | binary_search | O(N + M log(N + 1)) | AC | 0.031 s | 9300 KB | 11283493 |
| [1196_hashing.py](1196_hashing.py) | Python 3.12 x64 | hashing | O(N + M) expected | AC | 0.687 s | 1456 KB | 11283490 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|---|---|---|---|---|---|---|---|
| [1196_binary_search_optimized.cpp](1196_binary_search_optimized.cpp) | G++ 13.2 x64 | binary_search | O(N + M log(N + 1)) | AC | 0.046 s | 248 KB | 11335527 |
| [1196_binary_search_optimized.go](1196_binary_search_optimized.go) | Go 1.14 x64 | binary_search | O(N + M log(N + 1)) | AC | 0.062 s | 996 KB | 11303718 |
| [1196_hashing_optimized.py](1196_hashing_optimized.py) | Python 3.12 x64 | hashing | O(N + M) expected | AC | 0.343 s | 1324 KB | 11303721 |
| [1196_binary_search_optimized.java](1196_binary_search_optimized.java) | Java 1.8 | binary_search | O(N + M log(N + 1)) | AC | 0.218 s | 456 KB | 11331037 |
