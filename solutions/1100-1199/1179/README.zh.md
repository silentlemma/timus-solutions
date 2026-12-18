# 1179. 文本中数最多的进制

[Timus 1179](https://acm.timus.ru/problem.aspx?space=1&num=1179) · 难度 295 · strings

原题作者 Pavel Atnashev，出自 2002 年 2 月 16 日在叶卡捷琳堡举行的第三届乌拉尔国立大学个人程序设计竞赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

一段至多 1 MB 的文本由数字、大写拉丁字母、空格和换行组成；字母是从 `A = 10`
到 `Z = 35` 的数字。在 `K` 进制中，数是由该进制数字组成的极大连续段。求 2 到
36 之间使文本中数的个数最多的进制 `K`（并列时取最小的），以及这个个数。

时间限制：1 秒。内存限制：64 MB。

## 输入

文本。

## 输出

`K` 和数的个数。

## 评测方式

比较两个整数词元。七份新源码各有 13 个仓库测试和 159 次额外目标环境执行，包含块边界及最大文本。每份 Python 另有 62403 次宿主执行，对照独立正则连续段计数：全部 37 值对/三元组、短文本穷举及随机空白。此计数不是原生语言执行总量。

## 样例

### 样例 1

输入：

```
B1CB1CB1
ZBZ B
```

输出：

```
12 5
```

## 解法

逐个枚举 `k=2..36`。扫描文本，记住前一字符是否为该进制的数字。数字前面是
分隔符时恰好开始一个数，因此每个极大连续段只计一次，也包含从文本首字符开始的段。
只在严格增大时更新最佳进制，平局自然取较小值。时间 `O(35L)`，保存文本需 `O(L)`。

Python 用原生字节操作实现同一扫描：前置分隔符，将字符翻译为零（分隔符）或一
（数字），然后数 `01`。此双字节模式不会自重叠。进制增大时扩充数字表。
空文本或没有数字输出 `2 0`；空格、换行分隔数字，`Z` 在 36 进制才是数字。

## 优化解法

分隔符值为 36，文本前也放一个。相邻值 `(left,right)` 在进制 `k` 开始一个数
当且仅当 `right<k≤left`。若 `right<left`，它对应区间 `max(2,right+1)..left`。
用差分数组累积端点，再对 35 个进制求前缀和。每个数只有一个起始相邻对，故计数正确。
旧原生版本先统计 37×37 相邻对；新 Java/Python 按有界块读取时直接加事件，保留跨块
前一个值。原生相邻对版本时间 `O(L+37²)`，流式版本 `O(L+36)`；后者空间由输入块及
小表决定，不依赖 L。

旧 Python 转换全文并执行固定次数的 C 级字节对计数：显式计
字母表时为 O(37²L)，不是 O(L+37²)，空间 O(L)。保留为独立
Accepted 替代项。两份 Java 事件实现都按相对其他作者的统一
排名规则通过，并保留直接教学基础版。旧事件 Java 到新版的
内存变化为 (588-412)/588，约 29.93%；这是测量值，不是另设
30% 准入门槛。

- `1179_strings.cpp`: 0.031 s / 116 KB; 基础 `1179_bruteforce_strings.cpp`: 0.171 s / 2836 KB; 相对变化: 时间 -81.9%, 内存 -95.9%.
- `1179_strings.go`: 0.015 s / 3160 KB; 基础 `1179_bruteforce_strings.go`: 0.203 s / 3136 KB; 相对变化: 时间 -92.6%, 内存 +0.8%.
- `1179_strings.java`: 0.125 s / 588 KB; 基础 `1179_bruteforce_strings.java`: 0.406 s / 3464 KB; 相对变化: 时间 -69.2%, 内存 -83.0%.
- `1179_strings_optimized.py`: 0.203 s / 396 KB; 基础 `1179_bruteforce_strings.py`: 0.218 s / 3128 KB; 相对变化: 时间 -6.9%, 内存 -87.3%.
- `1179_strings_optimized.java`: 0.109 s / 412 KB; 基础 `1179_bruteforce_strings.java`: 0.406 s / 3464 KB; 相对变化: 时间 -73.2%, 内存 -88.1%.

`1179_prefix_sums.rs`. 用一遍流式差分数组替换对文本的 35 遍扫描。当前数字值为 d、前一值为 p 时，恰在 d<b<=p 的进制中开始一个新数。把该区间截到 2..36 后加一；非数字字符及初始前驱均视为 36。对 38 个 i64 计数器求前缀和，得到所有计数。递增扫描进制，仅严格改进时更新，从而保留并列最小进制。时间 O(L+36)，显式存储 304 字节加常数状态，不保留文本。此不同算法命名为 prefix_sums。 Rust 版本通过 C 运行库读写，不保留解码后的输入 String，也不构造格式化的输出 String。保留简单版本及其 Accepted。

与 `1179_bruteforce_strings.rs` 相比：时间 0.031 s → 0.046 s；内存 2128 KB → 56 KB。

## 各语言说明

缓存比较是历史观察，并非新下载排名。排除自身提交；有当前
编译器对手时使用当前版本，否则使用同语言所有版本。排除
低于 0.015 s 的对手结果，自身更小时按 0.015 s 比较。并列
共享名次，表格保留各精确源码 Accepted 的原始指标。

`1179_prefix_sums.rs` 在快照中有已知数值比较：Rust 1.75
无对手，转向同语言后有一份 Rust 1.45 对手。计自身共两份，
时间排名 1。56 KB 只比较时间，因此按该回退组普通前十
通过，不是单靠改进幅度例外。精确版本对手为零时不适用
精确编译器小样本规则。

所有语言采用统一[排名标准](../../RATING_CRITERIA.md)：所需
指标前十或前 15%；精确版本有 1–10 位对手则改用参照结果
比较，时间允许 15% 或一计时刻度。低于 1024 KB 只计时间，
否则两项。源码绑定缓存确认全部优化行、两个替代项以及
Python/Rust 基础版。优化 Go 对同版本唯一对手两项通过。
直接 C++/Go/Java 基础版即使指标未过仍保留教学且不标星。
不要求第一名或另设 30% 收益；合格基础版无需复制。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1179_bruteforce_strings.cpp](1179_bruteforce_strings.cpp) | G++ 13.2 x64 | bruteforce, strings | O(35 L) time; O(L) space | AC | 0.171 s | 2836 KB | 11309345 |
| [1179_bruteforce_strings.go](1179_bruteforce_strings.go) | Go 1.14 x64 | bruteforce, strings | O(35 L) time; O(L) space | AC | 0.203 s | 3136 KB | 11309346 |
| [1179_bruteforce_strings.java](1179_bruteforce_strings.java) | Java 1.8 | bruteforce, strings | O(35 L) time; O(L) space | AC | 0.406 s | 3464 KB | 11309350 |
| [1179_bruteforce_strings.py](1179_bruteforce_strings.py) | Python 3.12 x64 | bruteforce, strings | O(35 L) time; O(L) space | AC | 0.218 s | 3128 KB | 11309344 |
| [1179_bruteforce_strings.rs](1179_bruteforce_strings.rs) | Rust 1.75 x64 | bruteforce, strings | O(35 L) time; O(L) space | AC | 0.031 s | 2128 KB | 11309349 |

