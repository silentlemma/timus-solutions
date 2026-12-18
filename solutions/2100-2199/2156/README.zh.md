# 2156. 把圆周上的差值分成相等的两半

[Timus 2156](https://acm.timus.ru/problem.aspx?space=1&num=2156) · 难度 656 · math, constructive

原题作者 Semyon Trifochkin，出自 2020 年乌拉尔团队程序设计竞赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

n 位有趣度为 a₁ … aₙ 的朋友围坐在圆桌旁，邻座 i 与 i + 1（最后一对为 n 与 1）之间谈话的有趣度为 |aᵢ − aᵢ₊₁|。把 n 段谈话分成两个非空集合，使总有趣度相等，或者输出 NO。任何合法划分都可接受。时间限制 1 秒，内存限制 256 MB。

## 输入

两行：整数 n，3≤n≤100000；第二行 n 个整数 a₁…aₙ，1≤aᵢ≤10⁹，按圆周顺序。边 i 连接 i 与 i+1，边 n 闭合到1。

## 输出

第1行 YES，第2行第一组大小，第3行其从1起边号，第4行第二组大小，第5行其边号。每条边恰好一次，两组非空。组内顺序任意，不要求连续圆弧。若不可能，原题允许单独 NO；下方证明合法输入永远不需要。

## 评测方式

本地 checker 按空白分词，要求大小写精确 YES、两个正数大小及完整整数列表，无额外输出；合并编号恰好1…n，无重复遗漏。计算真正绝对圆周差，整数和精确相等。还要求存储/参考首 token 为 YES，但不比较具体划分，因此参考需要独立验证。另一顺序、分组、交换组均可。token 比原题五行布局宽松。

## 样例

### 样例 1

输入：

```
3
4 8 15
```

输出：

```
YES
2
1 2
1
3
```

## 解法

答案总是 YES。沿圆桌绕一圈，有符号差值 aᵢ − aᵢ₊₁ 之和为 0。所以数值下降（aᵢ > aᵢ₊₁）的谈话与数值上升的谈话总有趣度相同，而相等邻座之间的谈话有趣度为 0，可以放到任一边。

若数值不全相等，则至少有一次下降和一次上升，两个集合都非空。若全部相等，每段谈话的有趣度都是 0，一段对其余 n − 1 段即可。工作量 O(n)。

I 是输入字节，J 是输出字节。完整时间 O(I+J+n)；本题边号最多六位，规范输入输出下通常写 O(n)。基础版本存 n 值及索引组，O(n)字。C++/Java 还积累完整输出，峰值 O(n+J)；Python/Rust 保留完整输入及输出临时量，O(I+n+J)；Go 流式输出，O(n) 加固定缓冲和临时数字。输出字符串不能忽略。

自制样例值4,8,15，边1、2权4、7，边3权11，存储划分有效，程序可交换组。非恒定圆周一定有严格升降；无降则闭环所有不等式强迫全相等。因此无下降特例即全等，一边对其余 n−1 合法，不需子集和。每权≤999999999，总和≤99999999900000，求和 checker 需64位，流式程序只比较有界值。

## 优化解法

优化版保存首值和前值，标记严格下降边，闭合时与首值比较。相等边归另一组；全等时第一组取边1，基础版可取末边，同样合法。两次扫描标记输出两组，无输入值数组或完整索引列表。

C++ 实际 bitset<100000> 不随当前 n 改变，加两个4096字节 fread/fwrite 缓冲及16数字暂存：O(MAX_FRIENDS)位加固定缓冲，MAX_FRIENDS=100000，不是动态 n 位。Go []bool 长 n、输入输出各32768字节；Java boolean[n]、两32768字节流及十位暂存。Rust Vec<bool> 是普通布尔字节，不是位压缩，并用缓冲锁定流。Python bytearray(n)，读16384字节块、保留未完成数字，输出每批1024索引字符串；split 列表和输出批也计峰值。有界数字使残留及批大小有界。这四版 O(n)字节加固定缓冲；输出时间仍含 J。

当前 Java 配对：基础#11321928 0.171秒/8996KB，优化#11317394 0.156秒/656KB。删除未标历史的0.140秒/9008KB比较，因非当前基础。所有表中 ID/时间/内存配对不变，包括 C++优化#11326979 0.015秒/136KB。观察不保证跨环境加速。五基础全部保留。

## 各语言说明

五家族统一[标准](../../RATING_CRITERIA.md)：普通前10或前15%，并列共享、百分比上取整。精确编译器1–10个合格他人提交以第一/第二/第三参考替代名次，15%容差且时间至少一显示tick。我们内存<1024KB忽略，否则两项。选组前排除本作者及他人<0.015秒，仅给我们更快时间下限。无30%收益或无对手准入。

C++优化136KB时间1/33通过；基础2652KB时间23/33、内存27/33失败。Go精确1.14一个对手#10539151 0.078秒/8608KB，上限0.093秒/9899.20KB，优化0.031秒/1068KB两项通过，基础0.109秒/8676KB时间失败。Java精确1.8五个，第三#10538536 0.187秒/6040KB，上限0.21505秒/6946.00KB；基础0.171秒/8996KB内存失败，优化656KB仅比时间通过。Python精确CPython3.12五个（现代家族另有六PyPy），第三#11140422 0.187秒/22260KB，上限0.21505秒/25599.00KB；基础0.156秒/21304KB及优化0.125秒/1164KB两项通过，基础已覆盖。Rust无当前1.75他人提交，两旧1.45构成明确普通排名后备；基础时间/内存3/3、优化1/3均前10通过，优化304KB免比内存。这是非空同家族后备，不是无对手人工批准。不改星号或定性记录。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|----|----|----|-----|------|----|----|---|
| [2156_math_constructive.cpp](2156_math_constructive.cpp) | G++ 13.2 x64 | math, constructive | O(I+J+n) | AC | 0.093 s | 2652 KB | 11321927 |
| [2156_math_constructive.go](2156_math_constructive.go) | Go 1.14 x64 | math, constructive | O(I+J+n) | AC | 0.109 s | 8676 KB | 11322054 |
| [2156_math_constructive.java](2156_math_constructive.java) | Java 1.8 | math, constructive | O(I+J+n) | AC | 0.171 s | 8996 KB | 11321928 |
| [2156_math_constructive.py](2156_math_constructive.py) | Python 3.12 x64 | math, constructive | O(I+J+n) | AC | 0.156 s | 21304 KB | 11321930 |
| [2156_math_constructive.rs](2156_math_constructive.rs) | Rust 1.75 x64 | math, constructive | O(I+J+n) | AC | 0.078 s | 8860 KB | 11321931 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|----|----|----|-----|------|----|----|---|
| [2156_math_constructive_optimized.cpp](2156_math_constructive_optimized.cpp) | G++ 13.2 x64 | math, constructive | O(I+J+n) | AC | 0.015 s | 136 KB | 11326979 |
| [2156_math_constructive_optimized.go](2156_math_constructive_optimized.go) | Go 1.14 x64 | math, constructive | O(I+J+n) | AC | 0.031 s | 1068 KB | 11317380 |
| [2156_math_constructive_optimized.py](2156_math_constructive_optimized.py) | Python 3.12 x64 | math, constructive | O(I+J+n) | AC | 0.125 s | 1164 KB | 11317384 |
| [2156_math_constructive_optimized.rs](2156_math_constructive_optimized.rs) | Rust 1.75 x64 | math, constructive | O(I+J+n) | AC | 0.046 s | 304 KB | 11317388 |
| [2156_math_constructive_optimized.java](2156_math_constructive_optimized.java) | Java 1.8 | math, constructive | O(I+J+n) | AC | 0.156 s | 656 KB | 11317394 |
