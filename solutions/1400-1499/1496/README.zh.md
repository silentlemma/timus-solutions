# 1496. 重复出现的队名

[Timus 1496](https://acm.timus.ru/problem.aspx?space=1&num=1496) · 难度 49 · implementation

原题作者 Sergey Pupyrev，出自 2006 年 10 月 14 日第十三届斯维尔德洛夫斯克州中学生团体程序设计锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

比赛最后 10 分钟收到 N 次提交（0 ≤ N ≤ 100），每次来自一个由至多 30 个小写字母和数
字组成名字的队伍。按任意顺序输出所有提交超过一次的队伍。

时间限制：1 秒。内存限制：64 MB。

## 输入

第一行是 N。接下来 N 行每行一个队名，长度不超过 30，仅使用 a–z 和 0–9。

## 输出

提交多于一次的队伍，每行一个。

## 检查

仓库检查器按空白分割输出中的队名，并把集合与应有的重复队名比较。每个需要的名字必须恰出现一次；重复、缺失及额外名字均被拒绝。顺序及空白布局不限。没有重复队伍时允许空输出。

## 样例

### 样例 1

输入:

```
8
alpha
beta
alpha
gamma
beta
beta
delta
alpha
```

输出:

```
alpha
beta
```

## 解法

统计每支队伍的提交次数，每个次数大于一的名字恰输出一次。无需保持首次出现顺序，但这样可让输出稳定。C++ 计数文件使用有序 map，其他计数实现使用哈希表。下文分别给出详细的时间和空间界。

令 L <= 30 为最大队名长度、D <= N 为不同队伍数、I 为输入字节数。

保留实现的空间（包括输入与输出）：C++/Go/Java/Python/Rust (基础版): `O(D*L+I+N)`; 优化 Go：`O(N*Lmax+B)`，其中映射按 N 次提交预留容量，Lmax=30 为固定键宽，B 为固定输入输出缓冲；实际只填入 D 个键；优化 C++：`O(D*L+L)`；优化 Java：`O(D*L+L+B)`。C++立即输出重复名字；Java为每个不同队伍至多保留一条答案。这里L是最长名字长度，D是不同队伍数。 这里I为输入字节数，N/n为元素数，D为上文定义的数字位数或不同名字数，L为相应文本/行长度，B为固定I/O缓冲或最长词元缓冲。规范且有界的字段可使输入项为常量。数学算法及表格时间界保持不变。

名字长度L<=30时，有序映射计数为O(N*L*log(N+1))。普通哈希操作下期望O(N*L)，不作碰撞假设的保守上界为O(N^2*L)；这不等于已证明某种对抗性失败。

注意事项：

- 提交了很多次的队伍也只输出一次（测试 01）；
- 队名是文本，所以 "0" 和 "00" 是不同的队伍（测试 04）；
- 没有重复的队伍时输出为空（测试 02、03、05）。

## 优化解法

优化解法（C++、Java）不保存首次出现的顺序：一读到某队的第二次提交，该队就加入答
案。C++ 立即输出该队；Java 把它追加到 `StringBuilder` 中，最后一次性输出整个答
案。输出顺序与简单解法不同，题目允许这样做。

优化 C++ 用 `scanf` 将名字读入 31 字节缓冲，代替 `iostream`。优化 Java 读取 256 字节块，手工分离每个至多 30 字符的队名，代替 `Scanner`。

以下版本使用统一的[排名标准](../../RATING_CRITERIA.md)，并具有精确源码的 Accepted 证据。此前的性能讨论记录历史提交及快照，不构成另一套现行准入规则。有意义的简单版本及此前不同的实现均保留。

Go替代版哈希固定值键：30字节名字及长度，避免每次提交创建临时字节切片和字符串。uint8状态区分未见、见过一次及已输出；第二次出现时把名字字节和换行追加到固定答案缓冲。输出顺序任意，因此无需首次出现顺序列表。Lmax=30时哈希工作期望O(N·Lmax)，保守O(N²·Lmax)；保存不同值键及由最多100次提交限定的固定输入输出缓冲。

## 语言说明

易读基础实现已为 Python 提供满足标准且源代码已验证的语言族覆盖，因此这些语言族不需要额外快速文件。表格保留每个剩余实现自己的Accepted及成对测量。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1496_implementation.cpp](1496_implementation.cpp) | G++ 13.2 x64 | implementation | O(NL log(N+1)) | AC | 0.015 s | 412 KB | 11287227 |
| [1496_implementation.go](1496_implementation.go) | Go 1.14 x64 | implementation | O(NL) expected; O(N²L) conservative worst | AC | 0.015 s | 1116 KB | 11287228 |
| [1496_implementation.java](1496_implementation.java) | Java 1.8 | implementation | O(NL) expected; O(N²L) conservative worst | AC | 0.156 s | 3944 KB | 11287230 |
| [1496_implementation.py](1496_implementation.py) | Python 3.12 x64 | implementation | O(NL) expected; O(N²L) conservative worst | AC | 0.062 s | 336 KB | 11287229 |
| [1496_implementation.rs](1496_implementation.rs) | Rust 1.75 x64 | implementation | O(NL) expected; O(N²L) conservative worst | AC | 0.031 s | 412 KB | 11287231 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1496_implementation_optimized.cpp](1496_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(NL log(N+1)) | AC | 0.015 s | 184 KB | 11303613 |
| [1496_implementation_optimized.java](1496_implementation_optimized.java) | Java 1.8 | implementation | O(NL) expected; O(N²L) conservative worst | AC | 0.093 s | 428 KB | 11303755 |
| [1496_implementation_optimized.go](1496_implementation_optimized.go) | Go 1.14 x64 | implementation | O(NL) expected; O(N²L) conservative worst | AC | 0.015 s | 836 KB | 11339605 |
