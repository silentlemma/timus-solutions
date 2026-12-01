# 1864. 在 Den 家聚会

[Timus 1864](https://acm.timus.ru/problem.aspx?space=1&num=1864) · 难度 177 · math

原题为民间流传的题目（由 Daniil Ayzenshteyn 准备），出自 2011 年乌拉尔联邦大学开放团体程序设计锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

**当前源码验证。** 下方当前解法表已将修改后的文件与源码验证通过的Accepted提交关联。此前关于待提交或历史表项的审查记录描述重新提交前的阶段；其中等待Accepted的说明已由本次验证取代。每行的时间和内存均来自该行列出的同一次提交。独立简单版本为便于理解而保留，不作为优化目标。

## 任务

n 个朋友来到 Den 家；第 i 个朋友买了 aᵢ 升果汁，包括 Den 在内的每个人喝得一样多。随后 Den 拿出 100 卢布，支付那些被非购买者喝掉的果汁，在买得比喝得多的朋友之间公平分配。每个朋友向下取整后能得到多少卢布？

时间限制：1.0 秒。内存限制：64 MB。

## 输入

n（2 ≤ n ≤ 100），然后是 a₁, …, aₙ（0 ≤ aᵢ ≤ 100），总和为正。

## 输出

每个朋友得到的卢布数，向下取整。

## 评测方式

仓库测试精确比较输出记号，记号之间的空白分隔不影响结果。

## 样例

### 样例 1

输入：

```
4
9 6 1 4
```

输出：

```
71 28 0 0
```

### 样例 2

输入：

```
2
6 9
```

输出：

```
20 80
```

## 解法

设总量 S，每人包括 Den 喝 c=S/(n+1)。朋友 i 替他人提供 max(0,a_i-c) 升，100卢布按这些正量分配。乘以 n+1 得整数贡献 e_i=max(0,a_i(n+1)-S)，答案 floor(100 e_i/D)，D=sum(e_i)。截断负值前总和为 S>0，故 D≥S>0，无除零。分别向下取整可剩余钱，不应强迫结果总和为100。

简单 C++/Go/Java/Rust 只算一次 S、贡献、公共分母，时间 O(n)，数组/向量与保留输出需 O(n) 辅助空间。简单 Python 在生成器中为每个答案重算 sum(over)，n次长度n的和导致 O(n²)，存储仍 O(n)；保留此正确教学版本。Python 与简单 Rust 整读输入，峰值 O(n+I)，读取 I 字节需 O(I) 时间。数值受题面限制，按固定字长分析。

S≤10000、a_i(n+1)≤10100、每贡献≤10100、D≤(n+1)S≤1010000，分子100 e_i≤1010000，均适合有符号32位，i64也安全。e_i≤D，故输出0..100；零购买及购买恰等于消费都得零。

自制首例 S=20，五个人各喝4，正盈余5和2升，金额 floor(500/7)=71、floor(200/7)=28，另两人零，剩一卢布。次例 S=15，每人5，盈余1和4给20和80。Den 也喝，不能省去他。

## 优化解法

所有紧凑实现保留精确贡献公式。Java 直接 System.in.read() 读数字，无自行实现的词元缓冲，也无 Scanner 正则；bought[] 复用为贡献，金额0..100加分隔符至多4字节，每人4字节的输出数组一次写出。本次仅修正解析注释，可执行记号不变；Accepted11327834及0.093s/368KB属于旧字节，最终字节需新 Accepted。历史无星号行符合共同时间目标，不另设两项第一目标。

C++ 将两个动态向量换成两个固定100项 int 数组。Rust 复用一个固定100项 i64 数组存购买/贡献，通过 C getchar/putchar 输入输出并正常返回，保留安全注释。在记录的 x64 编译器上明确数组800字节加常数状态，固定100人容量下 O(1) 辅助空间、O(n) 时间；不创建长度n的输入/输出 String。

紧凑 Go 用256字节补充缓冲和数字段局部游标，复用购买数组，直接追加数字并完整写出；数组与输出仍 O(n)。两份紧凑 Python 只算一次公共分母，将 O(n²) 降为 O(n)，但数据、输入、输出仍 O(n+I)。较早 PyPy 仅在 os._exit(0) 前刷新 stdout，CPython parsing 刷新 stdout 和 stderr；退出方式不改数学结果，不保证跨平台加速。

历史配对：C++0.015s/192KB→0.015s/104KB；Go0.031s/1116KB→0.015s/804KB；Java0.125s/1720KB→0.093s/368KB；Rust0.031s/236KB→0.046s/48KB。简单 CPython0.093s/412KB→紧凑 PyPy0.140s/212KB同时改变代码与环境，这一配对更慢；另一个紧凑 CPython为0.062s/640KB。Rust也更小但更慢，C++时间持平。保留简单与两种不同 Python 替代。实测改善30%只是历史信息，不是当前准入规则。

## 各语言说明

所有语言采用统一[排名规则](../../RATING_CRITERIA.md)：前十或前15%，自身内存低于1024KB只比时间。精确编译器有1–10条有效他人记录时，按规定用第一/第二/第三参考，以15%和至少一个显示时间刻度代替名次。选样前排除小于0.015s的他人时间，不将其提升到阈值。旧编译器回退须注明。简单文件为清晰保留，不强求快速目标。

C++有59现代对手，两版本时间1/60、内存192/104KB，按时间通过。Go有两个精确对手，第二9276682为0.015s/964KB，界0.031s及需要内存时1108.60KB；简单0.031s/1116KB内存失败，紧凑0.015s/804KB仅需时间通过。Java有58对手，紧凑7/59时间、368KB通过，简单34/59时间、38/59内存、1720KB失败。紧凑Java注释改动需新 Accepted，不能把旧证据移给新字节。

CPython有九个精确对手，第三11089049为0.078s/428KB，界 max(0.08970,0.093)=0.093s；简单0.093s/412KB与紧凑0.062s/640KB都按时间通过。PyPy有十个精确对手，第三10749056为0.109s/292KB，界0.12535s；保留的0.140s/212KB时间失败，内存小仍保留星号。因此语言族由 CPython 覆盖，PyPy替代如实标记。

Rust无现代对手，但有Rust1.25和1.58x64两条旧记录。回退普通时间2/3及3/3均在前十，236/48KB不比较内存。这是旧编译器比较，不是无数据批准或改善30%例外。所有 Accepted 编号与指标配对不变；快照来自不同抓取日期，不虚构统一日期。

## 解答

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1864_math.cpp](1864_math.cpp) | G++ 13.2 x64 | math | O(n) time; O(n) space | AC | 0.015 s | 192 KB | 11304246 |
| [1864_math.go](1864_math.go) | Go 1.14 x64 | math | O(n) time; O(n) space | AC | 0.031 s | 1116 KB | 11290890 |
| [1864_math.java](1864_math.java) | Java 1.8 | math | O(n) time; O(n) space | AC | 0.125 s | 1720 KB | 11290894 |
| [1864_math.py](1864_math.py) | Python 3.12 x64 | math | O(n²) time; O(n+I) space | AC | 0.093 s | 412 KB | 11290893 |
| [1864_math.rs](1864_math.rs) | Rust 1.75 x64 | math | O(n) time; O(n+I) space | AC | 0.031 s | 236 KB | 11304247 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1864_math_optimized.cpp](1864_math_optimized.cpp) | G++ 13.2 x64 | math | O(n) time; O(1) space | AC | 0.015 s | 104 KB | 11307321 |
| [1864_math_optimized.java](1864_math_optimized.java) | Java 1.8 | math | O(n) time; O(n) space | AC | 0.093 s | 364 KB | 11334001 |
| [1864_math_optimized.py](1864_math_optimized.py) \* | PyPy 3.10 x64 | math | O(n) time; O(n+I) space | AC | 0.14 s | 212 KB | 11325076 |
| [1864_math_optimized.rs](1864_math_optimized.rs) | Rust 1.75 x64 | math | O(n) time; O(1) space | AC | 0.046 s | 48 KB | 11325116 |
| [1864_math_parsing_implementation_optimized.py](1864_math_parsing_implementation_optimized.py) | Python 3.12 x64 | math, parsing, implementation | O(n) time; O(n+I) space | AC | 0.062 s | 640 KB | 11329018 |
| [1864_parsing_optimized.go](1864_parsing_optimized.go) | Go 1.14 x64 | parsing | O(n) time; O(n) space | AC | 0.015 s | 804 KB | 11329136 |

\* Accepted；尚未达到 [RATING_CRITERIA.md](../../RATING_CRITERIA.md) 中的排名目标，可继续优化。
