# 1777. 阿宁迪利亚瓜人

[Timus 1777](https://acm.timus.ru/problem.aspx?space=1&num=1777) · 难度 128 · simulation

原题作者 Ivan Burmistrov，出自第十五届乌拉尔国立大学公开团体程序设计锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

空地上有三堆大小不同的石头。每个人依次找出大小相差最小的两堆，并带来一堆恰好等于这个差的新石堆；所有石堆都留下。提问在找到两堆大小相等的那个人时结束。一共问了多少人？

时间限制：0.5 秒。内存限制：64 MB。

## 输入

三个不同的大小 x₁、x₂、x₃（1 ≤ xᵢ ≤ 10¹⁸）。

## 输出

被问的人数。

## 评测方式

精确词元比较：一个标准正整数，人数包括最终发现相等者。忽略空白；前导零、符号、分数、错误值、多余/缺少词元与期望不同即拒绝，无数值容差。

## 样例

### 样例 1

输入：

```
21 8 13
```

输出：

```
6
```

## 解法

保留全部石堆，排序后取最小相邻差；最近对在排序中相邻。先计人数再判差零，否则添加正差。因此新堆重复旧大小时还计入下一位发现相等者。

最坏界不依赖随机实验。gⱼ 为第 j 人最小差，旧堆保留，差不增。若正差 gⱼ、gⱼ₊₁ 均添加，之后同时含两堆，故 gⱼ₊₂≤|gⱼ−gⱼ₊₁|。若 gⱼ₊₁≤gⱼ/2，单调性给 gⱼ₊₂≤gⱼ/2；否则两者差小于 gⱼ/2。未结束时每两轮最小差至少减半。A=max(xᵢ)≤10¹⁸，g₁≤A−1<2⁶⁰，因此最晚第121人遇零差。这是已证保守上界，不把观察到的85人斐波那契用例当精确全局最大。

s 人保留至多 s+2≤123 堆，反复排序/扫描需 O(s² log s) 时间、O(s) 堆/排序辅助空间，s=O(log A)。C++/Go/Java/Rust 基础每轮排序，Python 另有邻接对 O(s) 临时切片。基础 Rust 保留物理输入 String，Python 读整行，另加适用 O(I) 输入。堆值/差≤10¹⁸，signed64 足够。

自编21,8,13产生5,3,2,1,1,0最小差：加五堆，第六人发现相等。独立全数对模拟检查人数与两轮不等式，包括85人用例、输入排列；原源码完整测试与历史评测时间分开。

## 优化解法

[1777_simulation_optimized.cpp](1777_simulation_optimized.cpp) 仅保留最小两堆 a≤b 与当前最小差 g。g≤b−a<b，插入不改变 a/b 外邻接，其余堆对后续最小值更新无关。新最小=min(g,|g−a|,b−g)，保留 a,b,g 中两最小。每轮 O(1)，共 O(s)=O(log A) 时间、O(1) 状态。g=a 时下一差零，最终发现者也计入。

Java 同状态简化公式：g<a 时 b−g≥a−g，next=min(g,a−g)；否则 g−a≤g，next=min(g−a,b−g)。整数解析替 Scanner，固定1024字节输出/10位临时数字足够≤121答案，不假定轮数恒定。

紧凑 Rust 用有序动态向量，扫描相邻差，以 binary_search 定位插入。g 已存在则直接计入下位发现者并返回，不必真的加重复堆。扫描/移动 O(s²) 时间、O(s) 空间；s≤121已有证明，并非根据85观察。C getchar/putchar 与 C main 正常返回避免解码输入String/格式化输出String，20位数字临时数组足够。

成对 Accepted 保留：紧凑 C++0.015s/100KB 对基础0.015s/192KB，内存少47.92%；精确 Java#11327759为0.109s/404KB，对基础0.14s/1704KB。旧优化#11304426为0.14s/440KB，独立历史对。Rust紧凑0.031s/76KB对基础0.046s/252KB。测得降低不是独立30%准入规则、第一名目标或普遍加速保证。保留全部简单源码。

## 各语言说明

采用统一[标准](../../RATING_CRITERIA.md)：所有语言前十或前15%，低于1024KB仅时间；1–10精确编译器外部结果用稀疏参考替名次，时间取相对/一刻度较大限。排除低于0.015s外部时间，不向上钳制。11月18旧快照为历史，没有独立第一名或30%改进准入。

缓存 C++79对手，两版192KB/100KB均仅时间1/80达。Go三个精确，第三#9176121(0.031s/992KB)，限0.046s/1140.80KB：基础0.031s/1124KB两项达，时间限来自完整显示刻度。Java76，基础时间38/77内存37/77未达，紧凑404KB仅时间8/77达，无独立第一名星。CPython14精确，对22Python/PyPy普通家庭排名，基础436KB仅时间9/23达。

Rust当前无对手，按同语言回退：两份外部Rust1.25。基础252KB、紧凑76KB均仅时间3/3通过前十。紧凑Rust准入有回退数值证据，不依赖空样本、30%节省或无对手人工复核。动态存储与已证轮数界另保正确性；全部Accepted编号及时间/内存对保持。

## 解答

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1777_simulation.cpp](1777_simulation.cpp) | G++ 13.2 x64 | simulation | O(s^2 log s) for s steps | AC | 0.015 s | 192 KB | 11304057 |
| [1777_simulation.go](1777_simulation.go) | Go 1.14 x64 | simulation | O(s^2 log s) for s steps | AC | 0.031 s | 1124 KB | 11289732 |
| [1777_simulation.java](1777_simulation.java) | Java 1.8 | simulation | O(s^2 log s) for s steps | AC | 0.140 s | 1704 KB | 11304058 |
| [1777_simulation.py](1777_simulation.py) | Python 3.12 x64 | simulation | O(s^2 log s) for s steps | AC | 0.093 s | 436 KB | 11289733 |
| [1777_simulation.rs](1777_simulation.rs) | Rust 1.75 x64 | simulation | O(s^2 log s) for s steps | AC | 0.046 s | 252 KB | 11304059 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1777_simulation_optimized.cpp](1777_simulation_optimized.cpp) | G++ 13.2 x64 | simulation | O(s) for s steps | AC | 0.015 s | 100 KB | 11304425 |
| [1777_simulation_optimized.java](1777_simulation_optimized.java) | Java 1.8 | simulation | O(s) for s simulation steps; O(1) auxiliary state | AC | 0.109 s | 404 KB | 11327759 |
| [1777_simulation_optimized.rs](1777_simulation_optimized.rs) | Rust 1.75 x64 | simulation | O(s²) for s steps | AC | 0.031 s | 76 KB | 11324872 |
