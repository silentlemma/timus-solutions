# 1877. 自行车密码

[Timus 1877](https://acm.timus.ru/problem.aspx?space=1&num=1877) · 难度 19 · implementation

原题作者 Denis Mukhametianov，出自 2011 年乌拉尔地区程序设计团队赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

Den 有两把四位密码的自行车锁，每晚轮流使用，小偷第一次来的那晚用的是第一把锁。小偷那晚试 0000，下一晚试 0001，依此类推。小偷最终能打开锁吗？

时间限制：0.5 秒。内存限制：64 MB。

## 输入

第一行是第一把锁的密码，第二行是第二把。每个都是恰好四位0..9数字组成的字符串，保留前导零的表示，数字转换必须按十进制。

## 输出

如果小偷某晚能打开锁输出 "yes"，否则输出 "no"。

## 评测方式

清单使用 tokens，运行器按空白切分后逐字比较：一个小写 yes 或 no，允许首尾空白。YES、其他词或多余 token 被拒绝。独立验证模拟完整0000..9999递增尝试，并每次交替锁，把实际字符串密码与各锁试过的字符串集合比较，区别于实现中的数值奇偶式。

## 样例

### 样例 1

输入：

```
3179
8204
```

输出：

```
no
```

### 样例 2

输入：

```
2468
1357
```

输出：

```
yes
```

## 解法

第 k 晚（从 0 开始）小偷试密码 k，而 k 为偶数时自行车锁在第一把锁上，k 为奇数时锁在第二把上。所以第一把锁的密码为偶数时会被打开，第二把锁的密码为奇数时会被打开，否则自行车安全。`O(1)`。

自制安全样例3179/8204中，每个密码均在另一把锁上尝试。第二组2468/1357两个码各有匹配的夜晚，小偷在较早的一晚就会成功。

注意事项：

- 带前导零的密码必须按十进制读入；Go 的 `fmt.Scan` 可能将 "0009" 读成 0 和 9，所以 Go 解法读入字符串；
- 只有每个密码的奇偶性重要，与哪个更小无关。

完整时间表把全部10000个四位字符串分配给其尝试夜晚所用的锁，每步后切换锁。每个可能密码均在两个位置搭配安全和已可打开的另一密码验证，覆盖完整转换域，无须枚举一亿对。包括前导零与十进制8/9。

## 优化解法

优化的 Java 解法直接从 `System.in` 逐字节解析数字，而不是使用 `Scanner`：336 KB，
而不是 1572 KB，时间不变。

`1877_implementation_optimized.go` 使用64字节 bufio.Reader，显式十进制累计两个数，再判断相同奇偶条件。通过的提交 11301778 用时 0.031 秒、占用 904 KB；简单版用时 0.031 秒、占用 1064 KB。

Python 将输入字节拆成两个词元，再判断同一奇偶条件。通过的提交 11301784 用时 0.078 秒、占用 392 KB；简单版用时 0.093 秒、占用 404 KB。

### 新的已通过版本

以下版本使用统一的[排名标准](../../RATING_CRITERIA.md)，并具有精确源码的 Accepted 证据。此前的性能讨论记录历史提交及快照，不构成另一套现行准入规则。有意义的简单版本及此前不同的实现均保留。

`1877_implementation_optimized.rs` 把全部输入读入 `Vec<u8>`，取两个空白分隔的字节切片，把四位数字折叠为十进制 `u64`。检查 `first%2==0 || second%2==1`，选择固定 `b"yes\n"` 或 `b"no\n"`，由 `stdout().lock().write_all` 输出。答案是词而非数字，没有递推或数值格式化。易读 Rust 版本保持不变。

Accepted #11328604 (Rust 1.75 x64): **0.015 s / 216 KB**. 历史对照: `1877_implementation.rs` (Rust 1.75 x64) — 0.031 s / 232 KB (#11303805).

## 各语言说明

九个源文件均用同一奇偶证明，两个四位行只需常数状态。基础 Go 先读字符串再 strconv.Atoi，紧凑 Go 逐位十进制累计，前导零均不会变八进制。Java 从 Scanner/字符串改为逐字节 System.in。基础 Python 读两行，紧凑 Python 读并切分全部二进制输入。基础 Rust 读 String 及数字向量，紧凑 Rust 保存完整字节向量并输出固定 yes/no。若总字节为 I，完整读入需要 O(I) 时间/存储，但合法输入即使 CRLF 也至多12字节，因此本题固定格式下全部版本均为 O(1) 时间及额外空间。改变的是表示而非数学算法。

统一[标准](../../RATING_CRITERIA.md)适用全部语言，包括严格小于1024KB仅时间、稀疏精确对手及至少一个显示 tick、排除他人低于0.015秒、明确旧编译器回退。缓存 C++ 有690当前对手，116KB时间1/691达标。Go有17位：紧凑904KB时间4/18仅时间通过，基础1064KB内存14/18未达标，留作教学。Java有1102位：紧凑336KB时间73/1103进前15%，基础1572KB内存284/1103未通过。

Python当前家族647位中有587精确CPython，紧凑392KB时间10/648通过，基础404KB时间239/648未达标、作教学。Rust排除一份低于0.015秒后有五位精确对手，第三11186386为0.015秒/456KB，时间限0.031秒；基础0.031秒/232KB及紧凑0.015秒/216KB均仅时间通过。基础C++/Rust无需复制即可覆盖。所有Accepted ID、同次指标、标记均不变，不把缓存名次说成新下载。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1877_implementation.cpp](1877_implementation.cpp) | G++ 13.2 x64 | implementation | O(1) | AC | 0.015 s | 116 KB | 11303804 |
| [1877_implementation.go](1877_implementation.go) | Go 1.14 x64 | implementation | O(1) | AC | 0.031 s | 1064 KB | 11291005 |
| [1877_implementation.java](1877_implementation.java) | Java 1.8 | implementation | O(1) | AC | 0.109 s | 1572 KB | 11291007 |
| [1877_implementation.py](1877_implementation.py) | Python 3.12 x64 | implementation | O(1) | AC | 0.093 s | 404 KB | 11291006 |
| [1877_implementation.rs](1877_implementation.rs) | Rust 1.75 x64 | implementation | O(1) | AC | 0.031 s | 232 KB | 11303805 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1877_implementation_optimized.java](1877_implementation_optimized.java) | Java 1.8 | implementation | O(1) | AC | 0.109 s | 336 KB | 11303782 |
| [1877_implementation_optimized.go](1877_implementation_optimized.go) | Go 1.14 x64 | implementation | O(1) | AC | 0.031 s | 904 KB | 11301778 |
| [1877_implementation_optimized.py](1877_implementation_optimized.py) | Python 3.12 x64 | implementation | O(1) | AC | 0.078 s | 392 KB | 11301784 |
| [1877_implementation_optimized.rs](1877_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(1) | AC | 0.015 s | 216 KB | 11328604 |
