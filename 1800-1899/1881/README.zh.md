# 1881. 冗长的题面

[Timus 1881](https://acm.timus.ru/problem.aspx?space=1&num=1881) · 难度 62 · simulation

原题作者 Fedor Fominykh，出自 2011 年乌拉尔地区团队程序设计竞赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

每页有 h 行，每行 w 个字符。同一行的单词之间用一个空格分隔，放不进当前行的单词另起一行；单词从不拆分。n 个单词的文本占多少页？

时间限制：0.5 秒。内存限制：64 MB。第一行是三个整数 h、w、n；随后 n 行各一个单词。

## 输入

h、w 和 n（1 ≤ h, w ≤ 100，1 ≤ n ≤ 10 000），然后是 n 个单词，每行一个，长度都不超过 w；总长度不超过 10 000。
单词非空，且仅由大写或小写英文字母以及标点符号 `.,!?` 组成。

## 输出

页数。

## 检查

清单采用 tokens。执行器逐字比较按空白分隔的 token 序列：应有一个页数 token，首尾空白允许，多余 token 或其他写法拒绝。独立检查实际拼出排版行，再按每页最多 h 行分组并数页。

## 样例

### 样例 1

输入：

```
2 7 5
Read
it
then
write
code!
```

输出：

```
2
```

## 解法

按原顺序处理单词。如果整个词连同必要的一个分隔空格能放入当前行，就追加；否则用它新起一行。词非空且长度不超过 w，故总能放入新行。占用宽度初值 −1 消除行首空格；紧凑 Rust 显式判断 `used == 0`。页数为 ceil(lines/h)，没有空的末页。

这直接实现题意的换行规则。对固定词序也最少用行：每行结束时，贪心已放下的词不少于任何使用相同行数的合法排版。提前换行不能使剩余词更早开始。候选长度恰等于 w 仍能放下，只有严格超过才换行。

定义 B 为输入字节数，L 为单词总长度，M 为最长输入行长度。各版本 O(B) 扫描字符，O(n) 次更新排版。每词非空且最多100个 ASCII 字符，因此 O(n) 描述有界词长下的工作；O(B) 还包含读取及标题空白。

基础 C++、Go 仅保留当前词和固定库缓冲，活动辅助空间 O(w + 1)；若考虑异常长的标题 token，保守上界 O(M + 1)。基础 Java 拼接全文到 StringBuilder 并对副本分词；Python 读取并拆分全文；Rust 保留完整 String。这三者空间 O(B)，换行状态本身才是常量。

我们的例子排成 Read it / then / write / code! 四行，每页两行，所以两页。Read it 恰好占满宽度7，then 和 write 不能同行。大小写与标点均按字符计长度。

独立检查拼出真实行和页列表，覆盖小长度序列穷举、随机词、最大词数及总长度、缓冲边界、CRLF、末尾 EOF。预期答案不复制源码的占用宽度递推。

## 优化解法

C++ 用 getchar 数词字符，不存单词字符串；时间 O(B)，辅助状态 O(1)，包括固定库缓冲。精确 Accepted #11303646 是0.031s/128KB，基础 #11291031 是0.015s/404KB。紧凑版内存小，但记录时间更高，并非相同；这不是稳定速度结论。

Java 直接在1024字节输入数组数单词字节，支持跨块和词尾 EOF，不创建词 String 或全文。保留宽度/行数，并用固定1024字节输出缓冲与10字节数字缓冲写最多10000的答案。时间 O(B)，空间 O(1)。#11327457 为0.109s/356KB，基础 #11291035 为0.109s/1336KB。此前 #11303783 的0.125s/408KB 是独立历史对，不是当前源的测量。

Python 生成器逐行读取二进制输入，仅拆分当前行，时间 O(B)，空间 O(M)，并非固定块缓冲。通常单词行 M≤w，填充标题可更长。#11303784 为0.093s/488KB；基础 #11291034 为0.078s/656KB，记录内存少但时间高。

紧凑 Rust 将完整输入读入 `Vec<u8>`。`Input.word` 返回字节切片，只有前三字段转为 `u64`，后续字段是单词，取切片长度而非数值。`used == 0` 表示空行；一个有界整数答案在64字节栈缓冲格式化，再用 `stdout().lock().write_all` 写出。这是单词换行模拟，不是只有数字输入的数学递推。时间 O(B)，完整 Vec 仍占 O(B) 空间。#11328605 为0.015s/220KB，基础 #11291036 为0.031s/256KB。

## 语言说明

九个程序都保持词序，使用相同换行规则。ASCII 输入使所有语言的字节长度等于字符数。基础 Java 是 BufferedReader/StringBuilder/StringTokenizer，不是 Scanner。词长≤100、已用宽度≤100、行数/页数≤n≤10000，计数器和输出缓冲足够。可读与不同紧凑源均保留不变。

[统一标准](../../RATING_CRITERIA.md) 无单独第一名目标。严格低于1024KB只比时间，否则比两项。排除快于0.015s的对手；精确版本小组用至少一个显示时钟步长的参考比较，旧编译器回退需明确说明。

缓存 C++ 排除后170个当前对手：基础时间1/171通过，紧凑143/171失败，虽内存1/171仍保留星号。Go 仅一个精确对手 #9065627 为0.046s/1724KB，限值0.062s/1982.60KB；基础0.031s/1236KB两项均过。Java201个对手，时间21/202；紧凑356KB按15%上取整31通过，基础1336KB还需内存但43名失败，保留教学。Java 无星号正确。

Python 当前家族102个对手中77个精确 CPython。基础656KB时时间1/103通过；紧凑18/103超出前10及15%上取整16，星号保留。Rust 两个精确对手，第二 #10543794 为0.015s/508KB，允许0.031s，基础0.031s/256KB和紧凑0.015s/220KB均只比时间通过。以上是缓存，非新下载，所有测量对保持单次 Accepted 对应关系。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1881_simulation.cpp](1881_simulation.cpp) | G++ 13.2 x64 | simulation | O(B) time; O(w + 1), conservatively O(M + 1) space | AC | 0.015 s | 404 KB | 11291031 |
| [1881_simulation.go](1881_simulation.go) | Go 1.14 x64 | simulation | O(B) time; O(w + 1), conservatively O(M + 1) space | AC | 0.031 s | 1236 KB | 11291032 |
| [1881_simulation.java](1881_simulation.java) | Java 1.8 | simulation | O(B) time; O(B) space | AC | 0.109 s | 1336 KB | 11291035 |
| [1881_simulation.py](1881_simulation.py) | Python 3.12 x64 | simulation | O(B) time; O(B) space | AC | 0.078 s | 656 KB | 11291034 |
| [1881_simulation.rs](1881_simulation.rs) | Rust 1.75 x64 | simulation | O(B) time; O(B) space | AC | 0.031 s | 256 KB | 11291036 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1881_simulation_optimized.cpp](1881_simulation_optimized.cpp) \* | G++ 13.2 x64 | simulation | O(B) time; O(1) space | AC | 0.031 s | 128 KB | 11303646 |
| [1881_simulation_optimized.java](1881_simulation_optimized.java) | Java 1.8 | simulation | O(B) time; O(1) space | AC | 0.109 s | 356 KB | 11327457 |
| [1881_simulation_optimized.py](1881_simulation_optimized.py) \* | Python 3.12 x64 | simulation | O(B) time; O(M) space | AC | 0.093 s | 488 KB | 11303784 |
| [1881_simulation_optimized.rs](1881_simulation_optimized.rs) | Rust 1.75 x64 | simulation | O(B) time; O(B) space | AC | 0.015 s | 220 KB | 11328605 |

\* Accepted；尚未达到 [RATING_CRITERIA.md](../../RATING_CRITERIA.md) 中的排名目标，可继续优化。
