# 1617. 按直径配齐车轮

[Timus 1617](https://acm.timus.ru/problem.aspx?space=1&num=1617) · 难度 65 · implementation

原题作者 Vladimir Yakovlev，出自 2008 年 3 月 29 日第十二届乌拉尔竞技编程锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

**当前源码验证。** 下方当前解法表已将修改后的文件与源码验证通过的Accepted提交关联。此前关于待提交或历史表项的审查记录描述重新提交前的阶段；其中等待Accepted的说明已由本次验证取代。每行的时间和内存均来自该行列出的同一次提交。独立简单版本为便于理解而保留，不作为优化目标。

## 任务

车库里有 n 个轮对（1 ≤ n ≤ 150），每个的直径是 600 到 700 毫米之间的整数。
一节电车车厢需要四个直径相同的轮对。最多能装备多少节车厢？

时间限制：0.5 秒。内存限制：64 MB。

## 输入

第一行是 n，随后 n 行各给出一个直径。

## 输出

车厢数。

## 评测方式

仓库测试精确比较输出记号，记号之间的空白分隔不影响结果。

## 样例

### 样例 1

输入：

```
12
600
700
600
650
700
600
650
700
600
700
650
650
```

输出：

```
3
```

## 解法

统计每种直径的轮对数。有 c 对的直径能装备 ⌊c / 4⌋ 节车厢，不同直径互不影响，
所以答案是对所有直径求和。`O(n)`。

易错点：

- 不同直径剩下的轮对不能拼在一起（测试 04）；
- 同一尺寸的八对能装备两节车厢，而不是一节（测试 03）。

## 优化解法

`1617_implementation_optimized.py`统计600..700的101个频次并求floor(frequency/4)之和。读取n后所有剩余二进制词元；有效输入恰有n个直径。词元列表保留输入，空间O(I+101)，I为文本长度，并非常数空间流式读取；算术O(n+101)。os.write先把短答案直接写入fd1，再os._exit(0)。这绕过Python缓冲stdout，因此没有Python输出缓冲需要刷新；随后独立评测进程跳过解释器清理。不改变分组算法，也不保证可移植速度收益。教学Counter版保留。

`1617_implementation_optimized.java`以每直径一个byte存模四余数，到四就计车并清零。输入间余数0..3，有符号byte安全，无需最终遍历求和。输出前已读完所有n个数，故可安全复用256字节输入数组而不覆盖仍需数据。通用整数写出器预留12字节，只反转新写数字，long绝对值也处理最小有符号int。实际答案仅0..37。分组占101字节，加固定I/O存储；算术O(n)，文本处理O(I)。

两个当前优化源仅新增英文解释注释，可执行语句未改；最终精确字节仍待新Accepted凭证。表中不变配对属于此前无这些注释的文件，不能作为新字节证据：Python3.12 #11327789，0.062秒/660KB；Java1.8 #11327764，0.078秒/368KB。2026-11-20归档时间/内存排名为Python1/104、90/104，Java1/221、6/221。两次旧运行因内存低于1024KB按统一时间规则通过；不存在两项第一的单独目标，这两行当前也无星号。

更早不同优化运行仍保留自身历史配对：Python #11325072，0.125秒/244KB；Java #11303764，0.109秒/336KB。教学Python #11288343为0.093秒/368KB，教学Java #11288344为0.140秒/1680KB。各值属于不同提交，不能混合或赋给注释修订。教学源和表中元数据不变。

## 各语言说明

教学C++/Go/Java使用701个整数计数器，以直径0..700直接索引而非101个偏移槽。固定域数值空间O(701)，初始化/最终求和在n输入外另需O(701)。教学Python使用U≤min(n,101)键的Counter，保留所有输入词元及n词元临时切片，空间O(I+U)。教学Rust保留全文String和701个usize计数器，O(I+701)。Scanner、缓冲与运行时对象开销独立于分组状态。优化Python虽仅101频次仍保留split输入，O(I+101)；优化Java有101个byte余数及共享256字节I/O数组。最大答案floor(150/4)=37。

所有语言采用统一[排名规则](../../RATING_CRITERIA.md)：适用指标前10或前15%，含小样本参考及一刻度容差；内存严格低于1024KB仅比较时间。教学C++、Go、Rust已符合。Java/Python优化的旧Accepted达到数值阈值，但注释修订需新的精确字节Accepted才能恢复源文件确认覆盖。教学版本为正确与清晰保留。2026年11月18日归档组注释不产生新名次；现行规则将自身低于0.015秒归到该值，对手低于0.015秒则排除。不以改善30%单独准入。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1617_implementation.cpp](1617_implementation.cpp) | G++ 13.2 x64 | implementation | O(n) | AC | 0.015 s | 128 KB | 11288341 |
| [1617_implementation.go](1617_implementation.go) | Go 1.14 x64 | implementation | O(n) | AC | 0.015 s | 1092 KB | 11288342 |
| [1617_implementation.java](1617_implementation.java) | Java 1.8 | implementation | O(n) | AC | 0.140 s | 1680 KB | 11288344 |
| [1617_implementation.py](1617_implementation.py) | Python 3.12 x64 | implementation | O(n) | AC | 0.093 s | 368 KB | 11288343 |
| [1617_implementation.rs](1617_implementation.rs) | Rust 1.75 x64 | implementation | O(n) | AC | 0.015 s | 240 KB | 11303771 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1617_implementation_optimized.java](1617_implementation_optimized.java) | Java 1.8 | implementation | O(N) time; 101 byte remainders | AC | 0.078 s | 336 KB | 11333996 |
| [1617_implementation_optimized.py](1617_implementation_optimized.py) | Python 3.12 x64 | implementation | O(N+101) time; O(I+101) storage | AC | 0.062 s | 724 KB | 11333475 |