### 其他 Accepted 实现

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1179_strings.py](1179_strings.py) | Python 3.12 x64 | strings | O(37^2 L) time; O(L) space | AC | 0.640 s | 3100 KB | 11283287 |
| [1179_strings.rs](1179_strings.rs) | Rust 1.75 x64 | strings | O(L+37^2) time | AC | 0.015 s | 2124 KB | 11283294 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1179_strings.cpp](1179_strings.cpp) | G++ 13.2 x64 | strings | O(L+37^2) time | AC | 0.031 s | 116 KB | 11283281 |
| [1179_strings.go](1179_strings.go) | Go 1.14 x64 | strings | O(L+37^2) time | AC | 0.015 s | 3160 KB | 11283283 |
| [1179_strings.java](1179_strings.java) | Java 1.8 | strings | O(L+37^2) time | AC | 0.125 s | 588 KB | 11283292 |
| [1179_strings_optimized.py](1179_strings_optimized.py) | Python 3.12 x64 | strings | O(L+36) time; bounded block/table space | AC | 0.203 s | 396 KB | 11309351 |
| [1179_strings_optimized.java](1179_strings_optimized.java) | Java 1.8 | strings | O(L+36) time; bounded block/table space | AC | 0.109 s | 412 KB | 11309353 |
| [1179_prefix_sums.rs](1179_prefix_sums.rs) | Rust 1.75 x64 | prefix_sums | O(L+36) | AC | 0.046 s | 56 KB | 11325087 |
