# 1152. 连续清除三个位置的带权圆环

[Timus 1152](https://acm.timus.ru/problem.aspx?space=1&num=1152) · 难度 155 · bitmask

原题作者 Evgeny Bryzgalov，出自 2001 年 4 月在彼尔姆举行的乌拉尔团体程序设计锦标赛英语轮。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

圆环有 N 个活动位置，N 为整数且 3 ≤ N ≤ 20。每个位置的权重是 1 到 100 的整数。每步选择一个位置，清除它及其左右相邻位置，首尾相接；已清空的位置保持为空。每步之后支付仍活动位置的权重之和。求清空整个圆环的最小总费用。

时间限制：2 秒。内存限制：64 MB。

## 输入

第一行整数 N，第二行按圆环顺序给出 N 个整数权重。

## 输出

最小总费用。

## 评测方式

仓库以`tests/tests.json`中的`judging: tokens`比较唯一整数最小费用，忽略空白，但拒绝多余或缺失词元。不输出操作序列，因此无需任意策略检查器。

## 样例

### 样例 1

输入：

```
6
1 2 3 4 5 6
```

输出：

```
6
```

## 解法

状态是活跃位置的位掩码。alive(mask)定义为这些位置的原始权重和，damage(mask)为清空它们的最小后续费用。以i为中心的操作清除i及两个环形邻居，留下rest；即时费用为alive(rest)，再接最优后续。因此damage(0)=0，damage(mask)=min(alive(rest)+damage(rest))，仅枚举至少清除一个活跃位置的操作。任意首步都属于此枚举，对活跃数量归纳并选择最优后续即证明递推。

不改变状态的操作不会改善答案，直接跳过。记忆化递归仅求完整圆环可达的状态；清除位置是环形相邻三元组的并集。`tests/test_dp.py`的独立遍历确认N=20时有15126个可达状态。每状态试N个中心，直接求剩余权重和需O(N)，故S个可达状态的递归工作为O(S·N²)。各实现初始化与存储成本见下文。

首步清除三处，之后每个有效操作至少清除一处，至多N−2次转移及N−1个同时活跃调用。重叠操作可能仅新增清除一处，故⌈N/3⌉不是递归深度界。下标必须环绕，最后一次操作费用为零。操作顺序影响结果，应尽早清除较大的剩余权重。

`tests/test_dp.py`用所有子集的自底向上DP独立核对小型保存答案，并以直接遍历验证可达状态数。最大尺寸用例保留在完整编译器测试中。

自编样例先以中心5清除权重4,5,6，再以中心2清除1,2,3，费用6+0。首步移除权重最多15，故首次费用至少6，所示答案最优。

## 优化解法

令F(mask)=alive(mask)+damage(mask)，F(0)=0。代入基础递推得F(mask)=alive(mask)+min F(rest)，每状态仅求一次活跃权重和，而非每次转移都求。返回F(full)−alive(full)。改变缓存量，不改变允许的操作。

C++用unordered_map、Go用map，仅保存可达状态，替代全部2^N掩码的密集数组或切片。Java在两个原始int数组中保存键值，采用开放寻址、确定性混合哈希和线性探测，半满时翻倍，无键装箱，并以StreamTokenizer替代Scanner。Python用普通字典替代lru_cache；四种版本都记忆F。

S个状态各试N个中心，仅求一次活跃权重和。含扩容的哈希访问期望摊还O(1)时，总时间O(S·N)、含递归空间O(S+N)字。这是有条件的期望界：几何增长控制分配，不保证任意键探测长度恒定；碰撞严重时保守界为O(S²N)。稀疏优化C++/Java无2^N初始化项。基础Python也假设通常哈希访问；密集原生基础版保留显式初始化成本。

表中配对提交记录C++时间相同、内存更少，Go/Java/Python相对基础版的记录时间和内存均较低。这些结果属于精确程序，计时粒度限制普遍计算加速的推断。易读基础版保留。

## 各语言说明

基础 C++、Go、Java、Rust 分配 2^N 项稠密记忆数组；基础 Python 用掩码为键的 lru_cache。基础 Python 的 lru_cache 也是稀疏哈希存储；优化 Python 使用显式字典。四份优化版分别使用：unordered_map、map、可扩容的 Java 原始整数线性探测表、Python dict。Rust 易读版已经达标，无需复制。稠密基础版空间 O(2^N+N)，基础 Python 的缓存与递归空间 O(S+N)。一次读取全部输入的实现还保留输入缓冲。哈希表期望界以通常的查找行为为前提，不能视为无条件最坏保证。

## 解答

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1152_bitmask.cpp](1152_bitmask.cpp) | G++ 13.2 x64 | bitmask | O(2^N + S·N²) | AC | 0.015 s | 3868 KB | 11280481 |
| [1152_bitmask.go](1152_bitmask.go) | Go 1.14 x64 | bitmask | O(2^N + S·N²) | AC | 0.031 s | 10052 KB | 11280557 |
| [1152_bitmask.java](1152_bitmask.java) | Java 1.8 | bitmask | O(2^N + S·N²) | AC | 0.125 s | 5356 KB | 11280628 |
| [1152_bitmask.py](1152_bitmask.py) | Python 3.12 x64 | bitmask | O(S·N²) expected | AC | 0.625 s | 2420 KB | 11280596 |
| [1152_bitmask.rs](1152_bitmask.rs) | Rust 1.75 x64 | bitmask | O(2^N + S·N²) | AC | 0.001 s | 1592 KB | 11280672 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1152_bitmask_optimized.cpp](1152_bitmask_optimized.cpp) | G++ 13.2 x64 | bitmask | O(S·N) expected; O(S+N) space | AC | 0.015 s | 496 KB | 11305857 |
| [1152_bitmask_optimized.go](1152_bitmask_optimized.go) | Go 1.14 x64 | bitmask | O(S·N) expected; O(S+N) space | AC | 0.015 s | 2504 KB | 11305860 |
| [1152_bitmask_optimized.java](1152_bitmask_optimized.java) | Java 1.8 | bitmask | O(S·N) expected; O(S+N) space | AC | 0.093 s | 976 KB | 11305862 |
| [1152_bitmask_optimized.py](1152_bitmask_optimized.py) | Python 3.12 x64 | bitmask | O(S·N) expected; O(S+N) space | AC | 0.203 s | 2268 KB | 11305865 |
