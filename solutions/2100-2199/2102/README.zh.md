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

自编样例`786432 = 2^18 · 3`有19个因子，输出No；`2621440 = 2^19 · 5`和`5811307335 = 3^19 · 5`各20个，输出Yes。

设I为输入字节数，B=2000000。全部文件的保守总时间界为O(I+min(sqrt(n),B)+log(n))，采用n≤10^18有界整数模型。log(n)计算成功除法次数。优化版剩余r>2个因子时，通过下界必须divisor^r≤n，所以divisor≤10^6；首次失败即退出。r≤2时已移除至少18个因子，余数≤10^18/2^18，候选除数≤1953125<B；根判素试除<1400。剪枝不消除最坏试除项。Python幂／大整数宽度仅在固定输入界下有界，并非无界整数的位复杂度。数字状态O(1)。简单Rust及优化Python保存全输入O(I)；简单Python的input()保存唯一一行O(I)，简单Java的Scanner保守缓冲O(I)。C++／Go及优化Java使用有界流缓冲O(1)。规范十进制最多19位加换行。

## 优化解法

Java 优化版. 先完全移除因子二、三、五，再从七开始仅检查与三十互素的候选。八个步长循环生成这些候选，属于算术轮，不是答案表。最小剩余乘积检查仍先除后乘，避免溢出。最多只差两个因子时，已知平方数恰贡献两个因子当且仅当平方根为质数；非平方数继续轮式试除。Math.sqrt 只提供候选，必须通过精确 long 乘法验证，因此遗漏的平方仍可安全走通用分支。此时已移除至少十八个因子，余数不超过 10^18/2^18，根判素的试除因子小于 1400，通用分支的因子小于 1953126。逐字节读入并输出固定答案字节。保留易读的试除基础版本。

Python 优化版. 仍要求恰好 20 个计重数质因子。去掉 2 和 3 后尝试 6k-1、6k+1 因子。还需超过两个因子时，divisor**remaining>n 可直接否定。移除二和三后，仅检查一次是否最多还需两个因子；只有此分支使用精确 isqrt：仅当还需两个且平方根是质数时平方数才成功。此时已去掉至少 18 个因子，剩余数至多 10^18/2^18，对其平方根判素的试除因子小于 1400。若未采用最初的捷径，后续移除因子仍留在轮式循环中，不再调用 isqrt。非平方数继续轮式试除，此阶段因子上界不超过 1953125。固定输入界下空间常数，无浮点误差、概率判素或答案表。此版本使用 PyPy 3.10 测量，基础版使用 CPython 3.12，因此记录的时间差也包含解释器变化。顶层直接输出后 os._exit(0)。

C++ 优化版. 保留精确的素因子计数和剩余乘积下界。对正数 n≤10^18，ctz 一次数完所有因子二；再除尽三，只测试 6k±1 的候选。仍需超过两个素因子时，用无符号 128 位乘法累计下界，超过余数即停。乘前下界至多 10^18、除数约至 10^9，临时积可容于 128 位。仅余两个因子时使用原平方界试除。不会给 ctz 传零，判定仍是按重数恰好二十个素因子。

### 实测改进

表中配对描述完整程序的观测成本；上述实现细节解释实际存储与算法差异，有用基础版保留。

选定的 C++ 和 Java 配对相对各自基础版同时降低了时间和内存。PyPy 配对比 CPython 基础版耗时更少，但内存更多。这是跨解释器的完整程序比较，不能单独归因于算法加速；两项 Python 家族内存都低于数值内存比较豁免阈值。

## 各语言说明

收录遵循[统一标准](../../RATING_CRITERIA.md)。保留的 C++、Java 和 PyPy 优化行覆盖各自语言族；易读的 Go 与 Rust 基础版已经达标，无需另建优化副本。其他基础实现保留用于讲解。只有候选内存严格小于 1024 KB 时才免比内存，因此保留的 Go 候选必须同时通过时间与内存检查。小样本比较按照统一规则使用精确编译器。

C++仅对正n调用ctz，使用无符号128位乘积界及6k±1轮；乘前部分积≤10^18、除数≤10^9，临时值≤10^27可容128位。Java enough先除后乘，积始终≤n≤10^18。Math.sqrt仅候选，root*root==n精确核对；漏掉的平方交给正确轮式回退。Python使用精确isqrt与大整数，os.write后os._exit(0)。提前返回也拒绝过多因子。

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
| [2102_number_theory_optimized.java](2102_number_theory_optimized.java) | Java 1.8 | number_theory | O(I + min(sqrt(n), B) + log(n)) time; O(1) space | AC | 0.109 s | 376 KB | 11341108 |
| [2102_number_theory_optimized.py](2102_number_theory_optimized.py) | PyPy 3.10 x64 | number_theory | O(I + min(sqrt(n), B) + log(n)) time; O(I) space | AC | 0.14 s | 908 KB | 11341126 |
| [2102_number_theory_optimized.cpp](2102_number_theory_optimized.cpp) | G++ 13.2 x64 | number_theory | O(I + min(sqrt(n), B) + log(n)) time; O(1) space | AC | 0.015 s | 108 KB | 11326999 |
