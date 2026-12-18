# 1313. 按对角线顺序输出像素

[Timus 1313](https://acm.timus.ru/problem.aspx?space=1&num=1313) · 难度 34 · implementation

原题创意来自 Stanislav Vasiliev，由 Stanislav Vasiliev 和 Alexander Klepinin 准备，出自 2004 年 3 月 11–16 日在叶卡捷琳堡举行的第八届乌拉尔大学生团体程序设计锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

给定一幅 N × N 的图像（1 ≤ N ≤ 100），按对角线输出它的像素：从左上角开始，一条对角线接一条对角线，每条从
左下端到右上端。顺序见样例。

时间限制：0.5 秒。内存限制：64 MB。

## 输入

整数 N，1 ≤ N ≤ 100，然后 N 行，每行 N 个 1 到 100 的整数。

## 输出

按对角线顺序排列的 N² 个数，以空白分隔。实现选择输出在一行中。

## 评测方式

按词元比较（`tests/tests.json` 的 `judging: tokens`）：恰好 N² 个按要求排序的
像素值；比较时忽略词元间及两端空白。单行只是选用的排版，不是额外的通过条件。

## 样例

### 样例 1

输入：

```
3
5 11 17
23 29 31
37 41 43
```

输出：

```
5 23 11 37 29 17 41 31 43
```

## 解法

第 s 条对角线由行号与列号之和为 s 的格子组成，s 从 0 到 2N − 2。从最低的格子往上走，就是让行号 i 从
min(s, N − 1) 递减到 max(0, s − N + 1)，列号为 s − i。`O(N²)`。

所有版本都保存矩阵或其词元引用，并非常量空间流式遍历。令 I 为输入字节，
T 为保留的像素词元字节，Z 为输出字节，H 为最长输入行，B 为有界缓冲区。
C++ 用 `O(N²+B)` 并流式输出；简单 Go 用 `O(N²+T+Z+B)`，Java 用
`O(N²+T+Z+H+B)`。简单 Python 保存 split 后的词元、引用矩阵及拼接答案；原始 read 缓冲区在 split 后释放。
两个 Rust 版本还保留完整的输入 String。峰值空间 `O(I+N²+Z+B)` 也计入 Python
在 read/split 阶段的临时分配。优化 Go 保存全部输入、fields 和输出，也是
`O(I+N²+Z+B)`。优化 Java 用 `O(N²+B)`，包括字节矩阵及固定缓冲区。
优化Python占O(I+N²+Z+B)，含read/split及压缩时的瞬时峰值，此后保留字节矩阵、有界颜色表、对角线文本及最终Unicode答案。通常颜色数字宽度有界时均为 `O(N²)`；含输入输出字节处理的时间
为 `O(I+N²+Z)`。

注意事项：

- 右下半部分的对角线较短，并且到不了第 0 行，所以下界是 max(0, s − N + 1)（测试 04）；
- N = 1 时只有一个像素（测试 02）。

## 优化解法

优化 Java 用手工数字解析和扁平 byte 矩阵替代 `StringTokenizer` 与 String 矩阵，并把数字写入 1 KB 输出缓冲区。 对角线遍历不变。

优化Python把像素数值压入bytearray，在构造答案前释放输入词元。向右上移动时下标减少N-1，C层字节切片收集一条对角线，局部列表推导选择缓存的Unicode颜色文本。Unicode join先拼接各对角线，再形成完整单行答案，避免大规模bytes join为每个像素建立缓冲描述符。临时颜色引用占O(N)，对角线文本及最终答案占O(Z)。N=1单独处理。 全文只读取与分割一次，通过map(int, ...)压入数值，生成颜色文本前删除词元列表。

Go优化版。 基础版已用 Scanner、像素字符串及 strings.Join，并未使用 fmt。 新版用 ioutil.ReadAll/bytes.Fields 读入全部输入， 仅解析 N，通过扁平像素词元切片索引并把词元字节追加到单个输出缓冲区。 像素不转为数值，遍历不变。

Rust优化版。 仅 N 从通用字符串解析改为 parse_integer::<usize>；合法 N 为正数。 两个版本的像素仍为借用 &str，保留 整份输入 String、嵌套引用矩阵、输出引用向量和 join。 通用解析器的负数分支 在本题中不使用。

## 各语言说明

- 所有版本均把 N 解析为整数。 简单 Go、Java、Python、两个 Rust 及优化 Go 仅将像素按文本保留；C++ 和优化 Java/Python 把像素解析为数值。

成对 Rust 提交中，优化版记录的时间少一个显示刻度且内存略低。仅有一个有界维度的转换发生变化，因此这些观察无法分离该转换的影响，也不能证明可重复的普遍加速。

应用统一时间下限后的表内成对比较：Java: 比较时间相同且记录内存更低; Python: 比较时间相同且记录内存更低; Go: 记录时间和内存均更低。这些观察支持保留的角色；专用解析与输出增加实现细节，单次运行不能证明可重复的因果加速。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1313_implementation.cpp](1313_implementation.cpp) | G++ 13.2 x64 | implementation | O(N^2) | AC | 0.015 s | 244 KB | 11284904 |
| [1313_implementation.go](1313_implementation.go) | Go 1.14 x64 | implementation | O(N^2) | AC | 0.046 s | 1352 KB | 11303290 |
| [1313_implementation.java](1313_implementation.java) | Java 1.8 | implementation | O(N^2) | AC | 0.078 s | 1176 KB | 11284908 |
| [1313_implementation.py](1313_implementation.py) | Python 3.12 x64 | implementation | O(N^2) | AC | 0.046 s | 1744 KB | 11339743 |
| [1313_implementation.rs](1313_implementation.rs) | Rust 1.75 x64 | implementation | O(N^2) | AC | 0.031 s | 588 KB | 11284910 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1313_implementation_optimized.java](1313_implementation_optimized.java) | Java 1.8 | implementation | O(N^2) | AC | 0.078 s | 412 KB | 11335406 |
| [1313_implementation_optimized.py](1313_implementation_optimized.py) | Python 3.12 x64 | implementation | O(N^2) | AC | 0.046 s | 928 KB | 11339774 |
| [1313_implementation_optimized.go](1313_implementation_optimized.go) | Go 1.14 x64 | implementation | O(N^2) | AC | 0.001 s | 1248 KB | 11328649 |
| [1313_implementation_optimized.rs](1313_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(N^2) | AC | 0.015 s | 580 KB | 11328537 |
