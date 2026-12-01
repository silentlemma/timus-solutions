# 1401. 玩家

[Timus 1401](https://acm.timus.ru/problem.aspx?space=1&num=1401) · 难度 159 · constructive

原题作者 Alex Samsonov，出自 2005 年 10 月 15 日第十二届斯维尔德洛夫斯克州中学生团体程序设计锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

用由三个格子组成的 L 形骨牌铺满去掉一格的 2ⁿ × 2ⁿ 棋盘，1 ≤ n ≤ 9。输出棋盘：
被去掉的格子为 0，其余每格为覆盖它的骨牌编号，编号从 1 到 (4ⁿ − 1) / 3；若无法
铺满则输出 -1。

时间限制：2 秒。内存限制：64 MB。

## 输入

n，然后是被去掉格子的行 x 和列 y，1 ≤ x, y ≤ 2ⁿ；左上角的格子是 (1, 1)。

## 输出

2ⁿ 行，每行 2ⁿ 个数。任何铺法都被接受。

## 评测方式

语义检查器按行序读取恰好 4ⁿ 个整数词元，忽略空白。仅移除格为 0；每个标签 1..(4ⁿ−1)/3 恰出现三次，三格在 2×2 方块内组成 L。接受标签置换及其他合法铺法。总存在铺法，因此拒绝 −1。

## 样例

### 样例 1

输入:

```
2
2 3
```

输出:

```
2 2 3 3
2 1 0 3
4 1 1 5
4 4 5 5
```

## 解法

总能铺满，方法是对半分。把棋盘分成四个象限，被去掉的格子位于其中一个。在棋
盘中心周围、属于另外三个象限的三个格子上放一块骨牌。这样每个象限都是恰有一
个格子已被占用的 2ⁿ⁻¹ × 2ⁿ⁻¹ 棋盘，即同一个问题，而 1 × 1 的棋盘无需处理。解
答用栈代替递归保存待处理的正方形及其已占用的格子，并按放置顺序给骨牌编号。
`O(4ⁿ)`。

注意事项：

- 答案永远不会是 -1；
- 512 × 512 的棋盘要输出 262 144 个数，所以输出使用缓冲（生成
  测试）。

测试由检查程序判定：要求只有被去掉的格子为 0，且 1 到 (4ⁿ − 1) / 3 的每个数恰
好出现在构成 2 × 2 方块内 L 形的三个格子上。

## 优化解法

`1401_constructive_optimized.py`. 保留递归三格骨牌铺法及 array("I") 行；n<=9 时 4 字节单元可存最大编号 87381。专门的 side==2 分支直接写三个格子，保留真实或继承的缺口。大方块按逆象限顺序递归，编号与教学栈版本一致。棋盘工作和存储 O(4^n)，递归深度 O(n)，输出最多保留一行十进制文本。main 内刷新后 os._exit(0)。本次比旧优化运行更快但内存更多；每次运行保持自己的时间内存配对。

精确源代码 Python 3.12 x64 Accepted #11327426：0.218 s / 2004 KB。2026-11-20 保存的编译器组比较：时间 19/157、内存 2/157。内存达到 1024 KB 时严格收录要求时间和内存均达标：前十或前 15%，相同指标共享名次，百分比名额向上取整。当前两项均通过前15%门槛24，无星号的行正确，没有单独第一名目标。此前记录的优化运行 #11307190（Python 3.12 x64）为 0.312 s / 1744 KB，是独立历史指标对，并非本源代码的当前测量。保留教学版不变。

- `1401_constructive_optimized.py`: 0.218 s / 2004 KB; 保留教学基础版 `1401_constructive.py`: 0.375 s / 10628 KB.

C++ 修订版保留递归铺砖与逆序象限访问，因此砖块编号不变。每个编号拆成低 16 位和高 8 位单元，替代 32 位 int。最大编号 87381 可用 24 位表示，512 × 512 棋盘占 768 KiB。固定 16 KB 数字输出缓冲区用有界块输出替代基础版构造完整十进制字符串及单次 fputs。时间和棋盘存储仍为 O(4^n)，递归深度 O(n)。

精确源代码的 Accepted（G++ 13.2 x64, #11326640: 0.031 s / 888 KB）；教学基础版 `1401_constructive.cpp`: 0.031 s / 3760 KB。此前优化版的测量为 0.093 s / 1128 KB。在保存的 2026 年 11 月 20 日比较中，时间名次为 53/427，内存名次为 2/427；内存低于 1 MiB 时规则仅评估时间排名。

优化的 Go 解法用 `int32` 格子代替 64 位的 `int` 存放棋盘，因为骨牌编号至多为
(4⁹ − 1) / 3 = 87 381，这使棋盘内存减半；每个数用 `strconv.AppendInt` 格式化到
同一个反复使用的字节切片中，而不是为每个格子创建一个字符串：
{1401_constructive_optimized.go}。

优化的 Java 解法用递归代替为每个方块往栈里压一个 `Square` 对象：每次调用放好一个
方块的那块骨牌，再进入它的四个子方块，递归深度至多 n ≤ 9；子方块按相反顺序访问，
因此骨牌编号与用栈时相同。输入用 `StreamTokenizer` 而不是 `Scanner` 读取，棋盘通
过 `BufferedWriter` 逐行输出，每行复用同一个 `StringBuilder`，而不是先拼出整个输
出：{1401_constructive_optimized.java}。

优化的 Rust 解法用同样的方法构造棋盘，但把数直接写入 `BufWriter`，而不是先把整个
棋盘格式化成一个约 1.5 MB 的 `String`：{1401_constructive_optimized.rs}。

### 实测改进

以下成对测量描述历史观察到的变化，不是改善准入规则。保留有用基础源代码。负的降低比例表示开销增加；当前准入按语言说明中的统一标准。

- `1401_constructive_optimized.cpp`：时间减少 +0.00%；内存减少 +76.38%；基础版：`1401_constructive.cpp`。

- `1401_constructive_optimized.go`: 时间降低 +0.00%; 内存降低 +54.86%; 基础版本: `1401_constructive.go`.

- `1401_constructive_optimized.java`: 时间降低 +38.42%; 内存降低 +57.07%; 基础版本: `1401_constructive.java`.

- `1401_constructive_optimized.rs`: 时间降低 -48.39%; 内存降低 +72.59%; 基础版本: `1401_constructive.rs`.

## 各语言说明

简单版本存储 4ⁿ 格棋盘及 O(n) 活跃显式 DFS 栈。n≤9、标签≤87381 时位数有界，C++/Java/Python/Rust 保留的完整十进制输出同为 O(4ⁿ) 字符；简单 Go 用有界 bufio.Writer 流式输出。棋盘/输出辅助空间 O(4ⁿ)，完整读取的解析器另需输入字节。简单 C++ 拼接一条字符串并仅调用一次 fputs，优化版用16KiB缓冲分块。优化 Java/Python 保留一行十进制输出，Rust 通过 BufWriter 写出；递归 C++/Java/Python 至多 O(n) 层。

统一[标准](../../RATING_CRITERIA.md) 仅严格小于1024KB不比较内存，恰好1024KB须两项。排除快于0.015s的对手，仅自己的时间取下限。优化 Python #11327426、0.218s/2004KB，两项19/157、2/157通过百分位门槛24；旧#11307190为独立历史对。优化 C++888KB仅时间53/427通过门槛65。Go有七个相同编译器对手，第三参考限额0.12535s/6509KB，两版通过。优化Java两项6/583、1/583通过。优化Rust0.046s/1172KB通过一个精确对手的0.062s/1527.20KB限额，简单基础内存不通过。保留有意义的简单版及所有成对测量。

## 解答

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1401_constructive.cpp](1401_constructive.cpp) | G++ 13.2 x64 | constructive | O(4^n) | AC | 0.031 s | 3760 KB | 11286021 |
| [1401_constructive.go](1401_constructive.go) | Go 1.14 x64 | constructive | O(4^n) | AC | 0.031 s | 4732 KB | 11286022 |
| [1401_constructive.java](1401_constructive.java) | Java 1.8 | constructive | O(4^n) | AC | 0.203 s | 13044 KB | 11286024 |
| [1401_constructive.py](1401_constructive.py) | Python 3.12 x64 | constructive | O(4^n) | AC | 0.375 s | 10628 KB | 11286023 |
| [1401_constructive.rs](1401_constructive.rs) | Rust 1.75 x64 | constructive | O(4^n) | AC | 0.031 s | 4276 KB | 11286025 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1401_constructive_optimized.cpp](1401_constructive_optimized.cpp) | G++ 13.2 x64 | constructive | O(4^n) | AC | 0.031 s | 888 KB | 11326640 |
| [1401_constructive_optimized.go](1401_constructive_optimized.go) | Go 1.14 x64 | constructive | O(4^n) | AC | 0.031 s | 2136 KB | 11305934 |
| [1401_constructive_optimized.java](1401_constructive_optimized.java) | Java 1.8 | constructive | O(4^n) | AC | 0.125 s | 5600 KB | 11305935 |
| [1401_constructive_optimized.py](1401_constructive_optimized.py) | Python 3.12 x64 | constructive | O(4^n) board work/storage; O(n) recursion | AC | 0.218 s | 2004 KB | 11327426 |
| [1401_constructive_optimized.rs](1401_constructive_optimized.rs) | Rust 1.75 x64 | constructive | O(4^n) | AC | 0.046 s | 1172 KB | 11307191 |
