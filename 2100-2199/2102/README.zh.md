# 2102. 恰好二十个质因子

[Timus 2102](https://acm.timus.ru/problem.aspx?space=1&num=2102) · 难度 147 · number_theory

原题作者 Vladimir Leskov，出自 2016 年乌拉尔联邦大学青少年锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

判断 n 的质因数分解中指数之和是否恰好为 20，即 n 是否恰好是 20 个（计重数）质数之积。时间限制 2 秒，内存限制 64 MB。

## 输入

唯一一行是整数n，1 ≤ n ≤ 10^18。质因子计重数；n=1没有质因子。

## 输出

`Yes` 或 `No`。

## 评测方式

本地精确评测：run_tests.same对完整实际和期望文本执行rstrip()后比较，只忽略整个输出末尾空白。大小写、开头／内部空格及额外输出仍重要。只输出`Yes`或`No`，无浮点容差。

## 样例

### 样例 1

输入：

```
786432
```

输出：

```
No
```

### 样例 2

输入：

```
2621440
```

输出：

```
Yes
```

### 样例 3

输入：

```
5811307335
```

输出：

```
Yes
```

## 解法

用从 2 到 B = 2·10⁶ 的每个 d 去除 n（当 d² ≤ n 时），统计除掉的质因子数。若循环因 d² 超过剩余部分而停止，剩下的是 1 或质数，贡献 0 或 1。否则剩余部分至少为 B² = 4·10¹²，因此已除掉的部分至多 10¹⁸ / B²，小于 2¹⁸，即目前不到 18 个因子；剩余部分没有小于 B 的因子且至多 10¹⁸ < B³，所以至多再贡献两个。总数不可能达到 20，答案为 No。时间复杂度为 O(min(sqrt n, B))。

自编样例786432=2^18*3有19个因子，输出No；2621440=2^19*5和5811307335=3^19*5各20个，输出Yes。

设I为输入字节数，B=2000000。全部文件的保守总时间界为O(I+min(sqrt(n),B)+log(n))，采用n≤10^18有界整数模型。log(n)计算成功除法次数。优化版剩余r>2个因子时，通过下界必须divisor^r≤n，所以divisor≤10^6；首次失败即退出。r≤2时已移除至少18个因子，余数≤10^18/2^18，候选除数≤1953125<B；根判素试除<1400。剪枝不消除最坏试除项。Python幂／大整数宽度仅在固定输入界下有界，并非无界整数的位复杂度。数字状态O(1)。简单Rust及优化Python保存全输入O(I)；简单Python的input()保存唯一一行O(I)，简单Java的Scanner保守缓冲O(I)。C++／Go及优化Java使用有界流缓冲O(1)。规范十进制最多19位加换行。

## 优化解法

`2102_number_theory_optimized.java`. 保留恰好 20 个质因子的判定。去掉 2、3，再试 6k-1/6k+1；enough 在乘法前用除法检查剩余最小乘积，避免溢出。只差至多两个因子时用平方捷径：只有质数平方恰含两个。Math.sqrt 仅生成候选，须精确 long root*root==n 后才接受；漏掉平方仍走原有轮式回退。至少移除 18 个因子后剩余至多 10^18/2^18，根判素试除小于 1400，回退因子上界 1953125。单个 long 逐字节读取，直接输出固定答案字节。无答案表或概率判素。实际 Java 程序通过 315488 个精确因子用例和 100000 个防溢出乘积界比较。保留教学试除版。

精确源代码 Java 1.8 Accepted #11327435：0.109 s / 468 KB。2026-11-20 保存的编译器组比较：时间 1/78、内存 1/78。低于 1024 KB 时严格收录只看时间：前十或前 15%，相同指标共享名次，百分比名额向上取整。时间通过、内存豁免，无星号正确。此前记录的优化运行 #11304532 为 0.14 s / 400 KB，是独立历史指标对，并非本源代码的当前测量。保留教学版不变。

- `2102_number_theory_optimized.java`: 0.109 s / 468 KB; 保留教学基础版 `2102_number_theory.java`: 0.125 s / 1592 KB.

`2102_number_theory_optimized.py`. 仍要求恰好 20 个计重数质因子。去掉 2 和 3 后尝试 6k-1、6k+1 因子。还需两个以上因子时，divisor**remaining>n 可直接否定。只需至多两个时用精确 isqrt：仅当还需两个且平方根是质数时平方数才成功。此时已去掉至少 18 个因子，剩余数至多 10^18/2^18，对其平方根判素的试除因子小于 1400。非平方数继续轮式试除，此阶段因子上界不超过 1953125。固定输入界下空间常数，无浮点误差、概率判素或答案表。本次 Accepted 来自 PyPy 3.10；旧 CPython 指标是另一运行时的独立配对。顶层直接输出后 os._exit(0)。

精确源代码 PyPy 3.10 x64 Accepted #11327440：0.125 s / 928 KB。2026-11-20 保存的编译器组比较：时间 8/28、内存 6/28。低于 1024 KB 严格收录只看时间：前十或前 15%，相同指标共享名次，百分比名额向上取整。时间8/28满足top10、免比内存，表行无星号正确。此前记录的优化运行 #11304531（Python 3.12 x64）为 0.265 s / 424 KB，是独立历史指标对，并非本源代码的当前测量。保留教学版不变。

- `2102_number_theory_optimized.py`: 0.125 s / 928 KB; 保留教学基础版 `2102_number_theory.py`: 0.453 s / 388 KB.

`2102_number_theory_optimized.cpp`. 保留精确的素因子计数和剩余乘积下界。对正数 n≤10^18，ctz 一次数完所有因子二；再除尽三，只测试 6k±1 的候选。仍需超过两个素因子时，用无符号 128 位乘法累计下界，超过余数即停。乘前下界至多 10^18、除数约至 10^9，临时积可容于 128 位。仅余两个因子时使用原平方界试除。不会给 ctz 传零，判定仍是按重数恰好二十个素因子。

精确源代码 Accepted #11326999：0.015 s / 108 KB。2026-11-20 保存的 G++ 13.2 比较：时间排名 1/113，内存排名 1/113。

### 实测改进

统一[排名标准](../../RATING_CRITERIA.md)：普通top10或top15%，并列共享名次、百分比向上取整。精确编译器1–10对手时用第1／2／3参考、15%余量且至少一个计时刻度替代名次。我方内存<1024KB免比内存，否则两项均须通过。选择群体前排除自己及外部低于0.015s的结果，我方更小值提升至下限。无单独第一名、top30%替代、改善30%或ID截断规则。三份优化行均通过且无星号；慢速教学版保留。旧成对测量仅单次记录，不保证重复提速。

## 各语言说明

当前缓存：优化C++时间1/113通过；基础时间20/113失败，虽内存3/113。优化Java时间1/78、468KB免内存通过；基础时间11/78满足top15%但内存24/78失败，仅教学。优化PyPy时间8/28、928KB免内存，满足top10且无星号；简单CPython时间22/28失败。两个精确解释器群体都超过10对手，使用普通当前语言群体。Go有4精确对手，第3名#9103113为0.046s/984KB，上限0.062s/1131.60KB；单一简单／快速文件0.046s/1120KB两项通过。Rust有1精确对手#10752730为0.328s/260KB，上限0.37720s；单一文件0.031s/232KB仅看时间通过。Go／Rust无需复制源码来表示快速版。

C++仅对正n调用ctz，使用无符号128位乘积界及6k±1轮；乘前部分积≤10^18、除数≤10^9，临时值≤10^27可容128位。Java enough先除后乘，积始终≤n≤10^18。Math.sqrt仅候选，root*root==n精确核对；漏掉的平方交给正确轮式回退。Python使用精确isqrt与大整数，os.write后os._exit(0)。提前返回也拒绝过多因子。此前315488次Java因子检查及100000次乘积比较是历史验证次数，不是本次新增执行。下面成对记录属于C++而非Rust：

精确源代码 Accepted #11326999：0.015 s / 108 KB；保留的基础版本：0.031 s / 116 KB。比较时间时采用 0.015 s下限。

## 解答

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2102_number_theory.cpp](2102_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(I + min(sqrt(n), B) + log(n)) time; O(1) space | AC | 0.031 s | 116 KB | 11304072 |
| [2102_number_theory.go](2102_number_theory.go) | Go 1.14 x64 | number_theory | O(I + min(sqrt(n), B) + log(n)) time; O(1) space | AC | 0.046 s | 1120 KB | 11294722 |
| [2102_number_theory.java](2102_number_theory.java) | Java 1.8 | number_theory | O(I + min(sqrt(n), B) + log(n)) time; O(I) space | AC | 0.125 s | 1592 KB | 11304073 |
| [2102_number_theory.py](2102_number_theory.py) | Python 3.12 x64 | number_theory | O(I + min(sqrt(n), B) + log(n)) time; O(I) space | AC | 0.453 s | 388 KB | 11304074 |
| [2102_number_theory.rs](2102_number_theory.rs) | Rust 1.75 x64 | number_theory | O(I + min(sqrt(n), B) + log(n)) time; O(I) space | AC | 0.031 s | 232 KB | 11294726 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2102_number_theory_optimized.java](2102_number_theory_optimized.java) | Java 1.8 | number_theory | O(I + min(sqrt(n), B) + log(n)) time; O(1) space | AC | 0.109 s | 468 KB | 11327435 |
| [2102_number_theory_optimized.py](2102_number_theory_optimized.py) | PyPy 3.10 x64 | number_theory | O(I + min(sqrt(n), B) + log(n)) time; O(I) space | AC | 0.125 s | 928 KB | 11327440 |
| [2102_number_theory_optimized.cpp](2102_number_theory_optimized.cpp) | G++ 13.2 x64 | number_theory | O(I + min(sqrt(n), B) + log(n)) time; O(1) space | AC | 0.015 s | 108 KB | 11326999 |
