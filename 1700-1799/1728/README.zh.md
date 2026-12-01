# 1728. Team.GOV 的诅咒

[Timus 1728](https://acm.timus.ru/problem.aspx?space=1&num=1728) · 难度 524 · implementation

原题作者 Eugene Kurpilyansky（创意来自 Mikhail Rubinchik），出自 2009 年乌拉尔地区团体程序设计竞赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

时间限制：0.5 秒。内存限制：64 MB。

Efremov 和 Kantorov 从候选人名单中挑选第三名队员。队伍实力是队员评分之和。
如果选出的阵容曾在之前某次比赛中出场，Efremov 就不来；如果没有他的阵容也出场过，队伍被取消资格。
选出能让出场队伍最强的候选人，或者报告无论怎样选都会被取消资格。

## 输入

首整数n，1≤n≤100。随后n个历史阵容，各给整数人数1..3及互异姓氏，按字母序。姓氏为非空1..50个大小写拉丁字母，区分大小写。所有历史阵容互异；各含Kantorov，三人阵容还含Efremov。然后整数评分re,rk在1..666、整数m在1..100，再m对姓氏/评分1..666。候选姓氏互异且非Efremov/Kantorov，可在历史中出现。

## 输出

`Win` 和一名使队伍最强的候选人，或者 `Fail`。任何最优候选人都可以。

## 评测方式

语义检查器从输入自行算最强合法候选，不读参考输出。无人存活则恰一词元Fail，否则恰Win及最终实力最大的姓氏；大小写有别。任意最优并列及空白/换行布局可接受，多/少词元失败，无数值容差。首例Alba取消资格，Brin退出后150+10=160，Cato/Dara为100+10+60=170，后两者均可；次例唯一候选被取消资格。

## 样例

### 样例 1

输入：

```
4
3 Alba Efremov Kantorov
2 Alba Kantorov
3 Brin Efremov Kantorov
1 Kantorov
100 10
4
Alba 666
Brin 150
Cato 60
Dara 60
```

输出：

```
Win
Cato
```

### 样例 2

输入：

```
2
3 Efremov Kantorov Zed
2 Kantorov Zed
99 2
1
Zed 1
```

输出：

```
Fail
```

## 解法

每候选先组成{Efremov,Kantorov,c}；三人组未出现则无人退出，实力re+rk+r，即使二人组出现过。只有重复三人组才让Efremov退出，此后二人组{Kantorov,c}若也出现则取消资格，否则rk+r。扫描保留任意最大，实力≤1998。单Kantorov及Efremov/Kantorov二人组不影响，因候选排除两常任名。

双姓氏集合C++/Go/Rust利用各历史组含Kantorov、三人还含Efremov，每条相关记录仅把另一姓氏存full或pairs。旧完整键版不同：C++有序集合存排序姓名向量；Go/Java排序并以空格连接作哈希键；Rust用HashSet存排序的拥有字符串向量。Python为frozenset的集合，不排序；exit版仍此算法。快Java改成姓氏→二/三人位标志映射，不仅更快解析旧完整键。

L≤50为姓长，I为物理字节，U≤n为留存非常任名。哈希版表界为期望O((n+m)L)，含哈希/比较；O(n+m)将L及至多三名键当常数。非无碰撞保证，保守界O(n(n+m)L)。有序C++最坏比较O((n+m)L log(n+1))。历史存O(nL)，全读Python/Rust另保留输入及候选词元，总O(I+nL)。其他逐候选读，scratchO(L)加容器/运行时缓冲。选中输出姓≤L字母。

## 优化解法

快Go仍双姓氏map，512字节可重填输入、50字节词元、55字节输出(Win
+姓+
)。合法50字符恰好容纳，scratch复制成不可变字符串；流式候选、完成部分写并重试EINTR。快Rust将位标志存256固定开放寻址槽，历史第三姓≤100，必有空槽。FNV哈希相同时比较完整长度/字节，碰撞不改变身份。C=256给确定查找界O(CL)，非无碰撞常数保证；表O(CL)小输入也固定。仅候选名查找不插入。

快Java用姓标志、256输入字节、复用ASCII字节/字符scratch复制不可变String键。Efremov/Kantorov二人组可产生无关Efremov位，但Efremov不能候选故无害；非ASCII解码支持在合法拉丁输入之外。快Python保留基础frozenset核心，刷新stdout/stderr再在独立进程os._exit，仅改结束非数学/渐近，评测时间非可移植提速保证。

Accepted成对指标不改：原C++0.015 s/460KB对姓集合0.015 s/204KB，减256KB、时间同。Go完整键0.031 s/1156KB→集合0.031 s/952KB→快0.031 s/320KB，时间全同。Java基础0.140 s/2172KB→#11327746的0.093 s/508KB，减1664KB；旧#11324823的0.125 s/928KB为独立历史对。Java当前0.093/508对应时间2/19、内存3/19，低于1024KB仅时间，不要求第一星号。Python0.109 s/548KB→0.078 s/824KB多276KB但测得时间少。Rust集合0.031 s/420KB→快0.031 s/60KB，减360KB、时间同。全部有意义教学及其他Accepted保留。

## 各语言说明

统一[规则](../../RATING_CRITERIA.md)，无第一或30%收益准入；对手<0.015 s排除而非压到阈值。两C++<1024KB仅时间1/37通过。Java基础2172KB两项15/19未达前10/15%，快508KB仅时间2/19通过。CPython4精确(同族当前共10)，第三#11152258(.078s/944KB)限.093s；两版<1024KB仅时间，基础.109未达、快.078过。为清晰保留基础，Java/Python由不同快版覆盖，非基础。Rust无现代对手，回退一个Rust1.45，均普通前10过、均<1024KB仅时间。Go回退后仍无对手，数值未知；未改精确Accepted快Go对未改C++参考的逐个定性批准在私有台账重验。依未知规则保留原Go星，不是测得失败。源码及成对测量均不改。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1728_hashing.cpp](1728_hashing.cpp) | G++ 13.2 x64 | hashing | Expected O((n + m)L) | AC | 0.015 s | 204 KB | 11315520 |
| [1728_hashing.go](1728_hashing.go) | Go 1.14 x64 | hashing | Expected O((n + m)L) | AC | 0.031 s | 952 KB | 11315664 |
| [1728_implementation.java](1728_implementation.java) | Java 1.8 | implementation | Expected O((n + m)L) | AC | 0.140 s | 2172 KB | 11289394 |
| [1728_implementation.py](1728_implementation.py) | Python 3.12 x64 | implementation | Expected O((n + m)L) | AC | 0.109 s | 548 KB | 11289392 |
| [1728_hashing.rs](1728_hashing.rs) | Rust 1.75 x64 | hashing | Expected O((n + m)L) | AC | 0.031 s | 420 KB | 11315666 |

### 其他 Accepted 实现

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1728_implementation.cpp](1728_implementation.cpp) | G++ 13.2 x64 | implementation | O((n + m)L log(n+1)) | AC | 0.015 s | 460 KB | 11325579 |
| [1728_implementation.go](1728_implementation.go) | Go 1.14 x64 | implementation | Expected O((n + m)L) | AC | 0.031 s | 1156 KB | 11289390 |
| [1728_implementation.rs](1728_implementation.rs) | Rust 1.75 x64 | implementation | Expected O((n + m)L) | AC | 0.046 s | 464 KB | 11289397 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1728_hashing_optimized.go](1728_hashing_optimized.go) \* | Go 1.14 x64 | hashing | Expected O((n + m)L) | AC | 0.031 s | 320 KB | 11315884 |
| [1728_hashing_optimized.rs](1728_hashing_optimized.rs) | Rust 1.75 x64 | hashing | O((n + m)CL), C=256 | AC | 0.031 s | 60 KB | 11315888 |
| [1728_implementation_optimized.java](1728_implementation_optimized.java) | Java 1.8 | implementation | Expected O((n + m)L) | AC | 0.093 s | 508 KB | 11327746 |
| [1728_implementation_optimized.py](1728_implementation_optimized.py) | Python 3.12 x64 | implementation | Expected O((n + m)L) | AC | 0.078 s | 824 KB | 11328591 |

\* 已接受；Go无合格数值参考，源码定性批准单独记录，保留旧Go标记。
