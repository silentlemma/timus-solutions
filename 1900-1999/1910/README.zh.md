# 1910. 和最大的连续三项

[Timus 1910](https://acm.timus.ru/problem.aspx?space=1&num=1910) · difficulty 34 · implementation

原题作者 Denis Dublennykh，比赛 NEERC 2012, Eastern subregional contest。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

**当前源码验证。** 下方当前解法表已将修改后的文件与源码验证通过的Accepted提交关联。此前关于待提交或历史表项的审查记录描述重新提交前的阶段；其中等待Accepted的说明已由本次验证取代。每行的时间和内存均来自该行列出的同一次提交。独立简单版本为便于理解而保留，不作为优化目标。

## 任务

给定正数序列，找出和最大的连续三个元素。输出该和以及中间元素从一开始
的下标。保证取得最大和的三元组唯一。时间限制 1 秒，内存限制 64 MB。

## 输入

先给整数 n，3≤n≤1000，再给 n 个整数 aᵢ，1≤aᵢ≤10⁶。
空格或换行均可作为分隔符。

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

精确源代码 Java 1.8 Accepted #11327450：0.078 s / 356 KB。2026-11-20 保存的编译器组比较：时间 1/532、内存 2/532。低于 1024 KB 时严格收录只看时间：前十或前 15%，相同指标共享名次，百分比名额向上取整。此 Java 无星号，因为它已通过统一的仅时间标准；不存在独立的第一名目标。此前记录的优化运行 #11303787 为 0.125 s / 380 KB，是独立历史指标对，并非本源代码的当前测量。Java 教学源码保持不变。

- `1910_implementation_optimized.java`: 0.078 s / 356 KB; 保留教学基础版 `1910_implementation.java`: 0.156 s / 2372 KB.

优化的 C++ 解法不保存各节：它用 `scanf` 逐个读入，只记住当前一节之前的两节，三节
之和只需要这些：128 KB，而不是 192 KB，时间不变。

### 新的已通过版本

以下版本使用统一的[排名标准](../../RATING_CRITERIA.md)，并具有精确源码的 Accepted 证据。此前的性能讨论记录历史提交及快照，不构成另一套现行准入规则。有意义的简单版本及此前不同的实现均保留。

`1910_implementation_optimized.rs`. C 入口直接调用求解函数，返回前刷新 Rust 输出；保留普通入口的原实现。

Accepted #11328940 (Rust 1.75 x64): **0.015 s / 136 KB**. 历史对照: `1910_implementation.rs` (Rust 1.75 x64) — 0.031 s / 236 KB (#11303334).

## 各语言说明

五份基础版都保存整个数组。C++ 空间 O(n)，Go/Java 为 O(n+B)，B 是最长数字记号/扫描缓冲。Python 保存完整记号和整数列表，Rust 保存 String 和解析向量：总 O(L+n)，L 为输入字节数。含读取时间 O(L+n)，三元组扫描 O(n)。严格增大才更新；唯一最大保证无并列歧义。n=3 时位置必为 2；和最多 3000000，适合各源码整数类型。

快速 C++/Java 仅存前两值，总工作空间 O(1)，输入输出缓冲固定。Java 以 1024 字节读取，数字可跨边界；两个答案适合固定输出及十位数字数组。快速 Rust 也只滚动两值，但 read_to_end 保存全部 L 字节，总空间 O(L)，并非 O(1)。C 入口调用求解并明确刷新 Rust 输出；64 字节足够和及位置。快速 Python 的 map 转换虽懒惰，read().split() 已物化全部记号，总空间 O(L+n)，从描述符 0 读取，无提前退出。所有版本时间 O(L+n)。

简单 Go 改为字符串及 strconv.Atoi 明确十进制；整数 fmt.Fscan 会把前导零认作八进制。保留数组、三元组算法及注释。表中 #11303324 为历史 Accepted 配对，不是修订的测量；新字节须新 Accepted。其余八份源码及所有编译器/编号/时间/内存配对未改。六条基础档案绑定为下载的 Accepted 源码，Java/PyPy/Rust 替代版是精确收据。

自编样例的和为 13,19,21,26,18，故输出 26 及中间位置 5。独立测试用前缀和评价每个长度三段，另验证唯一性和下标；目标运行包括真正 PyPy。

[统一标准](../../RATING_CRITERIA.md) 为前十/前15%，精确编译器1–10对手则选参考并给评测时钟步容差。先排除其他作者低于0.015秒；本方严格不足1024KB只比时间。无30%豁免或另设第一名。C++ 排除606低时间后391当前对手，两版时间1/392通过。Java531条，快速1/532且356KB通过；基础时间345/532、内存261/532未过，保留教学。Python149当前记录（118CPython3.12、31PyPy3.10），基础1/150过，PyPy145/150既非前十也非前15%（限23）。240KB内存第一不能弥补仅时间标准，故保留其星号。.140秒/240KB对基础.062秒/452KB是内存换时间，不是加速。

Go七条精确1.14选第三#10948526 .015秒/1200KB，限.031秒及1380KB；历史.015秒/1108KB两项过，新字节仍待Accepted。Rust两条精确1.75选第二#10632945 .015秒/240KB，时间限.031；基础.031秒/236KB与快速.015秒/136KB仅比时间都过。描述性小组名次不替代参考测试。这些为保存组，并非实时排名。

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
| [1910_implementation_optimized.java](1910_implementation_optimized.java) | Java 1.8 | implementation | O(L+n) time; O(1) space | AC | 0.078 s | 356 KB | 11327450 |
| [1910_implementation_optimized.py](1910_implementation_optimized.py) \* | PyPy 3.10 x64 | implementation | O(L+n) time; O(L+n) space | AC | 0.140 s | 240 KB | 11324269 |
| [1910_implementation_optimized.rs](1910_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(L+n) time; O(L) space | AC | 0.015 s | 136 KB | 11328940 |

\* Accepted；尚未达到 [RATING_CRITERIA.md](../../RATING_CRITERIA.md) 中的排名目标，可继续优化。
