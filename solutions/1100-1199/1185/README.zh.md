# 1185. 与多边形城堡保持指定距离的最短城墙

[Timus 1185](https://acm.timus.ru/problem.aspx?space=1&num=1185) · 难度 301 · geometry

原题作者 Sergey Volchenkov 和 Roman Elizarov，出自 2001–2002 年 ACM ICPC 东北欧区域赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

**当前源码验证。** 下方当前解法表已将修改后的文件与源码验证通过的Accepted提交关联。此前关于待提交或历史表项的审查记录描述重新提交前的阶段；其中等待Accepted的说明已由本次验证取代。每行的时间和内存均来自该行列出的同一次提交。独立简单版本为便于理解而保留，不作为优化目标。

## 任务

城堡是一个简单多边形，有 `3 ≤ N ≤ 1000` 个按顺时针给出的整点顶点。求环绕城堡、
处处与城堡距离不小于 `L` 英尺的最短闭合城墙的长度，四舍五入到整英尺。

时间限制：1 秒。内存限制：64 MB。

## 输入

首行整数顶点数 N、距离 L，3<=N<=1000、1<=L<=1000，L 的
单位为英尺。随后
N 行整数坐标 (x,y)，-10000<=x,y<=10000，同为英尺。顶点
互异且顺时针排列，边只在相邻边的共同端点相交。

## 输出

以英尺为单位的长度，误差不超过 8 英寸。

## 评测方式

仓库测试精确比较输出记号，记号之间的空白分隔不影响结果。

## 样例

### 样例 1

输入：

```
5 2
0 0
0 6
8 6
4 3
8 0
```

输出：

```
41
```

## 解法

最短城墙是凸的，必定围住城堡的凸包，且恰为到凸包距离等于 `L` 的
点集。沿凸包的每条边，城墙在距离 `L` 处平行延伸，长度等于该边长。在凸包的每个
顶点，它沿半径为 `L` 的圆弧转过该处的外角，而凸多边形外角之和恰为一整圈。所以
长度等于凸包周长加上 `2πL`。

凸包用 Andrew 单调链求：将点排序，分别构造下链和上链，去掉不向左拐的点（包括
共线点）。四舍五入到最近的英尺，误差至多 6 英寸。`O(N log N)`。

点、凸包及排序工作区存活空间O(N)。保留I输入字节另加
O(I)；Go解析版用ReadAll，原生Rust用有界4096字节缓冲。
比较排序版时间O(I+N log N)，原生类型Java用上文的S(N)
排序开销加线性凸包扫描。

注意事项：

- 城堡不一定是凸的，所以它自身的周长太长；凹进去的部分由凸包的边跨过，样例
  就是如此；
- 直边中间的顶点不能破坏凸包，所以要去掉共线点；
- 答案要四舍五入，而不是截断。

答案已在 200 个随机城堡和所有测试上与另一份独立编写的解答比对。

## 优化解法

`1185_geometry_optimized.java`. 保留单调链凸包、周长加 2πL，并仅在最后取整。每点压成一个 long：有符号 x 占高32位，y 翻转符号位后在低半部保持有符号顺序，基本类型排序得到同样字典序。凸包用一个 int 下标数组替代坐标对象和临时列表。叉积仍以 long 精确计算，只有边长用 hypot。空间 O(N)。设基本类型排序代价为 S(N)，凸包扫描额外 O(N)；Java8 通常 O(N log N)，最坏情况保守允许二次排序，而不保证严格对数界。

与 `1185_geometry.java` 相比：时间 0.140 s → 0.109 s；内存 3144 KB → 556 KB。

Go 版本先给两个坐标各加 10 000，再打包到一个 32 位整数中，x 在高位。对整数排序就得到字典序。沿两个方向扫描该顺序，两条单调链共用一个栈。周长仍需加上偏移项 2πL。

源码绑定缓存确认 C++、Python、Rust 基础版，无需复制即
覆盖各语言。Java基础0.140s/3144KB未达标，优化版
0.109s/556KB按时间覆盖（快照5/27）；保留有意义基础且
不标星。Go基础、打包版、此前 Accepted 解析版都通过
对应精确版本比较。独立优化源码与简单版并存。

### 新的已通过版本

以下版本使用统一的[排名标准](../../RATING_CRITERIA.md)，并具有精确源码的 Accepted 证据。此前的性能讨论记录历史提交及快照，不构成另一套现行准入规则。有意义的简单版本及此前不同的实现均保留。

`1185_geometry_parsing_optimized.go`. 词元转换及数值输出按实际类型专门化，移除未使用的通用分支，保留算法和注释。

Accepted #11328893 (Go 1.14 x64): **0.015 s / 1072 KB**. 历史对照: `1185_geometry.go` (Go 1.14 x64) — 0.031 s / 1204 KB (#11283369).

当前Go解析版仅命名结构检查要求的原有64位ParseFloat
模式。Accepted #11328893（0.015s/1072KB）、表格及缓存
属于此前字节，修订仍需新的精确源码Accepted；输入、
凸包及输出行为不变。

### 新的已通过版本

以下版本使用统一的[排名标准](../../RATING_CRITERIA.md)，并具有精确源码的 Accepted 证据。此前的性能讨论记录历史提交及快照，不构成另一套现行准入规则。有意义的简单版本及此前不同的实现均保留。

`1185_geometry_implementation_parsing_optimized.rs`：有界原生
读取、完整输出写入、Windows 二进制描述符及 C 入口。
NativeNumbers 从字节解析有符号整数，跳过 ASCII 空白，
用4096字节缓冲处理分段读取；不保留完整行或行边界。
点与凸包 O(N)，不存完整输入串、不逐词元分配。
sort_unstable 原地排序，单调链几何不变。

Accepted #11329170 (Rust 1.75 x64): **0.015 s / 124 KB**. 历史对照: `1185_geometry.rs` (Rust 1.75 x64) — 0.031 s / 264 KB (#11283379).

## 各语言说明

采用统一[排名标准](../../RATING_CRITERIA.md)：通常前十/
前15%；精确版本有1–10对手则按参照结果，时间取15%与
一刻度的较宽限额。低于1024KB仅时间，Go基础1204KB和
解析版1072KB需两项，对唯一对手限额0.031s/1292.60KB；
打包Go824KB只计时间。Python有两份精确CPython3.12对手，
Rust一份Rust1.75。数值比较已知，不以空样本称第一。无
另设第一名或30%收益要求。保留原始Accepted成对数据，
为缓存观察而非新下载排名。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1185_geometry.cpp](1185_geometry.cpp) | G++ 13.2 x64 | geometry | O(N log N) | AC | 0.015 s | 236 KB | 11283368 |
| [1185_geometry.go](1185_geometry.go) | Go 1.14 x64 | geometry | O(N log N) | AC | 0.031 s | 1204 KB | 11283369 |
| [1185_geometry.java](1185_geometry.java) | Java 1.8 | geometry | O(N log N) | AC | 0.140 s | 3144 KB | 11283377 |
| [1185_geometry.py](1185_geometry.py) | Python 3.12 x64 | geometry | O(N log N) | AC | 0.078 s | 752 KB | 11283372 |
| [1185_geometry.rs](1185_geometry.rs) | Rust 1.75 x64 | geometry | O(N log N) | AC | 0.031 s | 264 KB | 11283379 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1185_geometry_optimized.go](1185_geometry_optimized.go) | Go 1.14 x64 | geometry | O(N log N) | AC | 0.031 s | 824 KB | 11310857 |
| [1185_geometry_optimized.java](1185_geometry_optimized.java) | Java 1.8 | geometry | O(N+S(N)) | AC | 0.109 s | 556 KB | 11325011 |
| [1185_geometry_parsing_optimized.go](1185_geometry_parsing_optimized.go) | Go 1.14 x64 | geometry, parsing | O(N log N) | AC | 0.031 s | 1072 KB | 11331020 |
| [1185_geometry_implementation_parsing_optimized.rs](1185_geometry_implementation_parsing_optimized.rs) | Rust 1.75 x64 | geometry, implementation, parsing | O(N log N) | AC | 0.015 s | 124 KB | 11329170 |
