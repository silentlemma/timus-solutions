# 1731. 莳萝

[Timus 1731](https://acm.timus.ru/problem.aspx?space=1&num=1731) · 难度 106 · constructive

原题作者 Eugene Kurpilyansky（由 Sofia Tekhazheva 准备），出自 2009 年乌拉尔地区程序设计团队竞赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

时间限制：0.5 秒。内存限制：64 MB。

为 n 箱第一种莳萝和 m 箱第二种莳萝选定质量——互不相同、不超过 10⁹ 的正整数——使得无法给两位邻居各送一箱每种莳萝且总质量相等。

## 输入

一行包含两个以空格分隔的整数 n 和 m（2 ≤ n, m ≤ 50）。

## 输出

一行 n 个第一种的质量，下一行 m 个第二种的质量。任何符合要求的质量都可以。

## 评测方式

仓库使用语义检查器，接受满足以下条件的任意输出。 仓库检查器要求恰好两行，分别有 n 和 m 个整数质量。全部 n+m 个质量须互异且在 [1,10^9] 内，全部 n*m 个跨组和也须互异。构造总存在，不接受失败信息。

检查两行前会去掉首尾空白及空行；多余内部行、缺少/多余数值拒绝。检查器按输入重新计算，不读取参考输出文件；允许其他有效构造及行内排列。

## 样例

### 样例 1

输入：

```
3 4
```

输出：

```
1 2 3
4 7 10 13
```

## 解法

两份礼物 a + b 和 a′ + b′ 没有共同的箱子；而有共同箱子的两个和本来就不同，因为所有质量互不相同。
所以条件就是全部 n·m 个和 a_i + b_j 互不相同。

取 a_i = i（i = 1..n），b_j = (j + 1)·n + 1（j = 0..m − 1）。于是 a_i + b_j = (j + 1)·n + 1 + i，
由于 i 取遍 1..n，这个和同时确定 i 和 j，就像 n 进制数确定末位和其余部分一样。所有质量互不相同，最大不到 3000。`O(n + m)`。

质量至多 n·m+1≤2501，十进制位数有界。 各实现时间 O(n+m)，输出 n+m 个值已需要该时间。

保留实现的空间（包括输入与输出）：Go/Rust/Python (基础版): `O(I+n+m)`; Java (所有保留版本): `O(I+n+m)`; C++ (所有保留版本): `O(1)`; Rust (单独保留的替代版): `O(1)`. 这里I为输入字节数，N/n为元素数，D为上文定义的数字位数或不同名字数，L为相应文本/行长度，B为固定I/O缓冲或最长词元缓冲。规范且有界的字段可使输入项为常量。数学算法及表格时间界保持不变。

自编样例输出 1 2 3 与 4 7 10 13，礼物和占据四段不交区间：5..7、8..10、11..13、14..16。

注意事项：

- 答案总是存在，所以永远不输出 "It is a lie!"；
- 第二种不能与第一种的质量重复，所以从大于 n 开始。

检查程序验证数量、范围、互不相同以及所有和都不同。

## 优化解法

优化的 C++ 解法用 `scanf` 而不是 `std::cin` 读取 n 和 m，因此程序完全不引入
`iostream`；质量的输出方式不变：C++ 优化版。

优化 Java 直接从 System.in 逐位读取 n 和 m，而不构造 Scanner。构造方法和输出组装保持不变，不声称单独测量过 Scanner 初始化成本。

### 实测改进

- C++ 优化版: 时间降低 +0.00%; 内存降低 +67.02%; 基础版本: C++ 基础版.

- Java 优化版: 时间降低 +45.61%; 内存降低 +76.20%; 基础版本: Java 基础版.

Rust 优化版. 保留第一类质量 1..n，第二类 j*n+1（j=1..m）。第一组均小于第二组；相邻第二类质量对应的和占据互不相交的 n 值区间，因此礼物总质量各不相同。n,m<=50 时最大质量为 2501。以 O(n+m) 次有界数字操作输出所需两行。 生成一个质量即输出，去掉两个 Vec<String> 集合及整行拼接。额外状态 O(1)。 Rust 版本通过 C 运行库读写，不保留解码后的输入 String，也不构造格式化的输出 String。保留简单版本及其 Accepted。

与 Rust 基础版 相比：时间 0.046 s → 0.031 s；内存 220 KB → 56 KB。

以下版本使用统一的[排名标准](../../RATING_CRITERIA.md)，并具有精确源码的 Accepted 证据。此前的性能讨论记录历史提交及快照，不构成另一套现行准入规则。有意义的简单版本及此前不同的实现均保留。

Go 优化版. 保留原有算法和边界处理，用数字及词元转换和可复用输出缓冲区替代 fmt。整个输入保存在字节缓冲区中，以存储输入的空间换取较少的通用输入输出开销。

Go 仍保留两组 []string 和连接行；复用字节输出缓冲并不等于常数空间流式输出。

## 各语言说明

各语言都遵循统一[排名标准](../../RATING_CRITERIA.md)：适用指标前 10 或前 15%；我们的内存小于 1024 KB 时只看时间。同一精确编译器有 1–10 个对手时，稀疏参考规则替代普通名次。排除对手低于 0.015 s 的时间，不向上钳制；相对时间限与一个刻度限取较大者。不采用其他语言必须第一或改进 30% 即准入的旧规则；合格基础版无需复制。

易读基础实现已为 Python 提供满足标准且源代码已验证的语言族覆盖，因此这些语言族不需要额外快速文件。表格保留每个剩余实现自己的Accepted及成对测量。

## 解答

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1731_constructive.cpp](1731_constructive.cpp) | G++ 13.2 x64 | constructive | O(n + m) | AC | 0.015 s | 376 KB | 11304041 |
| [1731_constructive.go](1731_constructive.go) | Go 1.14 x64 | constructive | O(n + m) | AC | 0.046 s | 1104 KB | 11289416 |
| [1731_constructive.java](1731_constructive.java) | Java 1.8 | constructive | O(n + m) | AC | 0.171 s | 1580 KB | 11289419 |
| [1731_constructive.py](1731_constructive.py) | Python 3.12 x64 | constructive | O(n + m) | AC | 0.093 s | 416 KB | 11289417 |
| [1731_constructive.rs](1731_constructive.rs) | Rust 1.75 x64 | constructive | O(n + m) | AC | 0.046 s | 220 KB | 11304042 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1731_constructive_optimized.cpp](1731_constructive_optimized.cpp) | G++ 13.2 x64 | constructive | O(n + m) | AC | 0.015 s | 124 KB | 11304262 |
| [1731_constructive_optimized.java](1731_constructive_optimized.java) | Java 1.8 | constructive | O(n + m) | AC | 0.093 s | 376 KB | 11304040 |
| [1731_constructive_optimized.rs](1731_constructive_optimized.rs) | Rust 1.75 x64 | constructive | O(n+m) | AC | 0.031 s | 56 KB | 11325108 |
| [1731_constructive_optimized.go](1731_constructive_optimized.go) | Go 1.14 x64 | constructive | O(n + m) | AC | 0.031 s | 972 KB | 11328592 |
