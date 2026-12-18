# 1880. 三个列表的共有数字

[Timus 1880](https://acm.timus.ru/problem.aspx?space=1&num=1880) · 难度 30 · two_pointers, hashing

原题作者 Denis Mukhametianov，出自 2011 年乌拉尔地区团队程序设计竞赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

一支队伍的三名队员各有一份"自己的"数的列表。一个数如果出现在全部三份列表中，就是队伍自己的数。这样的数有多少个？

时间限制：0.5 秒。内存限制：64 MB。

## 输入

三个块，每块两行：整数长度 n（1 ≤ n ≤ 4000），下一行恰好 n 个互不相同、严格递增的正整数，均不超过 10⁹。三份列表的长度可以不同。

## 输出

出现在全部三份列表中的数的个数。

## 检查

清单使用 tokens：运行器按空白分隔后逐字比较 token 序列。输出一个整数计数；
首尾空白允许，多余 token 或与预期 token 不同的写法会被拒绝。固定测试使用
保存的 `.out` 答案；生成测试由 C++基础版 计算预期输出，
它推进三个有序列表中当前值最小的指针。下文所述的独立二分查找检查属于
另外的验证，不是清单指定的参考程序。

## 样例

### 样例 1

输入：

```
5
2 5 8 17 30
5
1 2 8 20 30
5
2 3 8 17 25
```

输出：

```
2
```

## 解法

基础 C++、Go、Java、Rust 保存三个有序列表，用三个指针同步扫描。当前三个数相等就计数一次，然后推进所有指向最小当前值的指针；任一列表耗尽即停止。较小的数不可能在已超过它的列表后方出现，相等三元组恰好计数一次。每轮至少推进一个指针，总扫描工作与长度之和线性相关。

定义 N = n₁ + n₂ + n₃，I 为输入字节数。指针版本时间 O(I + N)，三个数组空间 O(N)。基础 Rust 还保留完整输入 String，总空间 O(I + N)。C++/Go/Java 使用库输入，包含输入及 token 缓冲的保守总空间上界为 O(I + N)。

基础 Python 读取并拆分完整输入，建立三个集合并求交。时间为期望 O(I + N)，不是哈希最坏情况保证；所有 token 与存活集合占 O(I + N) 空间。即使前一次交集为空，也仍读取三个列表。

我们的样例中只有 2 和 8 属于三个列表，17 和 30 各只属于两份，不能计入。匹配后推进三个指针，否则推进所有最小值指针。长度不等、单元素列表立即结束都合法。

独立检查枚举 {1,2,3,4,5} 的所有非空子集的有序三元组，并覆盖随机列表、最大长度、10⁹、EOF/CRLF 和缓冲边界。预期答案来自二分查找，不依赖另一份求交实现。

## 优化解法

C++ 和 Rust 只保存第一列表，将其有效前缀与后续列表边读边求交。 扫描指针跳过比新值小的候选，匹配值写回保留前缀。 写位置不超过扫描位置，不会覆盖尚未检查的候选。 即使交集为空，两份后续列表也全部读完。

C++ 使用 getchar 和固定 4000 个 int 的数组：始终分配 16000 字节，不随交集缩小。 Rust 分配 n₁ 个 u32，另有 1024 字节输入缓冲；有效前缀缩短不会减小原分配。 两者时间 O(I + N)，空间分别为固定容量的 O(4000) 和 O(n₁ + 1024)。

优化 Python 建立第一集合，以 islice 迭代器调用 intersection_update。 与第二列表求交时找齐候选即可提前停止，因此必须显式耗尽第二迭代器后再读第三长度。 交集为空则不逻辑解析第三列表，但 8192 字节读取器可能已预读其中一些字节。 与第三列表求交也可提前结束，因为之后无需其他字段。 os.write 直接输出，再 os._exit(0)，无需刷新缓冲 print。

对普通有界十进制 token，Python 期望时间上界 O(I + N)，空间 O(n₁ + B + T)，其中 B = 8192，T 为跨块保留的最大 token 长度。 这不是哈希最坏情况保证。 任意延长数字写法会使反复拼接尾段的成本超过线性；线性界假设 token 长度有界。 缓冲、尾段和首集合不会随最终保留值数量一起消失。

## 语言说明

基础 C++/Go/Java/Rust 使用排序指针，Python 使用集合。 Go 是 bufio 加 fmt.Fscan；Java 是 BufferedReader 加 StreamTokenizer，不是 Scanner。 10⁹ 以内数值适合所用 32 位整数，StreamTokenizer 的 double 在转整数前也能精确表示。 答案最多 4000。 可读版本与不同的紧凑实现均保留；基础版本达标时无需复制优化文件。

应用统一时间下限后的表内成对比较：C++: 比较时间相同且记录内存更低; Rust: 记录时间和内存均更低; Python: 比较时间相同且记录内存更低。这些观察支持保留的角色；专用解析与输出增加实现细节，单次运行不能证明可重复的因果加速。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1880_hashing.py](1880_hashing.py) | Python 3.12 x64 | hashing | O(I + N) expected time; O(I + N) space | AC | 0.078 s | 1860 KB | 11291026 |
| [1880_two_pointers.cpp](1880_two_pointers.cpp) | G++ 13.2 x64 | two_pointers | O(I + N) time; O(I + N) total space | AC | 0.015 s | 240 KB | 11303522 |
| [1880_two_pointers.go](1880_two_pointers.go) | Go 1.14 x64 | two_pointers | O(I + N) time; O(I + N) total space | AC | 0.046 s | 1364 KB | 11291024 |
| [1880_two_pointers.java](1880_two_pointers.java) | Java 1.8 | two_pointers | O(I + N) time; O(I + N) total space | AC | 0.093 s | 536 KB | 11303524 |
| [1880_two_pointers.rs](1880_two_pointers.rs) | Rust 1.75 x64 | two_pointers | O(I + N) time; O(I + N) total space | AC | 0.046 s | 500 KB | 11303525 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1880_two_pointers_optimized.cpp](1880_two_pointers_optimized.cpp) | G++ 13.2 x64 | two_pointers | O(I + N) time; O(4000) space | AC | 0.015 s | 108 KB | 11303644 |
| [1880_two_pointers_optimized.rs](1880_two_pointers_optimized.rs) | Rust 1.75 x64 | two_pointers | O(I + N) time; O(n1 + 1024) space | AC | 0.031 s | 228 KB | 11303645 |
| [1880_hashing_optimized.py](1880_hashing_optimized.py) | Python 3.12 x64 | hashing | O(I + N) expected time for bounded tokens; O(n1 + B + T) space | AC | 0.078 s | 1376 KB | 11335167 |
