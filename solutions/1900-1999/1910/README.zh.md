# 1910. 和最大的连续三项

[Timus 1910](https://acm.timus.ru/problem.aspx?space=1&num=1910) · 难度 34 · implementation

原题作者 Denis Dublennykh，比赛 NEERC 2012, Eastern subregional contest。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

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

**Java。** Java 保留滑动三元组最大值。 只保存前两个值，读入新值后求和，严格变大时更新最优和及从一开始的中间位置。 题目保证最大值唯一，因此严格比较足够。 和至多 3000000，可用 int。 固定字节输入与直接数字输出避免 Scanner、字符串拼接和通用整数格式化，不保存整个序列。 时间 O(n)，辅助空间 O(1)。

优化的 C++ 解法不保存各节：它用 `scanf` 逐个读入，只记住当前一节之前的两节，三节 之和只需要这些.

优化 Java 版本保留三值滑动窗口单次扫描。 与保留的 Scanner 基础版不同，它使用 4 KB 补充缓冲中的局部位置直接解析数字，不保存输入序列。 正数和与下标直接写入 16 字节数组，一次输出；最多需七位和、三位下标及两个分隔符。

## 各语言说明

五种基础源码保存n个数：C++空间O(n)，Go/Java计词元读取缓冲B为O(n+B)，Python/Rust计I字节输入为O(I+n)。保留的C++/Java替代版仅滚动保存前两个值及固定缓冲，空间O(1)。Java使用4096字节输入缓冲及16字节答案数组。总时间O(I+n)。严格改进选出题目保证的唯一最大值；n=3时中间下标为2，三数和至多3000000，所有所用整数类型均可表示。

自编样例的和为 13,19,21,26,18，答案为 26、中间位置 5。 固定测试使用保存的 `.out` 答案；生成测试由 C++基础版 扫描所有相邻三元组，计算预期数对。 生成器确保最大值唯一，token 检查比较完整的和/位置数对。 清单不运行独立的前缀和参考程序；测试运行器检查目标程序，包括实际 PyPy。

基础 Go 对文本记号使用十进制 strconv.Atoi，不依赖 fmt.Fscan 的进制推断；保留数组和相邻三元组扫描。

易读基础实现已为 Python, Rust 提供满足标准且源代码已验证的语言族覆盖，因此这些语言族不需要额外快速文件。表格保留每个剩余实现自己的Accepted及成对测量。

应用统一时间下限后的表内成对比较：C++: 比较时间相同且记录内存更低; Java: 记录时间和内存均更低。这些观察支持保留的角色；专用解析与输出增加实现细节，单次运行不能证明可重复的因果加速。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1910_implementation.cpp](1910_implementation.cpp) | G++ 13.2 x64 | implementation | O(I+n) time; O(n) space | AC | 0.015 s | 192 KB | 11303319 |
| [1910_implementation.go](1910_implementation.go) | Go 1.14 x64 | implementation | O(I+n) time; O(n+B) space | AC | 0.031 s | 1084 KB | 11333015 |
| [1910_implementation.java](1910_implementation.java) | Java 1.8 | implementation | O(I+n) time; O(n+B) space | AC | 0.156 s | 2372 KB | 11303327 |
| [1910_implementation.py](1910_implementation.py) | Python 3.12 x64 | implementation | O(I+n) time; O(I+n) space | AC | 0.062 s | 452 KB | 11303331 |
| [1910_implementation.rs](1910_implementation.rs) | Rust 1.75 x64 | implementation | O(I+n) time; O(I+n) space | AC | 0.031 s | 236 KB | 11303334 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1910_implementation_optimized.cpp](1910_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(I+n) time; O(1) space | AC | 0.015 s | 128 KB | 11303648 |
| [1910_implementation_optimized.java](1910_implementation_optimized.java) | Java 1.8 | implementation | O(I+n) time; O(1) space | AC | 0.093 s | 324 KB | 11335180 |
