# 1350. 食堂

[Timus 1350](https://acm.timus.ru/problem.aspx?space=1&num=1350) · 难度 384 · implementation

原题作者 Pavel Egorov，出自 2005 年 3 月中学生锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

菜单上有 N ≤ 100 种食材，当天的饭菜用了其中 M 种不同的食材，但不知道是哪几种。K + 1 ≤ 101 名学生吃了这顿饭；
已知每个人对哪些食材有危险。第一个学生吃完后安然无恙。对其余 K 名学生，若饭菜对其一定无害输出 `YES`，若一定
含有对其有害的食材输出 `NO`，两种情况都可能时输出 `MAYBE`。

时间限制：1 秒。内存限制：64 MB。

## 输入

整数 N，1 ≤ N ≤ 100，接着 N 个非空食材名，由至多 40 个拉丁字母或数字
组成，区分大小写。整数 K，1 ≤ K ≤ 100，随后 K+1 块：整数 Ni，
0 ≤ Ni ≤ N，再给 Ni 个菜单中的危险食材名。第零块属于首位学生。
最后整数 M，0 ≤ M ≤ N。首位学生无害的观察将可能饭菜限制为剩余菜单
的 M 元子集。

## 输出

K 行，每行 `YES`、`NO` 或 `MAYBE`。

## 评测方式

仓库测试精确比较输出记号，记号之间的空白分隔不影响结果。

## 样例

### 样例 1

输入：

```
7
Rafinad
Kefir
Pastila
Smetana
Chokolade
Kljukva
Imbir
3
3
Rafinad
Kefir
Imbir
1
Rafinad
3
Kefir
Kljukva
Smetana
2
Imbir
Smetana
3
```

输出：

```
YES
NO
MAYBE
```

## 解法

第一个学生没事，所以对其有危险的食材一个都不在饭菜里：饭菜是其余食材（安全集合 S）中的某 M 种。对另一个
危险食材集合为 D 的学生：

- 若 M = 0，或 S 中没有食材属于 D，任何可能的饭菜都无害：`YES`；
- 若 S 中不属于 D 的食材少于 M 种，任何 M 种食材的饭菜都必须取到 D 中的某种：`NO`；
- 否则有的饭菜能避开 D，有的会包含它：`MAYBE`。

输入成本、哈希最坏情况及保留空间见各语言说明。

注意事项：

- M = 0 时什么都没吃，大家都没事（测试 02）；
- 名字区分大小写：`Milk` 和 `milk` 是两种食材（测试 04）；
- 不在 S 中的危险食材无关紧要，因为它们不可能出现在饭菜里。

在 400 个最多 6 种食材的随机食堂上，与枚举所有可能饭菜的结果比较过。

## 优化解法

`1350_bitmask_implementation.java`. 独立位集版本为每位学生以 64 位字保存菜单中的危险产品。开放寻址表在冲突后逐字符精确比较；复用 40 字符 token 缓冲，不为每次出现创建 String，只保留菜单姓名。忽略非菜单项，OR 消除重复。Long.bitCount 统计每人危险集合中不属于学生零危险集合的菜单项，再用相同 YES/NO/MAYBE 判定。P 个不同菜单项、K 位其他学生、W=ceil(P/64)、I 输入字节且名字长度有界时，期望时间 O(I+KW+P)，状态空间 O(P+KW+K)。冲突只影响时间，不影响正确性；保留两种原实现。

精确源代码 Java 1.8 Accepted #11326945：0.109 s / 448 KB。2026-11-20 保存的当前 Java 比较：时间排名 6/29，内存排名 1/29。内存低于 1024 KB，严格收录只看时间。

- `1350_bitmask_implementation.java`: 0.109 s / 448 KB; 保留的教学基础版 `1350_implementation.java`: 0.14 s / 6524 KB; 时间变化 -22.1%; 内存变化 -93.1%.

紧凑版本为菜单上的每种食物分配索引。C++ 和 Rust 在排序数组中查找索引，Go 使用哈希表。Rust 复用同一缓冲区读取每个输入词。数组记录最后提到每种食物的学生，因此同一份名单中的重复名称只计一次。排除第一位学生的危险食物后，只保留每位其他学生的危险且可能入餐的食物数量。读到餐中食物种类数后，这些计数就足够了。

统一[标准](../../RATING_CRITERIA.md)下，Python 基础版采用七个精确
CPython 对手的第三参考，上限 `0.093 s / 2695.60 KB`，当前
`0.078 s / 2240 KB` 两项均须且均已通过，移除过期星号。3/15 仅描述名次，
不是准入方式。Go 按同语言旧编译器回退通过。Java 由位集文件覆盖，
时间 6/29、448 KB；教学与此前缓冲 Java 仍未通过其必需目标。
符合要求的基础版直接复用，不创建相同副本。

`1350_implementation_optimized.java`. Java 保留简单版本所述的算法和数据结构。固定字节缓冲区与 FastInput 替代 Scanner 及其正则表达式、区域设置处理。整数记号直接解析；需要字符串时仍进行 UTF-8 解码，十进制记号仍显式转换为数值。仅在需要前瞻时保存一个记号，输出算法不变。这样减少通用解析开销；表中列出算法工作量，输入扫描与字节数成正比，并使用有界输入缓冲区。

与 `1350_implementation.java` 相比：时间 0.140 s → 0.125 s；内存 6524 KB → 3 484 KB。

## 各语言说明

设 T 为全部危险食材条目数，L≤40 为最长名字，I 为输入字节，B 为有界
缓冲。简单实现均保存菜单和 K+1 个危险集合。C++ 有序集合时间为
`O(I+NK log(N+1))`，名字长度有界。Go/Java/Rust/Python 哈希集合期望
`O(I+NK)`，碰撞的保守最坏时间为 `O(I+N²K)`，不能无条件声称常数查询。

集合空间为 `O((N+T)L+N+K+B)`；Python/Rust 还保存完整输入 I。Python
临时差集的 O(N) 已计入；Java 保存 O(K) 输出。Java 位集状态为
`O(PL+(K+1)W+K+B)`，W=ceil(P/64)、P≤N。开放寻址最坏可探测 O(P) 项，
完整名字比较仍保证碰撞时正确。名字字节操作计入 I 或有界 L。

以下说明针对基础实现。

- 五种解答都统计 S 中属于和不属于 D 的食材数。

## 解答

已按当前文档中的约束和检查规则，逐项对照 `1350_implementation_optimized.cpp` 重新验证 `1350_implementation_optimized.rs` 的既有定性批准。两份 Accepted 源码的哈希均未变，候选与参考均通过仓库当前测试。更新后的题意绑定保存在私有复核记录中。这是该源码的定性证据，不赋予数值名次，也不批准所有不同实现。

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1350_implementation.cpp](1350_implementation.cpp) | G++ 13.2 x64 | implementation | O(I+NK log(N+1)) | AC | 0.062 s | 1344 KB | 11285155 |
| [1350_implementation.go](1350_implementation.go) | Go 1.14 x64 | implementation | Expected O(I+NK); worst O(I+N^2 K) | AC | 0.031 s | 2156 KB | 11285156 |
| [1350_implementation.java](1350_implementation.java) \* | Java 1.8 | implementation | Expected O(I+NK); worst O(I+N^2 K) | AC | 0.140 s | 6524 KB | 11285160 |
| [1350_implementation.py](1350_implementation.py) | Python 3.12 x64 | implementation | Expected O(I+NK); worst O(I+N^2 K) | AC | 0.078 s | 2240 KB | 11285157 |
| [1350_implementation.rs](1350_implementation.rs) | Rust 1.75 x64 | implementation | Expected O(I+NK); worst O(I+N^2 K) | AC | 0.015 s | 1560 KB | 11285161 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1350_implementation_optimized.cpp](1350_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(N·K·log N) | AC | 0.015 s | 424 KB | 11310451 |
| [1350_implementation_optimized.go](1350_implementation_optimized.go) | Go 1.14 x64 | implementation | O(N·K) expected | AC | 0.031 s | 944 KB | 11310453 |
| [1350_implementation_optimized.rs](1350_implementation_optimized.rs) \* | Rust 1.75 x64 | implementation | O(N·K·log N) | AC | 0.015 s | 192 KB | 11310869 |
| [1350_bitmask_implementation.java](1350_bitmask_implementation.java) | Java 1.8 | bitmask, implementation | Expected O(I+KW+P) time; O(P+KW+K) space | AC | 0.109 s | 448 KB | 11326945 |
| [1350_implementation_optimized.java](1350_implementation_optimized.java) \* | Java 1.8 | implementation | O(N·K) | AC | 0.125 s | 3484 KB | 11324808 |

\* 两个 Java 行未满足已知数值目标。Rust 无合格对手，数值比较未知。
此前模型辅助批量批准绑定旧题意，恢复输入限制后须更新，不能自动沿用。
