# 1654. 消去相邻相同字符对

[Timus 1654](https://acm.timus.ru/problem.aspx?space=1&num=1654) · 难度 60 · implementation

原题作者 Vladimir Yakovlev（创意来自 Alexander Klepinin），出自 NEERC 2008 东部分区四分之一决赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

一段没有相邻相同字母的文本被加密：多次在任意位置插入一对相同的字母。删去所有插入的字母对，输出原文。

时间限制：1秒。内存限制：64MB。

## 输入

一行，不超过 200000 个小写拉丁字母。

## 输出

还原后的文本（可能为空）。

## 样例

### 样例 1

输入：

```
abccbadde
```

输出：

```
e
```

## 解法

删去一对相邻相同字母，就像在每个字母都是自身逆元的群里约去 x · x = 1，这样的约化无论按什么顺序进行，
最后得到的文本都相同。原文没有相邻相同的字母，所以它正是这个约化形式。

用栈一遍即可求出：与栈顶相同的字母将其约去，其他字母入栈。`O(n)`。

易错点：

- 删除字母对可能让新的相同字母相邻（`abba` 会整体消失，测试 04），所以不用栈、只从左到右扫一遍是不够的；
- 三个相同字母剩下一个（测试 06）；
- 答案可能是空行（测试 02、04）。

各实现通过小输入的全部相邻对删除顺序及构造的最大规模输入独立验证。这是本地正确性检查，不是新评测指标。

栈不变量给出基本的唯一性证明：每个前缀处理后栈不可约，且能由该前缀合法删对得到。读取xx不改变任意已约栈：若顶为x，先弹出再恢复；否则先压x再弹出。因此任意位置插入或删除xx均不改最终栈，原不可约词必为该唯一结果。每字母一次压/弹，动态版时间O(n+1)、最坏辅助空间O(n)，不是常数。若最大中间约化前缀长为h，逻辑栈存活字母至多h，即使最终为空；已分配容量可能更大，固定缓冲及保留输入见下。

## 评测方式

仓库使用`judging: tokens`：精确的小写还原词，空结果为零词元。忽略空白布局，故本地空结果可为空文件或空行。错误大小写/字母、额外词元或本应为空却有非空词元均失败。不能随意删除不相邻相同字母。独立基准枚举每次可删的相邻同字母对并收集不可约结果，不复用栈算法。仓库自制样例在01；09的消去对跨4096字节块边界。gen4为种子4、模式1，即短基础串加平衡插入块。本种子确有长度3、5、3的奇数游程及交替后缀，故原注释也正确；模式1不对所有种子保证该形状。

## 优化解法

C++以4096字节块读入静态200000字节char栈；合计204096元素字节，不含标量/对齐/stdio，小输入也预留。fwrite输出有效前缀，换行另写。Java为200000字节栈加1024输入，共201024元素字节，不含对象头/运行时缓冲；分配固定数组也初始化MAX_LENGTH元素。写前缀、换行并flush。无完整输入串，但显式空间O(MAX_LENGTH)，不是O(1)；Java时间含O(MAX_LENGTH+n)初始化/处理。

Rust预留MAX_LENGTH+2容量字节向量，完整读入并原地压缩，写位置不超过读位置，再truncate、追加换行并write_all。不另建栈，除O(MAX_LENGTH)预留输入/输出缓冲外仅O(1)标量，但不是流式输入。Python以4096字节块读入动态bytearray栈，直接写栈和换行；不保留完整输入或解码输出串，仍需O(h+4096)、最坏O(n+4096)空间。替代版过滤非小写字节以跳过行尾；合法输入仍是单行小写字母。

Accepted对，教学→优化：C++ #11288568（0.031秒/988KB）→#11303631（0.015秒/284KB）；Java #11288573（0.093秒/3828KB）→#11303632（0.078秒/660KB）；Python #11288572（0.109秒/1424KB）→#11303769（0.093秒/820KB）；Rust #11288574（0.015秒/936KB）→#11303633（0.015秒/396KB）。前三者显示时间下降，Rust相同。这是成对评测测量，不是控制实验的内在提速证明，不组合不同运行最好指标。

## 各语言说明

教学C++保留两条动态字符串；Go保留输入串、按输入长度预留的byte切片，并为fmt.Println把最终栈转字符串。Java有输入String、toCharArray副本和字符StringBuilder栈。Python保留输入字节、bytearray及解码输出串；Rust有输入String及独立Vec<u8>，后者被String::from_utf8消费，无需再复制一个输出栈。最坏动态空间均O(n)。有实质区别的紧凑版和教学版并存。

当前缓存按统一[排名规则](../../RATING_CRITERIA.md)确认每族覆盖：严格低于1024KB只比时间，达到或超过则两项；精确编译器小样本参考/刻度规则仍适用，无第一名或相对提升要求。紧凑C++达标，简单版为清晰正确保留；其他基础版及四替代版均达标，无需相同快速副本。九份源码、注释及Accepted/编译器/时间/内存对不变。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1654_implementation.cpp](1654_implementation.cpp) | G++ 13.2 x64 | implementation | O(n+1) time; O(n) worst-case auxiliary storage | AC | 0.031 s | 988 KB | 11288568 |
| [1654_implementation.go](1654_implementation.go) | Go 1.14 x64 | implementation | O(n+1) time; O(n) worst-case auxiliary storage | AC | 0.015 s | 3072 KB | 11288569 |
| [1654_implementation.java](1654_implementation.java) | Java 1.8 | implementation | O(n+1) time; O(n) worst-case auxiliary storage | AC | 0.093 s | 3828 KB | 11288573 |
| [1654_implementation.py](1654_implementation.py) | Python 3.12 x64 | implementation | O(n+1) time; O(n) worst-case auxiliary storage | AC | 0.109 s | 1424 KB | 11288572 |
| [1654_implementation.rs](1654_implementation.rs) | Rust 1.75 x64 | implementation | O(n+1) time; O(n) worst-case auxiliary storage | AC | 0.015 s | 936 KB | 11288574 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1654_implementation_optimized.cpp](1654_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(n+1) time; O(MAX_LENGTH+4096) reserved bytes | AC | 0.015 s | 284 KB | 11303631 |
| [1654_implementation_optimized.java](1654_implementation_optimized.java) | Java 1.8 | implementation | O(n+MAX_LENGTH) time; O(MAX_LENGTH+1024) byte arrays | AC | 0.078 s | 660 KB | 11303632 |
| [1654_implementation_optimized.py](1654_implementation_optimized.py) | Python 3.12 x64 | implementation | O(n+1) time; O(h+4096) stack/chunk bytes, h<=n | AC | 0.093 s | 820 KB | 11303769 |
| [1654_implementation_optimized.rs](1654_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(n+1) processing; O(MAX_LENGTH) reserved buffer, O(1) extra state | AC | 0.015 s | 396 KB | 11303633 |
