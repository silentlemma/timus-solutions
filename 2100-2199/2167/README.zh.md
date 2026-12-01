# 2167. 把一个数变成质数的最小异或密钥

[Timus 2167](https://acm.timus.ru/problem.aspx?space=1&num=2167) · 难度 503 · bitmask, number_theory

原题作者 Vadim Barinov，出自 2022 年乌拉尔团体程序设计竞赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

对 T 个小于 2²⁰ 的数 a 中的每一个，求使 a XOR k 为质数的最小非负密钥 k。时间限制 2 秒，内存限制 256 MB。

## 输入

第一行整数 T，1≤T≤100000；接着 T 行，每行一个整数 a，0≤a≤1048575。记 U=2²⁰，B=20。

## 输出

按输入的相同顺序输出 T 个非负整数，每行一个最小 XOR 密钥。输出密钥，不是变换后的质数。

## 评测方式

清单为 exact：执行器对完整输出双方 rstrip() 后比较。忽略末尾空白，但开头空白、内部换行变化、前导零、额外 token、不同数字写法不规范化。每个最小密钥唯一，生成另一质数但密钥更大也不接受。

## 样例

### 样例 1

输入：

```
3
17
18
0
```

输出：

```
0
1
2
```

## 解法

对固定的 a，密钥 k = a XOR p 与质数 p 一一对应，所以问题是找出使 a XOR p 最小的质数 p。小于 2²⁰ 的密钥已经能得到所有小于 2²⁰ 的质数（包括 2），而更大的质数需要至少 2²⁰ 的密钥，所以只需考虑小于 2²⁰ 的质数。

p 与 a 在越高的位上相同，异或值就越小。用筛法求出小于 2²⁰ 的质数，并对每个 j 建一张表，记录是否存在以给定 j 位前缀开头的质数；每张表都是下一张表中相邻两项的 OR。查询时从高位开始确定 p 的各位：若某个质数具有保留 a 当前位后的更长前缀，就保留这一位，否则取另一位。准备 O(2²⁰ log log 2²⁰) 之后，每个数只需 20 步。

前缀表有1+2+…+U=2U−1布尔单元，O(U)辅助空间，另计输入输出。C++/Java累积 J 字节输出，Go固定缓冲流式输出，Python保留完整 I 字节输入、token/答案列表及格式化临时量，Rust保留输入 String 和增长输出。峰值：基础C++/Java O(U+J)，Go O(U)加缓冲，Python/Rust O(U+I+T+J)。布尔数组/字节不假设位压缩；Python配对切片另有临时 O(U)字节。五版完整时间 O(I+J+U log log U+T B)，B=20。

另一个教学2167_number_theory.cpp用 U 字节合数筛，依次试密钥0,1,…直到质数。Kᵢ=answer(aᵢ)+1，包含成功一次的检查数。XOR置换[0,U)，密钥 aᵢ XOR 2<U可达质数2，所以保证 Kᵢ≤U，无需穷举假设。时间 O(I+J+U log log U+ΣKᵢ)，空间 O(U)加固定I/O。独立最小加法XOR距离全域计算确认本固定 U 的最大答案95、最大Kᵢ96；这是有限域证据，不是一般质数间隔定理，也不是程序硬编码停止上限。

自制样例17,18,0：17是质数，18 XOR 1=19，0 XOR 2=2。18的密钥0给合数；0的密钥0、1都不产生质数，所以0,1,2均最小。

## 优化解法

优化C++用2U位（262144字节）前缀树，叶即筛：奇数候选及2，清除1与奇合数，奇偶掩码不是质数/答案表。内部位OR子节点。若输入位相同子树有质数则保持，否则另一支必选。叶号减 U 得 p，输出 a XOR p。4096字节输入、8192字节输出缓冲不保留完整串。时间 O(I+J+U log log U+T B)，O(U)位加固定缓冲。

优化Python运行时构造筛和全部表。每16数块按八个奇质数位置算最小低位XOR；枚举全部256占用模式，块0重算以包括2。当前块非空时密钥<16，比任何别块好；空块用高 B−4=16位贪心前缀树，再查选中块低位答案。标记255不可能是块内合法密钥。单查询最坏 O(B)，LOW_BITS=4固定时预处理 O(U log log U)，完整 O(I+J+U log log U+T B)。峰值 O(U+I+T+J)计筛、奇数副本、near、占用/树、模式字典、split和join。实际 os._exit(0)前刷新两个流，跳过输出后的清理，不省数学步骤。

优化Rust运行时奇数合数位筛：U/2位（65536字节）u64。递增密钥同样 Kᵢ=answer+1，保证≤U，另有固定域穷举最大96。时间 O(I+J+U log log U+ΣKᵢ)，一般界 O(I+J+U log log U+T U)，本已验证固定域把T U换96T。O(U)位加256字节输入、4096字节输出及有界数字暂存，无完整输入输出串。保留CRT/POSIX、短写循环及SAFETY注释。六教学源和三不同优化版全部保留。

Accepted配对不变：Python优化#11328685 0.312秒/13876KB，对基础#11328350 0.64秒/16760KB；Rust优化#11328991 0.031秒/128KB，对基础#11328351 0.046秒/4172KB；C++优化#11315846 0.031秒/336KB。观察不证明可移植因果加速，源码字节和指标不改。

## 各语言说明

统一[标准](../../RATING_CRITERIA.md)：普通前10或前15%，共享并列、百分比上取整。精确编译器1–10合格他人提交，以第一/第二/第三参考替代名次，15%容差且时间至少一个显示tick。我们内存<1024KB免比，否则两项。选组前排除本作者、他人<0.015秒，仅给我们更快时间下限。没有第一名、30%收益或无对手准入。

Go精确1.14两个，第二#11080415 1.015秒/6432KB，上限1.16725秒/7396.80KB，基础0.031秒/3080KB两项通过。Java精确1.8一个#11035774 0.171秒/7152KB，上限0.19665秒/8224.80KB，基础0.171秒/4856KB两项通过，无需复制。Python精确CPython3.12十个（现代组另八PyPy），第三#11122290 0.39秒/25856KB，上限0.4485秒/29734.40KB，基础0.64秒/16760KB时间失败，普通9/19不能替代小样本规则；优化0.312秒/13876KB两项通过。Rust精确1.75四个，第三#10819085 0.203秒/376KB，上限0.23345秒/432.40KB，基础0.046秒/4172KB内存失败，优化0.031秒/128KB仅比时间通过。删除四个非C++基础都合格的旧说法。C++位树336KB时间2/77通过；前缀基础2268KB时间35/77、内存29/77失败，枚举1136KB时间39/77、内存15/77失败。保留教学基础，不改星号或定性记录。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [2167_bitmask_number_theory.cpp](2167_bitmask_number_theory.cpp) | G++ 13.2 x64 | bitmask, number_theory | O(I+J+U log log U+T B) | AC | 0.093 s | 2268 KB | 11328348 |
| [2167_bitmask_number_theory.go](2167_bitmask_number_theory.go) | Go 1.14 x64 | bitmask, number_theory | O(I+J+U log log U+T B) | AC | 0.031 s | 3080 KB | 11295059 |
| [2167_bitmask_number_theory.java](2167_bitmask_number_theory.java) | Java 1.8 | bitmask, number_theory | O(I+J+U log log U+T B) | AC | 0.171 s | 4856 KB | 11328349 |
| [2167_bitmask_number_theory.py](2167_bitmask_number_theory.py) | Python 3.12 x64 | bitmask, number_theory | O(I+J+U log log U+T B) | AC | 0.64 s | 16760 KB | 11328350 |
| [2167_bitmask_number_theory.rs](2167_bitmask_number_theory.rs) | Rust 1.75 x64 | bitmask, number_theory | O(I+J+U log log U+T B) | AC | 0.046 s | 4172 KB | 11328351 |
| [2167_number_theory.cpp](2167_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(I+J+U log log U+sum(K_i)) | AC | 0.109 s | 1136 KB | 11315938 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [2167_bitmask_number_theory_optimized.cpp](2167_bitmask_number_theory_optimized.cpp) | G++ 13.2 x64 | bitmask, number_theory | O(I+J+U log log U+T B) | AC | 0.031 s | 336 KB | 11315846 |
| [2167_bitmask_number_theory_optimized.py](2167_bitmask_number_theory_optimized.py) | Python 3.12 x64 | bitmask, number_theory | O(I+J+U log log U+T B) | AC | 0.312 s | 13876 KB | 11328685 |
| [2167_number_theory_optimized.rs](2167_number_theory_optimized.rs) | Rust 1.75 x64 | number_theory | O(I+J+U log log U+sum(K_i)) | AC | 0.031 s | 128 KB | 11328991 |
