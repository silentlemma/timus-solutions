# 1868. 按十二个排名名称评估奖牌预测

[Timus 1868](https://acm.timus.ru/problem.aspx?space=1&num=1868) · 难度 158 · implementation

原题作者 Denis Dublennykh，出自 2011 年乌拉尔联邦大学开放团体程序设计锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

按名次给出十二个队名：前四金牌，中间四银牌，最后四铜牌。每位预测者提交互不矛盾的“名称—奖牌”断言，也可提到榜外队伍。仅当完整区分大小写的名称与奖牌均相符时计一分。每位最高分预测者获五美元，求总支出；所有人零分时也按最高分并列处理。

时间限制：1.0秒。内存限制：64MB。

## 输入

从第一名到第十二名的十二个队名，然后是 n（1 ≤ n ≤ 100）和 n 份预测。每份预测先给
出猜测数 kᵢ，接着 kᵢ 行 "队名 : 奖牌"，奖牌为 "gold"、"silver" 或 "bronze"。任何
预测都不会给一支队两枚奖牌，也不会把同一种奖牌给超过四支的队。队名由 1 到 30 个
拉丁字母、下划线、点和逗号组成。每个队名、每个数和每条猜测各占一行。

## 输出

一个整数：总支出的美元数。

## 评测方式

仓库测试精确比较一个整数答案记号；前后空白可以不同，其他整数、浮点记法、多余记号或空输出均失败。不使用浮点容差或自定义检查器。

## 样例

### 样例 1

输入：

```
North_A
North_B
North_C
North_D
East_A
East_B
East_C
East_D
West_A
West_B
West_C
West_D
3
3
North_A : gold
East_A : silver
West_A : bronze
4
North_B : gold
East_C : silver
West_D : bronze
Other : gold
3
North_C : silver
East_B : gold
Other : bronze
```

输出：

```
10
```

## 解法

名次1–4对应 gold，5–8为 silver，9–12为 bronze。只有完整区分大小写的队名和奖牌都匹配实际获奖者才得分；未知队伍、错误奖牌均为零。给得分最高的每位预测者付5美元。全零时所有 n 人都获奖。

定义 k_i 为第 i 份猜测数，k=max(k_i)，K=sum(k_i)，I为输入字节数。每种奖牌最多四个、每队最多一枚，故0≤k_i≤12。即便 K=0，仍须读 n 个标题。所有版本时间 O(I+n+K)：仅十二个获奖者、队名最多30字符，树查询、有限哈希冲突扫描、十二名线性比较在此均有常数界。单写 O(nk) 不定义 k，也遗漏空预测的工作。

简单 C++/Go流读记号但保存 n 个得分，辅助 O(n) 加十二短名。简单 Java将全部行连入 StringBuilder，再转换全文并创建一个 StringTokenizer，不是每行一个。简单 Python分割全部输入，简单 Rust保存完整 String；这三者峰值 O(n+I)，含得分、输入或记号。

自编样例得分为3,3,0，两人各得五美元，共10。最后一个预测含错误奖牌与榜外队伍。名称可以只有标点，匹配区分大小写；奖牌由名次而非字母顺序决定。分数0..12，获奖人数1..100，支出5..500，普通整数足够。

## 优化解法

保留紧凑版在线维护最佳分数及赢家数：更高分重置为一，等分加一。初始best=0也正确处理全零平局。易读分数列表版保留。

Java用1024字节可补充ASCII缓冲代替基础版完整StringBuilder输入及单一StringTokenizer，仍有十二名称HashMap、完整字符串比较和短String词元。C++存十二个31字节名称、当前名称31及奖牌7缓冲，以scanf30/6和strcmp直接扫描十二名称；固定名称长度下活跃算法空间有界。

保留字节Python完整读入并切分输入，用字节字典键在线计赢家。空间O(I+1)，不是常数；os._exit(0)前刷新stdout和stderr。C++配对时间相同、内存更少；字节Python更快但内存更多，两条Python记录均低于1024KB。Java可补充解析器减少保留输入，实际配对指标见表。

易读Rust已经满足正式目标。逐行适配版当前匹配源码记录更慢，连同完整修正注释及自身提交转入私有归档，不提供不同评分算法。所有易读版本保留。

## 各语言说明

易读Go、Python、Rust已按共享[排名标准](../../RATING_CRITERIA.md)覆盖各族，无需相同优化副本。紧凑C++及所选Java解析器提供相应快速路径，基础Java保留教学。严格低于1024KB才忽略内存，否则两项均需达标。

Python记录对应CPython3.12而非PyPy；字节版保留完整切分输入，O(I+1)。基础Rust保存全部输入及分数向量，O(I+n)。紧凑C++/Java保留有界名称/映射、当前断言、在线计数及固定缓冲；Java仍分配短字符串。其注释现区分单条断言与完整预测。表中每对指标均属于该行精确源码的真实Accepted。

## 解答

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1868_implementation.cpp](1868_implementation.cpp) | G++ 13.2 x64 | implementation | O(I+n+K) time; O(n) space | AC | 0.015 s | 440 KB | 11304080 |
| [1868_implementation.go](1868_implementation.go) | Go 1.14 x64 | implementation | O(I+n+K) time; O(n) space | AC | 0.015 s | 1220 KB | 11290927 |
| [1868_implementation.java](1868_implementation.java) | Java 1.8 | implementation | O(I+n+K) time; O(n+I) space | AC | 0.093 s | 1196 KB | 11290930 |
| [1868_implementation.py](1868_implementation.py) | Python 3.12 x64 | implementation | O(I+n+K) time; O(n+I) space | AC | 0.078 s | 692 KB | 11290928 |
| [1868_implementation.rs](1868_implementation.rs) | Rust 1.75 x64 | implementation | O(I+n+K) time; O(n+I) space | AC | 0.015 s | 536 KB | 11290931 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1868_implementation_optimized.cpp](1868_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(I+n+K) time; O(1) space | AC | 0.015 s | 108 KB | 11305924 |
| [1868_implementation_optimized.java](1868_implementation_optimized.java) | Java 1.8 | implementation | O(I+n+K) time; O(1) space | AC | 0.093 s | 944 KB | 11341153 |
| [1868_implementation_parsing_optimized.py](1868_implementation_parsing_optimized.py) | Python 3.12 x64 | implementation, parsing | O(I+n+K) time; O(I+1) space | AC | 0.062 s | 912 KB | 11329012 |

