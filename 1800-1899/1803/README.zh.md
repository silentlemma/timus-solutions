# 1803. 捷克军团的步枪

[Timus 1803](https://acm.timus.ru/problem.aspx?space=1&num=1803) · 难度 716 · math

原题作者 Viktor Kamashev，出自 NEERC 2010 东部分区赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

第 i 支步枪的价格是第 i 个斐波那契数卢布（1、1、2、3、…）。纸币面值为 k 的各次幂，每支步枪都用最少的纸币支付。按支付的纸币张数给步枪排序，张数相同时按步枪编号。

时间限制：3.0秒。内存限制：64MB。

## 输入

k 和 n（2 ≤ k ≤ 10，3 ≤ n ≤ 50000）。

## 输出

按要求顺序排列的步枪编号。

## 评测方式

仓库逐词元作字面比较。输出恰为1..n按(最少纸币数,编号)排序的排列，无数量标题。顺序与词元写法必须匹配，空白/换行可变；同成本编号递增。

## 样例

### 样例 1

输入：

```
3 8
```

输出：

```
1 2 4 3 5 7 8 6
```

## 解法

把k张k^j纸币换成一张k^(j+1)，金额不变，张数少k−1。重复直到每种少于k张，得到唯一k进制表示，所以数字和可达且最优。对F1=F2=1、Fi=F(i−1)+F(i−2)求数字和，按(和,编号)排序。

四个编译型基础版用B=k^m≤1000000的最大幂存两个Fibonacci，预计算sum[v]=sum[v/k]+v%k。分块带进位加法同时累加查表值，前导零块不影响。C++/Rust稳定排索引，Go用SliceStable，Java基础版已经使用稳定计数排序；计数排序并非紧凑Java新引入。

Python基础对k=2使用普通大整数Fibonacci和bit_count。其他每个k进制数字占4位，一个加数存digit+bias、bias=16−k，使字段溢出恰等于k进制进位。两个加数和结果的XOR识别进位字段，加bias恢复不变量；最高偏置零保留进位。无偏置数的四个加权位平面给数字和，全为精确整数，不把大数转文本。

自编例k=3,n=8的价格1,1,2,3,5,8,13,21，三进制数字和1,1,2,1,3,4,3,3，顺序1,2,4,3,5,7,8,6，覆盖早期进位及5,7,8相同成本。

记L=O(n/log B)最大块数、T实际表项数、S最大纸币数。递推O(nL)，初始化O(T)，两个块数组O(L)，成本/索引O(n)，计数频率O(S)。Fi<2^i≤k^i，故S≤(k−1)n≤9n。Java时间O(T+nL+n+S)、空间O(T+n+S)字；比较排序版本O(T+nL+n log n)、O(T+n)。Go1.14稳定排序可有O(n log²n)交换，基础Go行单独计入。基础Java预留两个n数组；紧凑版缩至ceil(n/floor(log2 B))，由Fn<2^n保证安全。

Python任意精度操作不是常数。机器块宽W，O(n)位加法/掩码/popcount花O(ceil(n/W))，n步共O(n²/W)块工作另加排序；表中O(n²)是固定W的宽松界。仅常数个O(n)位Fibonacci/掩码存活，加O(n)有界成本/索引对象及输出，不保存n个完整大数。两份Python、两份read_to_string的Rust另留O(I)完整输入；五位编号下输出字符D=O(n)。新Rust原生读取不留全输入。表空间描述结构字/位，保留的物理输入/输出另加。

独立程序用每字节一个k进制数字求各基数全部50000个和，不用大块表、位平面或进位数捷径。普通Python整数反复divmod校验小前缀，再按独立成本验证所有测试的完整输出。

## 优化解法

紧凑Go用ScanWords替换fmt并缓冲输出。2/4/8用60位块及加权位计数，其他B≤1000000用字节表。把(cost,index)编码cost*n+i交sort.Ints，恢复key%n+1，代替另排稳定索引数组。cost≤9n，键<9n²+n≤22500050000，适合指定Go x64 int，不能假设有符号32位。流式输出代替全部十进制字符串再Join。

紧凑Java用BufferedInputStream直接读数而非Scanner。两份Java都已有稳定计数排序；紧凑版用ceil(n/floor(log2 B))长整数块数组、普通字节表和2/4/8的60位加权popcount，仍用StringBuilder。普通缓存和最多54，Java有符号byte仍非负；60位块和<2^61适合signed long。实测0.89秒/3796KB比基础0.562秒/9876KB省内存但更慢。

紧凑C++编译期特化基数；普通B≤1000000分成两块，T≤4096字节且block²≥B保证索引。2/4/8用60位块/位平面，检查CPU后硬件POPCNT否则软件路径。无符号高位借位归一化因B小于范围一半、中间和<2B而精确。排序显式比较索引，8192字节缓冲流式输出。

旧紧凑Rust为60位二次幂路径/普通上限1000000字节表，留输入String并排显式(cost,index)后BufWriter输出。新1803_math_implementation_optimized.rs只把普通上限降到200000，以更多块换小表；4096字节原生补充缓冲，两短词元适合32字节inline，C入口返回前flush。成本/平局不变，保留旧差异版本。

紧凑Python所有2/4/8都用普通大整数与加权popcount；其他保持4位加法，但用s(a+b)=s(a)+s(b)−(k−1)·进位数更新，替代四个位平面重算。独特键cost*n+i保证索引平局。真实1.062秒/29780KB对基础1.687秒/26824KB，时间下降内存上升。

全部11源码/基础版本/注释不变。配对指标：C++#11326993，0.171秒/620KB对#11321959，0.375秒/4728KB（旧#11320151，0.14秒/1380KB另一次）；Go#11322008，0.312秒/2564KB对#11322289，0.609秒/12108KB；Java#11322348，0.89秒/3796KB对#11321967，0.562秒/9876KB；Python#11320239，1.062秒/29780KB对#11322290，1.687秒/26824KB；旧Rust#11320179，0.187秒/1420KB、新#11328979，0.125秒/732KB对基础#11321960，0.359秒/6884KB。不同运行时间/内存不混用。

## 各语言说明

共同[标准](../../RATING_CRITERIA.md)：前10或前15%，低于1024KB只看时间，1–10精确编译器对手用规定参考及相对/一刻度较大上限。外部快于0.015秒排除，以下为缓存，无仅凭改进的准入或虚构空排名。

C++44当前对手：紧凑时间10/45、620KB只看时间通过；基础17/45、内存31/45未过。Go两个精确对手，第二#10979556，2.859秒/19848KB给上限3.28785秒/22825.20KB，两版两项通过。Java六个精确对手，第三#6770360，1.528秒/7544KB上限1.75720秒/8675.60KB；基础9876KB内存未过，紧凑0.89秒/3796KB两项过，虽实测更慢。

Python当前五个全PyPy，精确CPython为零；按普通语言族名次，不用稀疏精确参考：基础时间3/6、内存4/6，紧凑3/6、5/6均前10。这是数值族证据，不是空组。Rust七个精确对手，第三#10862616，0.187秒/1064KB上限0.21505秒/1223.60KB；基础0.359秒/6884KB未过，旧紧凑0.187秒/1420KB内存未过保星，新0.125秒/732KB只看时间通过并提供快速覆盖。基础只需正确，全部保留。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|----|----|----|-----|------|----|----|---|
| [1803_math.cpp](1803_math.cpp) | G++ 13.2 x64 | math | O(B+n²/log B+n log n) time; O(B+n) space | AC | 0.375 s | 4728 KB | 11321959 |
| [1803_math.go](1803_math.go) | Go 1.14 x64 | math | O(B+n²/log B+n log² n) time; O(B+n) space | AC | 0.609 s | 12108 KB | 11322289 |
| [1803_math.java](1803_math.java) | Java 1.8 | math | O(B+n²/log B+n+S) time; O(B+n+S) space | AC | 0.562 s | 9876 KB | 11321967 |
| [1803_math.py](1803_math.py) | Python 3.12 x64 | math | O(n^2) | AC | 1.687 s | 26824 KB | 11322290 |
| [1803_math.rs](1803_math.rs) | Rust 1.75 x64 | math | O(B+n²/log B+n log n) time; O(B+n) space | AC | 0.359 s | 6884 KB | 11321960 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|----|----|----|-----|------|----|----|---|
| [1803_math_optimized.cpp](1803_math_optimized.cpp) | G++ 13.2 x64 | math | O(T+n²/log B+n log n) time; O(T+n) space | AC | 0.171 s | 620 KB | 11326993 |
| [1803_math_optimized.rs](1803_math_optimized.rs) \* | Rust 1.75 x64 | math | O(T+n²/log B+n log n) time; O(T+n) space | AC | 0.187 s | 1420 KB | 11320179 |
| [1803_math_optimized.py](1803_math_optimized.py) | Python 3.12 x64 | math | O(n^2) | AC | 1.062 s | 29780 KB | 11320239 |
| [1803_math_optimized.go](1803_math_optimized.go) | Go 1.14 x64 | math | O(T+n²/log B+n log n) time; O(T+n) space | AC | 0.312 s | 2564 KB | 11322008 |
| [1803_math_optimized.java](1803_math_optimized.java) | Java 1.8 | math | O(T+n²/log B+n+S) time; O(T+n+S) space | AC | 0.89 s | 3796 KB | 11322348 |
| [1803_math_implementation_optimized.rs](1803_math_implementation_optimized.rs) | Rust 1.75 x64 | math, implementation | O(T+n²/log B+n log n) time; O(T+n) space | AC | 0.125 s | 732 KB | 11328979 |

\* Accepted；尚未达到 [RATING_CRITERIA.md](../../RATING_CRITERIA.md) 中的排名目标，可继续优化。
