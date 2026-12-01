# 1572. 叶卡捷琳诺扎沃茨克大井

[Timus 1572](https://acm.timus.ru/problem.aspx?space=1&num=1572) · 难度 146 · geometry

原题作者 Alexander Ipatov 和 Alex Samsonov，出自 2007 年 10 月第十四届斯维尔德洛夫斯克州中学生团体程序设计公开赛（USU Junior Contest）。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

井口和至多 100 个井盖都是圆（类型 1，尺寸为半径）、正方形（类型 2）或正三角形（类型 3，尺寸为边长），尺寸为
1 … 100 的整数。扁平的井盖可以在空间中任意旋转和移动。求能扔进井里的井盖数。

时间限制：1 秒。内存限制：64 MB。

## 输入

井的类型和尺寸，然后是 N（1 ≤ N ≤ 100）以及每个井盖的类型和尺寸。

## 输出

能穿过的井盖数。

## 评测方式

仓库测试比较完整输出文本，仅忽略末尾空白。应保留有意义的空格、换行、大小写及标点。

## 样例

### 样例 1

输入:

```
2 10
3
3 20
1 5
2 11
```

输出:

```
2
```

### 样例 2

输入:

```
1 5
2
2 10
1 6
```

输出:

```
1
```

## 解法

把井盖竖起来径直往下推，它与井口平面的交线是自身的一组平行弦，所以只要在某个方向上它最长的弦能放进井口，
它就能穿过。最好的方向对圆是直径 2r，对正方形是边长 a，对三角形是高 a·√3/2（平行于高的弦）。井口能容纳的
线段最长为：圆的直径 2R、正方形的对角线 A·√2、三角形的边长 A。

把这些长度平方再乘以 4 都是整数：井盖为 16r²、4a²、3a²，井口为 16R²、8A²、4A²，所以比较是精确的，恰好碰到
边的井盖也能穿过。`O(N)`。对任意形状和尺寸的每一对井口和井盖，答案都与一个独立程序一致。

注意事项：

- 圆的尺寸是半径，不是直径；
- 三角形靠高而不是边穿过，所以边长 16 的三角形仍能放进边长 10 的正方形井（测试 06）；
- 尺寸相等也能穿过：边长 10 的正方形能穿过半径 5 的圆（第二个样例），所以浮点比较要小心。

几何工作O(N)，数值状态O(1)：孔的缩放值、一对盖参数和计数。简单C++/Go/Java随读随处理，使用常规输入缓冲。简单Python还保留全部输入词元及N对盖列表，存储O(I+N)；简单Rust保留输入String与数值Vec，同样O(I+N)。优化Rust逐盖丢弃并用有界缓冲。优化Python也不保存盖列表，按4096字节块解析，存储O(B+T)，B为固定块长，T为待完成词元长，与常数几何状态分开。不需N单元几何DP表。

## 优化解法

`1572_geometry_optimized.py`字节未改。精确CPython3.12 Accepted #11325457为0.078s/720KB。2026年11月20日旧比较时间4/28、内存18/28；内存低于1024KB只比时间，达到前十目标，Python无标记。较早PyPy3.10 #11325701为0.140s/264KB，作为独立历史运行时比较保留。两对指标属于不同运行，不合并；保留教学版。

`1572_geometry_optimized.py`. 保留 NARROWEST/WIDEST 系数下精确平方弦比较，含相等。逐盖读取、检验缩放整数平方即丢弃，无盖列表。O(n) 时间、常数几何状态及词缓冲。刷新单个答案后退出解释器，保留几何教学推导。

与 `1572_geometry.py` 相比，所选 CPython 运行时间 0.093 s → 0.078 s，内存 384 KB → 720 KB。时间降低 16.13%，内存增加 87.5%；依据时间排名收录，并非 30% 改善。上方保留早先 PyPy 0.14 s / 264 KB 的内存权衡。

`1572_geometry_optimized.rs`. 保留 NARROWEST/WIDEST 形状系数的精确平方弦比较，包含相等情形。直接读每个盖，比较其 u64 缩放平方后丢弃，不保存全量解析向量；直接输出替代格式化。O(n) 时间、O(1) 辅助空间，保留清晰几何推导和基础源。

与 `1572_geometry.rs` 相比：时间 0.031 s → 0.046 s；内存 228 KB → 60 KB。

优化的 Java 解法从由 `System.in` 填充的 4 KB 缓冲区中手工解析数字，而不是创建
`Scanner`，这样 JVM 不必加载扫描器及其正则表达式；比较长度平方的方法不变：
{1572_geometry_optimized.java}。

### 实测改进

成对指标描述各实现自己的观测取舍。当前准入遵循共同排名规则，低于1024KB只比较时间，不要求每版统一改善30%。选定Python达到时间目标，下方Java百分比保留自身比较对；负降幅表示成本上升。

- `1572_geometry_optimized.java`: 时间降低 +44.29%; 内存降低 +80.86%; 基础版本: `1572_geometry.java`.

## 各语言说明

采用统一[排名标准](../../RATING_CRITERIA.md)：五个语言族均为前十或前 15%，内存低于 1024 KB 时仅比较时间。同一编译器有 1–10 个合格对手时，以第一/第二/第三参考及 15% 容差替代排名，时间至少允许一个显示刻度。对手低于 0.015 s 的运行在选择样本前排除；候选本身低于 0.015 s 则按 0.015 s 比较。并列共享名次。30% 改善或单独的语言第一名目标已不是准入路径。

当前达标覆盖采用未改简单C++/Go/Rust及独立优化Java/Python。独立教学Java/Python虽自身指标未达目标仍保留。当前审核中Rust有合格同语言族数值证据，旧无对手凭改善准入说法已过时。全部源码哈希、样例测试字节及Accepted指标对未改。

## 解答

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1572_geometry.cpp](1572_geometry.cpp) | G++ 13.2 x64 | geometry | O(N) | AC | 0.015 s | 128 KB | 11287799 |
| [1572_geometry.go](1572_geometry.go) | Go 1.14 x64 | geometry | O(N) | AC | 0.031 s | 1072 KB | 11287801 |
| [1572_geometry.java](1572_geometry.java) | Java 1.8 | geometry | O(N) | AC | 0.140 s | 1776 KB | 11287805 |
| [1572_geometry.py](1572_geometry.py) | Python 3.12 x64 | geometry | O(N) | AC | 0.093 s | 384 KB | 11287803 |
| [1572_geometry.rs](1572_geometry.rs) | Rust 1.75 x64 | geometry | O(N) | AC | 0.031 s | 228 KB | 11287810 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1572_geometry_optimized.java](1572_geometry_optimized.java) | Java 1.8 | geometry | O(N) | AC | 0.078 s | 340 KB | 11304529 |
| [1572_geometry_optimized.rs](1572_geometry_optimized.rs) | Rust 1.75 x64 | geometry | O(n) time; O(1) space | AC | 0.046 s | 60 KB | 11325506 |
| [1572_geometry_optimized.py](1572_geometry_optimized.py) | Python 3.12 x64 | geometry | O(n) time; O(1) state plus bounded token buffers | AC | 0.078 s | 720 KB | 11325457 |
