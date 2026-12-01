# 2142. 用双色地支付红色、蓝色和任意法力

[Timus 2142](https://acm.timus.ru/problem.aspx?space=1&num=2142) · 难度 127 · greedy

原题作者 Valentin Zuev，出自 2019 年乌拉尔团队程序设计竞赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

有 A 块红色地、B 块蓝色地和 C 块双色地；每块地产生一点法力，双色地可以选择产生红色或蓝色。一个法术需要 X 点红色法力、Y 点蓝色法力，以及另外 Z 点任意颜色的法力。判断这些地是否足够。时间限制 1 秒，内存限制 256 MB。

## 输入

第一行有三个整数 A、B、C；第二行有三个整数 X、Y、Z。每个值均在0..10⁹内（含端点）。每块地最多提供一点法力，不同双色地可各自选择颜色。

## 输出

能支付法术时输出 "It is a kind of magic"，否则输出 "There are no miracles in life"。

## 评测方式

仓库测试比较完整输出文本，仅忽略末尾空白。应保留有意义的空格、换行、大小写及标点。

## 样例

### 样例 1

输入：

```
2 1 3
3 2 1
```

输出：

```
It is a kind of magic
```

### 样例 2

输入：

```
2 1 2
3 1 2
```

输出：

```
There are no miracles in life
```

## 解法

红色地应当先支付红色法力，蓝色地先支付蓝色法力，因为任意颜色的部分用什么地都能付。它们付不起的部分 max(0, X − A) + max(0, Y − B) 必须由双色地来付。此后剩下的每块地，不论种类，都能支付 Z 点任意颜色法力，所以第二个条件是 A + B + C ≥ X + Y + Z。两者合起来是充要条件。和可达 3 · 10⁹，超出有符号 32 位整数。

自编样例1用两块双色地分别补一点红色与蓝色缺口，最后一块支付 Z=1，共恰好六点法力。样例2虽能用一块双色地补红色，但5块地无法支付总费用6。只满足颜色不足以保证可行。

六个不超过10⁹的数使算术时间和状态均为 O(1)。令 I 为输入字节数，完整时间 O(I+1)，与表一致；规范两行输入至多66字节。C++/Go/Java在固定词元长度下使用有界流式缓冲；优化Go有两个4096字节数组。简单Python暂存输入行，最长行W时峰值 O(W)。两个Rust版本保留完整String，O(I)字节；优化Python完整读取并split，峰值 O(I)。规范合法字段下均为 O(1)。和可达3·10⁹，超出有符号32位范围；long long/int64/long/i64及Python精确整数安全。

## 优化解法

九个Accepted源码均逐字节不变，保留五个简单实现。优化Go实际使用可移植的os.Stdin.Read/os.Stdout.Write、两个4096字节数组及直接十进制解析，缓冲重置前重复处理部分写入。Go配对：0.031秒/1088KB →0.031秒/840KB。

优化[Java源码](2142_greedy_optimized.java)从System.in直接读六个非负数，替代Scanner，保持long算术。配对0.125秒/1560KB →0.109秒/364KB，时间减少12.80%、内存减少76.67%。这些是观测，不是另一套资源改善准入规则，也不是所有环境的保证。

优化Python读取全部输入，打印后仅显式刷新STDOUT，再调用os._exit(0)。其Accepted#11324931为PyPy3.10：0.125秒/208KB；基础CPython3.12为0.078秒/416KB。不同解释器的配对不能证明退出方式使程序加速；保存记录中基础版更快且已覆盖Python。优化Rust直接把十进制词元转成i64，通用解析器含负数分支，但合法输入非负；两个版本都保留全部输入。Rust配对：#11304056为0.046秒/228KB →#11328634为0.015秒/196KB。保留不同实现及未达标PyPy星号。

## 各语言说明

统一[评级规则](../../RATING_CRITERIA.md)：各语言族普通前10或前15%，并列共享名次、百分比向上取整。完全相同编译器有1–10条他人提交时，第1/2/3条参考值加15%且至少一个显示刻度替代名次。我们的内存<1024KB仅比较时间，否则两项都须通过。选择样本前排除本作者和快于0.015秒的他人记录，仅对我们的更短时间设下限。11月18日快照为历史证据，不是额外首名、30%改善或ID/日期门槛。

C++基础124KB时间1/160通过。Go恰有11条1.14对手，适用普通名次：优化840KB时间5/12通过；基础1088KB时间5/12、内存11/12未同时通过。Java优化364KB时间3/69通过；基础1560KB时间13/69、内存15/69保留教学。Python基础416KB时间5/79通过；带星PyPy208KB时间66/79未通过，即使内存1/79，单凭内存不能准入。Rust恰有两条1.75对手，第2条#11187932为0.015秒/476KB，时间上限0.031秒；我们两行内存均<1024KB，优化0.015通过，基础0.046时间不通过。C++/Python基础版已覆盖快速集合，无须复制；Go/Java/Rust有独立达标优化版。不需无对手例外或新增人工审核。

## 解答

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2142_greedy.cpp](2142_greedy.cpp) | G++ 13.2 x64 | greedy | O(I+1) | AC | 0.015 s | 124 KB | 11294928 |
| [2142_greedy.go](2142_greedy.go) | Go 1.14 x64 | greedy | O(I+1) | AC | 0.031 s | 1088 KB | 11294929 |
| [2142_greedy.java](2142_greedy.java) | Java 1.8 | greedy | O(I+1) | AC | 0.125 s | 1560 KB | 11304055 |
| [2142_greedy.py](2142_greedy.py) | Python 3.12 x64 | greedy | O(I+1) | AC | 0.078 s | 416 KB | 11294930 |
| [2142_greedy.rs](2142_greedy.rs) | Rust 1.75 x64 | greedy | O(I+1) | AC | 0.046 s | 228 KB | 11304056 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2142_greedy_optimized.java](2142_greedy_optimized.java) | Java 1.8 | greedy | O(I+1) | AC | 0.109 s | 364 KB | 11304424 |
| [2142_greedy_optimized.go](2142_greedy_optimized.go) | Go 1.14 x64 | greedy | O(I+1) | AC | 0.031 s | 840 KB | 11328343 |
| [2142_greedy_optimized.py](2142_greedy_optimized.py) \* | PyPy 3.10 x64 | greedy | O(I+1) | AC | 0.125 s | 208 KB | 11324931 |
| [2142_greedy_optimized.rs](2142_greedy_optimized.rs) | Rust 1.75 x64 | greedy | O(I+1) | AC | 0.015 s | 196 KB | 11328634 |

\* Accepted；尚未达到 [RATING_CRITERIA.md](../../RATING_CRITERIA.md) 中的排名目标，可继续优化。
