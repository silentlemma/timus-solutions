# 1868. 预测竞赛

[Timus 1868](https://acm.timus.ru/problem.aspx?space=1&num=1868) · 难度 158 · implementation

原题作者 Denis Dublennykh，出自 2011 年乌拉尔联邦大学开放团体程序设计锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

世界总决赛上前四名获得金牌，接下来四名获得银牌，再接下来四名获得铜牌。几位老将做了形如"X 队获得 Y 种奖牌"的预测，Vadik 给猜对次数最多的每位老将付五美元。已知按名次排列的十二支获奖队伍和全部预测，Vadik 要付多少钱？

时间限制：1.0 秒。内存限制：64 MB。

## 输入

从第一名到第十二名的十二个队名，然后是 n（1 ≤ n ≤ 100）和 n 份预测。每份预测先给
出猜测数 kᵢ，接着 kᵢ 行 "队名 : 奖牌"，奖牌为 "gold"、"silver" 或 "bronze"。任何
预测都不会给一支队两枚奖牌，也不会把同一种奖牌给四支以上的队。队名由 1 到 30 个
拉丁字母、下划线、点和逗号组成。每个队名、每个数和每条猜测各占一行。

## 输出

Vadik 支付的美元数。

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

固定十二名且长度最多30时，紧凑 C++/Java 活跃算法存储 O(1)，仅当前猜测、最高分、胜者数及有限缓冲/映射。逐行 Python/Rust保存十二名与当前/复用行，最大行长 B 时 O(B+1)；标准猜测行含换行最多40字节。字节 Python仍整读并分割全部输入，总空间 O(I+1)，不能称常数输入内存。紧凑版本均不保留 n 项得分表。

已有自制样例得分是3、3、0，不是三人相同。前两人获奖，共10美元；第三人奖牌猜错并含未获奖队伍。队名可仅含标点，大小写敏感；奖牌按名次不是字母序。得分0..12、胜者1..100、支付5..500，普通整数安全。

## 优化解法

紧凑 Java 用1024字节 ASCII补充缓冲直接读记号，替代简单版的整份 StringBuilder和唯一 StringTokenizer。仍用十二项 HashMap与完整字符串比较，在线维护最高分及人数。短 token String依然分配，不能称无分配解析。新最高分将人数置1，同分加1。其他紧凑端同此不变式；best=0起始也正确处理空预测的零分平局。

紧凑 C++用十二个31字节 char数组及31/7字节猜测/奖牌缓冲，scanf限宽30/6，以 strcmp最多比较十二名，替代有序映射。紧凑 Rust复用一条 String，Vec拥有十二队名，.any()直接扫描，不是固定栈数组。文本 Python readline()加十二项字典。这些均避免全文记号表及 n 得分。字节 Python虽用 bytes键和在线计分，仍保留完整分割输入；独立入口在 os._exit(0)前刷新 stdout及stderr，改变结束方式而不改匹配或渐近工作。

历史配对：C++0.015s/440KB→0.015s/108KB；Rust0.015s/536KB→0.015s/212KB；Java0.093s/1196KB→0.078s/956KB。旧逐行 CPython0.093s/400KB比基础0.078s/692KB更小但更慢；另一字节 CPython0.062s/912KB在记录配对中更快但更大。不能推断通用加速或另设30%准入。保留所有简单及不同紧凑版本，所有源码字节和 Accepted指标配对不变。

## 各语言说明

统一[排名标准](../../RATING_CRITERIA.md)：前十或前15%，内存低于1024KB只比时间。同一精确编译器有1–10个有效对手时，用规定第一/第二/第三参考及15%与至少一个显示时间刻度代替名次。选样前排除快于0.015s的他人记录，注明旧编译器回退。无前30%、单独第一名或基础改进30%规则。

C++现代样本74对手，两版时间1/75、440/108KB按时间通过。Go唯一精确对手9217640为0.062s/1300KB，界0.078s/1495KB，未变基础0.015s/1220KB两项通过，不需要复制优化文件。Java56现代对手，简单时间6/57但内存23/57、1196KB失败，紧凑2/57、956KB按时间通过。

CPython八个精确对手，第三11125178为0.062s/832KB，界 max(0.07130,0.078)=0.078s。基础0.078s/692KB及字节0.062s/912KB通过；逐行0.093s/400KB失败，保留星号。普通语言族7/22不能覆盖精确编译器小样本规则。三份 Accepted都为CPython3.12，不是PyPy。

Rust无现代对手，但有Rust1.25与1.58x64两条历史记录。普通回退两版时间1/3、536/212KB均通过。小内存只是不比较，不是记为零。抓取日期不同，旧编译器比较明确注明。旧改进百分比只描述历史同次指标对，不代替现行准入，也不证明所有紧凑版本达标。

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
| [1868_implementation_optimized.py](1868_implementation_optimized.py) \* | Python 3.12 x64 | implementation | O(I+n+K) time; O(B+1) space | AC | 0.093 s | 400 KB | 11305927 |
| [1868_implementation_optimized.rs](1868_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(I+n+K) time; O(B+1) space | AC | 0.015 s | 212 KB | 11305928 |
| [1868_implementation_optimized.java](1868_implementation_optimized.java) | Java 1.8 | implementation | O(I+n+K) time; O(1) space | AC | 0.078 s | 956 KB | 11326969 |
| [1868_implementation_parsing_optimized.py](1868_implementation_parsing_optimized.py) | Python 3.12 x64 | implementation, parsing | O(I+n+K) time; O(n+I) space | AC | 0.062 s | 912 KB | 11329012 |

\* Accepted；尚未达到 [RATING_CRITERIA.md](../../RATING_CRITERIA.md) 中的排名目标，可继续优化。
