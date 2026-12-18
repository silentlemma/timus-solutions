# 1401. 铺满缺少一格的二次幂棋盘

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

把棋盘分成四个相等象限。只有一个含原始或继承的缺格。在中心放一个L形三格骨牌，各覆盖其余三个象限的一格，于是每个象限恰有一格不可用。继续分治，显式栈版本到单格停止，递归版本到二乘二停止。这证明所有合法棋盘均可铺满，且只有原缺格保留零。

每块骨牌取得新编号，最多(4^9−1)/3=87381，所以仅十六位不足。深度优先显式栈保留O(n)个待处理象限。棋盘工作与存储为O(4^n)；n≤9时每个编号最多五位十进制数，固定范围内输出同阶。若编号宽度无界，需额外计入数字位数。

## 优化解法

C++把每格编号拆成低十六位和高八位。静态最大棋盘即使n很小也占768KiB，递归深度O(n)。固定十六KiB输出缓冲分块输出，不保留完整答案字符串。Java同样递归，以StreamTokenizer代替Scanner，通过BufferedWriter复用一个StringBuilder行缓冲。逆序访问象限保留易读栈版的编号，但检查器允许任何合法编号。

Go保留显式栈，将int格改为int32，并通过strconv.AppendInt复用字节切片。Rust使用平坦u32棋盘及递归，二乘二时直接填格。十进制数字写入固定十六KiB字节缓冲，再通过锁定stdout分块输出，避免逐数通用格式化及完整String。Python在评测平台使用四字节array("I")格，直接处理二乘二递归边界，每次只格式化一行，刷新stdout后通过os._exit(0)退出。所有编号在运行时计算，无预生成答案。

记录的C++与Go配对显示时间相同、内存更少，Java与Python两项均改善。Rust与易读基础版显示时间相同、记录内存更少。保留易读基础版；准确编译器、时间、内存与提交编号仅见表格。

## 各语言说明

共享[排名标准](../../RATING_CRITERIA.md)依据源码匹配的真实提交；仅严格低于1024KB时忽略内存。基础教学版不必达到优化目标。Rust基础版超过内存目标，因此仍需达标紧凑实现。

基础C++、Java、Python、Rust保留完整十进制输出，Go流式输出。全部实现保留棋盘；递归Java/Python最多保留一行文本，优化Rust输出有界块，C++使用有界块。固定n≤9时总辅助空间O(4^n)，遍历状态O(n)。C++最大数组固定为512乘512，不随实际小棋盘缩减。不假设铺法唯一。

`tests/test_checker.py`通过独立精确覆盖搜索检查小棋盘铺法、合法重编号与畸形输出；完整语言测试还运行所有给定大棋盘生成用例。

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
| [1401_constructive_optimized.py](1401_constructive_optimized.py) | Python 3.12 x64 | constructive | O(4^n) board work/storage; O(n) recursion | AC | 0.218 s | 2016 KB | 11341192 |
| [1401_constructive_optimized.rs](1401_constructive_optimized.rs) | Rust 1.75 x64 | constructive | O(4^n) | AC | 0.031 s | 1092 KB | 11341148 |
