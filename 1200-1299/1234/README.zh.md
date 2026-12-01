# 1234. 把砖塞进地上的洞

[Timus 1234](https://acm.timus.ru/problem.aspx?space=1&num=1234) · 难度 687 · geometry

原题作者 Elena Andreeva，出自 2002–2003 年 ACM ICPC 东北欧区域赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

要把一块 A × B × C 的砖推进一个无限深、截面为 D × E 的矩形洞。它能通过吗？所有
长度都在 1 到 10 之间，最多一位小数。

时间限制：1 秒。内存限制：64 MB。

## 输入

一行中的 A、B、C、D 和 E。

## 输出

`YES` 或 `NO`。

## 检查

`tests/tests.json`使用`tokens`：恰好一个大写`YES`或`NO` token。忽略周围空格和换行；额外/缺失token、小写或其他拼写均失败。恰好接触也算通过，整数计算不得拒绝相等边界。样例与边界测试采用同一规则。

## 样例

### 样例 1

输入：

```
2.0 3.0 4.0 2.5 1.9
```

输出：

```
NO
```

### 样例 2

输入：

```
2.0 3.0 4.0 3.0 2.0
```

输出：

```
YES
```

## 解法

砖是一端朝下推进去的，所以只要它的某个面能放进 D × E 的矩形就能通过，而由两条较短
边 q ≤ p 组成的面最容易。设洞的边为 b ≤ a，分三种情况：

- q > b：这个面在任何方向上的宽度都至少是 q，大于洞的宽度 b，`NO`；
- p ≤ a：直着就能放进去，`YES`；
- p > a：转一个角度可能还能放进去。Carver 判据指出，此时 p × q 的矩形能放进
  a × b 的矩形当且仅当 `((a+b)/(p+q))² + ((a−b)/(p−q))² ≥ 2`。

所有长度都是整数个十分之一，所以程序把它们读成以十分之一为单位的整数，并把判据
展开：`(a+b)²(p−q)² + (a−b)²(p+q)² ≥ 2(p+q)²(p−q)²`。这样即使恰好贴合的情况也
无需舍入就能判断。`O(1)`。

注意事项：

- 恰好贴合也算通过：第二个样例和测试 03、04、07 都贴着洞壁；
- 转角的情况可能非常接近边界：测试 05 中判据左边约为 2 − 5·10⁻⁶，测试 06 中约为
  2 + 3·10⁻⁷，所以容差较大的浮点运算会答错其中一个。

该判据在数千个随机情况上与按角度扫描的结果比较过，并在所有 197 个判据与 2 相差不到
2·10⁻⁴ 的一位小数情况上与精确分数计算比较过。

## 各语言说明

- 简单版本先把每个长度四舍五入成十分之一单位（浮点数中 `x · 10` 不一定是整数），
  之后只用整数。

## 优化解法

优化版本直接将输入尺寸读成十分之一单位，再使用同样的整数判定。

Go 直接将尺寸读成十分之一单位，并用精确的整数算术执行几何判定。 Go 1.14 x64（提交 11322881）的运行时间从 0.015 秒变为 0.015 秒，内存从 1080 KB 变为 308 KB。

Python 3.12 x64（提交 11318418）的运行时间从 0.078 秒变为 0.062 秒，内存从 420 KB 变为 464 KB。

Java 1.8（提交 11318424）的运行时间从 0.109 秒变为 0.109 秒，内存从 536 KB 变为 364 KB。

**简单版本的 Timus 提交记录**

G++ 13.2 x64 №11321887 · Go 1.14 x64 №11322221 · Java 1.8 №11322222 · Python 3.12 x64 №11322223 · Rust 1.75 x64 №11322224.

Rust 以十分之一为单位读取砖块最小的两个尺寸，并用整数不等式判断旋转后能否通过。 Rust 1.75 x64（提交 11323284）的运行时间从 0.015 秒变为 0.046 秒，内存从 236 KB 变为 52 KB。

### 新的已通过版本

以下版本使用统一的[排名标准](../../RATING_CRITERIA.md)，并具有精确源码的 Accepted 证据。此前的性能讨论记录历史提交及快照，不构成另一套现行准入规则。有意义的简单版本及此前不同的实现均保留。

`1234_geometry_parsing_optimized.java`保留整数几何算法，将基础Java的BufferedReader/InputStreamReader、StringTokenizer、Double.parseDouble和Math.round替换为可复用的4096字节GoalInput缓冲及直接缩放整数解析。两者都用System.out.println输出固定YES/NO字符串，均不用Scanner或Formatter。支持合法输入末尾无换行，基础版保留。

Accepted #11328646 (Java 1.8): **0.093 s / 416 KB**. 历史对照: `1234_geometry.java` (Java 1.8) — 0.109 s / 536 KB (#11322222).

## 解答

已按当前文档中的约束和检查规则，逐项对照 `1234_geometry.cpp` 重新验证 `1234_geometry_optimized.go` 的既有定性批准。两份 Accepted 源码的哈希均未变，候选与参考均通过仓库当前测试。更新后的题意绑定保存在私有复核记录中。这是该源码的定性证据，不赋予数值名次，也不批准所有不同实现。

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|----|----|----|-----|------|----|----|---|
| [1234_geometry.cpp](1234_geometry.cpp) | G++ 13.2 x64 | geometry | O(1) | AC | 0.015 s | 124 KB | 11321887 |
| [1234_geometry.go](1234_geometry.go) | Go 1.14 x64 | geometry | O(1) | AC | 0.015 s | 1080 KB | 11322221 |
| [1234_geometry.java](1234_geometry.java) | Java 1.8 | geometry | O(1) | AC | 0.109 s | 536 KB | 11322222 |
| [1234_geometry.py](1234_geometry.py) | Python 3.12 x64 | geometry | O(1) | AC | 0.078 s | 420 KB | 11322223 |
| [1234_geometry.rs](1234_geometry.rs) | Rust 1.75 x64 | geometry | O(1) | AC | 0.015 s | 236 KB | 11322224 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|----|----|----|-----|------|----|----|---|
| [1234_geometry_optimized.go](1234_geometry_optimized.go) \* | Go 1.14 x64 | geometry | O(1) | AC | 0.015 s | 308 KB | 11322881 |
| [1234_geometry_optimized.py](1234_geometry_optimized.py) | Python 3.12 x64 | geometry | O(1) | AC | 0.062 s | 464 KB | 11318418 |
| [1234_geometry_optimized.java](1234_geometry_optimized.java) | Java 1.8 | geometry | O(1) | AC | 0.109 s | 364 KB | 11318424 |
| [1234_geometry_optimized.rs](1234_geometry_optimized.rs) | Rust 1.75 x64 | geometry | O(1) | AC | 0.046 s | 52 KB | 11323284 |
| [1234_geometry_parsing_optimized.java](1234_geometry_parsing_optimized.java) | Java 1.8 | geometry, parsing | O(1) | AC | 0.093 s | 416 KB | 11328646 |

\* Accepted；缓存中的Go数值排名未知：即使回退所有语言版本也无其他Go提交。旧标记不证明指标失败或必须加速。
