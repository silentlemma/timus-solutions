# 1910. 和最大的连续三项

[Timus 1910](https://acm.timus.ru/problem.aspx?space=1&num=1910) · difficulty 34 · implementation

原题作者 Denis Dublennykh，比赛 NEERC 2012, Eastern subregional contest。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

**当前源码已核对的 Accepted。** `1910_implementation_optimized.java` — #11335180, 0.093 s / 324 KB。每个列出的回执均匹配当前源码字节；表格的时间与内存来自同一次提交。下方历史比较描述其各自的旧源码，保留易读教学版本。

**当前排名检查（保存的榜单）。** 五个可用语言族均由源码已核对的达标 Accepted 覆盖：C++、Go、Java、Python、Rust。低于 1024 KB 时不比较内存，达到该值时同时比较时间和内存。即使快速覆盖由另一个实现提供，也保留有意义的易读基础版。历史比较描述其各自的源码与配对指标。

## 任务

给定正数序列，找出和最大的连续三个元素。输出该和以及中间元素从一开始
的下标。保证取得最大和的三元组唯一。时间限制 1 秒，内存限制 64 MB。

## 输入

第一行给出 n（3 ≤ n ≤ 1000）。第二行给出 n 个以空格分隔的整数
aᵢ（1 ≤ aᵢ ≤ 10⁶）。

## 输出

最大和，以及中间元素从一开始的下标。

## 评测方式

恰好两个文本整数记号，顺序为和、位置；空白可变。记号比较不归一化前导零、加号或小数写法。

## 样例

```
7
3 8 2 9 10 7 1
```

```
26 5
```

## 解法

把第二节到倒数第二节依次当作三节中间的一节：把它和两个邻居相加，记下最大的和
以及它的编号。题目保证最优的三节唯一，所以用严格比较即可。`O(n)`；和不超过
3·10⁶，32 位整数放得下。

注意事项：

- 答案是中间一节的编号，从 1 开始计数；
- n = 3 时只有一组三节。

## 优化解法

`1910_implementation_optimized.java`. Java 保留滑动三元组最大值。只保存前两个值，读入新值后求和，严格变大时更新最优和及从一开始的中间位置。题目保证最大值唯一，因此严格比较足够。和至多 3000000，可用 int。固定字节输入与直接数字输出避免 Scanner、字符串拼接和通用整数格式化，不保存整个序列。时间 O(N)，辅助空间 O(1)。

**历史测量。** 精确源代码 Java 1.8 Accepted #11327450：0.078 s / 356 KB。2026-11-20 保存的编译器组比较：时间 1/532、内存 2/532。低于 1024 KB 时严格收录只看时间：前十或前 15%，相同指标共享名次，百分比名额向上取整。此 Java 无星号，因为它已通过统一的仅时间标准；不存在独立的第一名目标。此前记录的优化运行 #11303787 为 0.125 s / 380 KB，是独立历史指标对，并非本源代码的此前测量。Java 教学源码保持不变。

- `1910_implementation_optimized.java` (#11335180): 0.093 s / 324 KB; 保留教学基础版 `1910_implementation.java`: 0.156 s / 2372 KB.

优化的 C++ 解法不保存各节：它用 `scanf` 逐个读入，只记住当前一节之前的两节，三节
之和只需要这些：128 KB，而不是 192 KB，时间不变。

### 新的已通过版本

以下版本使用统一的[排名标准](../../RATING_CRITERIA.md)，并具有精确源码的 Accepted 证据。此前的性能讨论记录历史提交及快照，不构成另一套现行准入规则。有意义的简单版本及此前不同的实现均保留。

`1910_implementation_optimized.rs`. C 入口直接调用求解函数，返回前刷新 Rust 输出；保留普通入口的原实现。

**历史测量。** Accepted #11328940 (Rust 1.75 x64): **0.015 s / 136 KB**. 历史对照: `1910_implementation.rs` (Rust 1.75 x64) — 0.031 s / 236 KB (#11303334).

优化 Java 版本保留三值滑动窗口单次扫描。数字循环在 4 KB 补充缓冲中使用局部位置，替代逐字节调用辅助函数及更新共享字段。正数和与下标直接写入 16 字节数组，一次输出；最多需七位和、三位下标及两个分隔符。时间 O(I+n)，额外空间 O(B)，源码已核对的 Accepted #11335180 为 0.093 s / 324 KB。

## 各语言说明

五份基础版都保存整个数组。C++ 空间 O(n)，Go/Java 为 O(n+B)，B 是最长数字记号/扫描缓冲。Python 保存完整记号和整数列表，Rust 保存 String 和解析向量：总 O(L+n)，L 为输入字节数。含读取时间 O(L+n)，三元组扫描 O(n)。严格增大才更新；唯一最大保证无并列歧义。n=3 时位置必为 2；和最多 3000000，适合各源码整数类型。

优化 C++/Java 仅保留前两个值，固定输入输出缓冲使工作空间为 O(1)。
Java 补充 4096 字节输入数组，词元可以跨越补充边界。每个答案的数字先逆序
写入 16 字节输出数组，再在该数组内反转对应片段，没有额外数字临时数组。
优化 Rust 同样滚动保存两个值，但 read_to_end 保留全部 L 字节，总空间 O(L)。
C 入口调用求解并在返回前显式刷新 Rust 输出；64 字节输出缓冲容纳和与下标。
优化 Python 的 map 惰性转换，但 read().split() 物化全部词元，空间 O(L+n)。
它从描述符 0 读取，不使用提前退出。以上版本的时间均为 O(L+n)。

简单 Go 读取文本并用十进制 strconv.Atoi 解析，不依赖 fmt.Fscan 的进制推断。数组、三元组遍历及解释性注释均保留。精确 Accepted #11333015 为 0.031 秒 / 1084 KB；先前的源码待验证事项已解决。

自编样例的和为 13,19,21,26,18，答案为 26、中间位置 5。固定测试使用保存的 `.out` 答案；生成测试由 `1910_implementation.cpp` 扫描所有相邻三元组，计算预期数对。生成器确保最大值唯一，token 检查比较完整的和/位置数对。清单不运行独立的前缀和参考程序；测试运行器检查目标程序，包括实际 PyPy。

**历史测量。** [统一标准](../../RATING_CRITERIA.md) 为前十/前15%，精确编译器1–10对手则选参考并给评测时钟步容差。先排除其他作者低于0.015秒；本方严格不足1024KB只比时间。无30%豁免或另设第一名。C++ 排除606低时间后391当前对手，两版时间1/392通过。Java531条，快速1/532且356KB通过；基础时间345/532、内存261/532未过，保留教学。Python149当前记录（118CPython3.12、31PyPy3.10），基础1/150过，PyPy145/150既非前十也非前15%（限23）。240KB内存第一不能弥补仅时间标准，故保留其星号。.140秒/240KB对基础.062秒/452KB耗时更长，但内存占用更低。

保存的同编译器参考给出 Go 上限 0.031 秒 / 1380 KB；当前基础版 0.031 秒 / 1084 KB 两项均达标。Rust 根据第二个参考的时间上限为 0.031 秒，低于 1024 KB 时不比较内存。基础 Rust 0.031 秒 / 236 KB 达标；优化 Rust #11334938 的 0.046 秒 / 152 KB 时间未达标并保留星号。Java #11335180 的 0.093 秒 / 324 KB 现已按时间达标并覆盖剩余的 Java 位置。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1910_implementation.cpp](1910_implementation.cpp) | G++ 13.2 x64 | implementation | O(L+n) time; O(n) space | AC | 0.015 s | 192 KB | 11303319 |
| [1910_implementation.go](1910_implementation.go) | Go 1.14 x64 | implementation | O(L+n) time; O(n+B) space | AC | 0.031 s | 1084 KB | 11333015 |
| [1910_implementation.java](1910_implementation.java) | Java 1.8 | implementation | O(L+n) time; O(n+B) space | AC | 0.156 s | 2372 KB | 11303327 |
| [1910_implementation.py](1910_implementation.py) | Python 3.12 x64 | implementation | O(L+n) time; O(L+n) space | AC | 0.062 s | 452 KB | 11303331 |
| [1910_implementation.rs](1910_implementation.rs) | Rust 1.75 x64 | implementation | O(L+n) time; O(L+n) space | AC | 0.031 s | 236 KB | 11303334 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1910_implementation_optimized.cpp](1910_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(L+n) time; O(1) space | AC | 0.015 s | 128 KB | 11303648 |
| [1910_implementation_optimized.java](1910_implementation_optimized.java) | Java 1.8 | implementation | O(L+n) time; O(1) space | AC | 0.093 s | 324 KB | 11335180 |
| [1910_implementation_optimized.py](1910_implementation_optimized.py) \* | PyPy 3.10 x64 | implementation | O(L+n) time; O(L+n) space | AC | 0.140 s | 240 KB | 11324269 |
| [1910_implementation_optimized.rs](1910_implementation_optimized.rs) \* | Rust 1.75 x64 | implementation | O(L+n) time; O(L) space | AC | 0.046 s | 152 KB | 11334938 |

\* Accepted；尚未达到 [RATING_CRITERIA.md](../../RATING_CRITERIA.md) 中的排名目标，可继续优化。
