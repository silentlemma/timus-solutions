# 2182. 按盒子编号中 1 的个数繁殖的酒瓶

[Timus 2182](https://acm.timus.ru/problem.aspx?space=1&num=2182) · 难度 663 · dp, combinatorics

原题作者 Artyom Kutuzov，出自 2024 年乌拉尔团队程序设计竞赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

编号为 1 … 2ⁿ − 1 的酒瓶放进同编号的盒子。把一瓶酒放进盒子 k 会产生一瓶编号为 popcount(k)（k 的二进制中 1 的个数）的新酒瓶，除非它等于 k；新酒瓶放进它的盒子，同样继续产生。对 q 个盒子输出最终各有多少瓶。时间限制 1 秒，内存限制 256 MB。

## 输入

三行：整数 n（1≤n≤60），整数 q（1≤q≤100000），然后 q 个整数盒号 aᵢ∈[1,2ⁿ−1]，可重复。只有范围内盒子存在。

## 输出

一行输出 q 个计数，顺序与查询相同，单空格分隔。

## 评测方式

清单 exact：run_tests.py 对双方完整字符串 rstrip() 后比较。忽略末尾空白，但不规范化开头空白、内部空格/换行、前导零和额外数字。答案唯一。

## 样例

### 样例 1

输入：

```
2
3
3 2 1
```

输出：

```
1 2 3
```

## 解法

令 M=2ⁿ−1，L=min(60,M)。c(k)仅对存在的1≤k≤M定义，k>n时 C(n,k)=0。瓶到 j>1后生成 popcount(j)<j，链在1停止，盒1不生成。存在 k 有 c(k)=1+Σc(j)，只对存在的 j≠k、popcount(j)=k求和。

1≤k≤L时分离源盒原瓶与额外瓶：c(k)=1+C(n,k)−[k=1]+Σ(c(j)−1)，修正和仅对 k<j≤L、popcount(j)=k。L以上存在的盒只有一瓶；更精确地 n以上无额外瓶，因原编号至多 n个1。从 L下降填表，修正已完成。n=1仅盒1，n=2仅1,2,3，绝不能把4…60放入和。基础程序已限制 L，C(n,k)=0处理 k>n。

每条原瓶链（含原瓶）在固定盒最多放入一瓶，编号严格下降至1，因此1≤c(k)≤M<2⁶⁰，c(1)=M，有符号/无符号64位均足。连续二项式乘法中间量 k*C(n,k)≤60*C(60,30)=7095874893891685440<2⁶³，先乘后精确除，不用浮点。

I 输入字节，J 输出字节，基础保守完整时间 O(I+J+n²+L²)，有界64位/popcount视常数，n,L≤60，查询 O(q)。C++/Go/Java/Rust构造(n+1)²杨辉表及O(L)计数；Python用精确math.comb和临时匹配小标签列表，没有杨辉矩阵。基础峰值：C++ O(n²+L+J)，Go O(n²+L)加固定scanner/writer，Java/Rust O(I+n²+L+J)，Python O(I+L+q+J)加有界comb工作。完整输入、token、输出格式临时量计入。固定域准备有界不代表总空间对q常数。

自制n=2例查询3,2,1：原3产生2再1，原2产生1，原1停止，结果1,2,3，直接展示为何排除不存在的4。

## 优化解法

连续精确乘除求 C(n,k)，1≤k≤n初始化 d(k)=1+C(n,k)−[k=1]；下降 k>1时仅把 d(k)−1传到 d(popcount(k))。源原瓶已在二项式基数中，传全部会重复。n≤2ⁿ−1保证1…n存在，包括n=1；n以上一瓶。优化C++显式 last=min(n,2ⁿ−1)，此处等于n，其余四版直接用n。

缓存小计数十进制文本并流式输出。C++实际固定61计数、61×21字符及32768字节输入/输出缓冲；Go固定61数组、4096输入及缓冲输出；Rust固定61计数/字符串、锁定缓冲流。Java动态n+1计数/文本及字节流；Python n+1计数/文本，65536字节块带未完token，每批4096个缓存字符串引用；split与join临时量也计，标签最多19位使量有界。优化时间 O(I+J+n)，动态 O(n)加固定缓冲；C++/Go/Rust实际 MAX_BITS=60固定容量，无随q完整输入输出。五基础及有意义注释保留。

## 各语言说明

统一[标准](../../RATING_CRITERIA.md)：普通前10或前15%，并列共享、百分比上取整；精确编译器1–10他人提交，第一/第二/第三参考替代名次，15%容差且时间至少一个显示tick。我们内存<1024KB忽略，否则两项。选组前排除本作者和他人<0.015秒，仅给我们更快时间下限。无第一名、30%收益或无对手准入。

C++优化160KB时间3/48通过，基础668KB时间38/48失败，内存免比。Go精确1.14一个#11180413，上限0.17940秒/6895.40KB；基础0.031秒/4308KB两项通过，优化0.046秒/924KB仅时间通过。Java精确1.8两个，第二#10983873，上限0.93380秒/9609.40KB；基础0.14秒/24916KB内存失败，优化0.14秒/500KB仅时间通过。Python精确CPython3.12九个，第三#11065471，上限0.1610秒/14467.00KB；基础0.109秒/12936KB和优化0.109秒/1876KB两项通过，基础已覆盖。Rust精确1.75一个#10883351，上限0.062秒/8960.80KB；基础0.046秒/6904KB两项通过，优化0.031秒/212KB仅时间通过。保留已有不同实现，无需相同副本；所有Accepted ID/时间/内存/编译器配对保留，包括优化Go/Rust#11322385/#11322386，不改星号或定性记录。这些是缓存观察，不是实时名次或可移植性能保证。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|----|----|----|-----|------|----|----|---|
| [2182_dp_combinatorics.cpp](2182_dp_combinatorics.cpp) | G++ 13.2 x64 | dp, combinatorics | O(I+J+n^2+L^2) | AC | 0.125 s | 668 KB | 11321973 |
| [2182_dp_combinatorics.go](2182_dp_combinatorics.go) | Go 1.14 x64 | dp, combinatorics | O(I+J+n^2+L^2) | AC | 0.031 s | 4308 KB | 11321784 |
| [2182_dp_combinatorics.java](2182_dp_combinatorics.java) | Java 1.8 | dp, combinatorics | O(I+J+n^2+L^2) | AC | 0.14 s | 24916 KB | 11321975 |
| [2182_dp_combinatorics.py](2182_dp_combinatorics.py) | Python 3.12 x64 | dp, combinatorics | O(I+J+n^2+L^2) | AC | 0.109 s | 12936 KB | 11321977 |
| [2182_dp_combinatorics.rs](2182_dp_combinatorics.rs) | Rust 1.75 x64 | dp, combinatorics | O(I+J+n^2+L^2) | AC | 0.046 s | 6904 KB | 11321980 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|----|----|----|-----|------|----|----|---|
| [2182_dp_combinatorics_optimized.java](2182_dp_combinatorics_optimized.java) | Java 1.8 | dp, combinatorics | O(I+J+n) | AC | 0.14 s | 500 KB | 11317427 |
| [2182_dp_combinatorics_optimized.py](2182_dp_combinatorics_optimized.py) | Python 3.12 x64 | dp, combinatorics | O(I+J+n) | AC | 0.109 s | 1876 KB | 11317438 |
| [2182_dp_combinatorics_optimized.cpp](2182_dp_combinatorics_optimized.cpp) | G++ 13.2 x64 | dp, combinatorics | O(I+J+n) | AC | 0.031 s | 160 KB | 11320975 |
| [2182_dp_combinatorics_optimized.go](2182_dp_combinatorics_optimized.go) | Go 1.14 x64 | dp, combinatorics | O(I+J+n) | AC | 0.046 s | 924 KB | 11322385 |
| [2182_dp_combinatorics_optimized.rs](2182_dp_combinatorics_optimized.rs) | Rust 1.75 x64 | dp, combinatorics | O(I+J+n) | AC | 0.031 s | 212 KB | 11322386 |
