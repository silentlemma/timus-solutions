# 2002. 维护账户注册与登录状态

[Timus 2002](https://acm.timus.ru/problem.aspx?space=1&num=2002) · 难度 72 · implementation

原题作者 Kirill Borozdin，出自 2013 年乌拉尔地区团队程序设计竞赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

**当前注释修订的 Accepted。** `2002_implementation_optimized.py` — #11335706, 0.062 s / 808 KB. 可执行算法未改变。每组时间与内存来自对应精确源码的同一次提交；下方此前的比较仅作历史记录。

## 任务

模拟初始为空的账户库，支持注册用户名和密码、凭密码登录、按用户名退出。每个请求按指定错误优先级输出固定回复。新账户最初未登录；任何失败请求不得修改已有密码或会话。

## 输入

第一行给出整数 n（1≤n≤100）。随后 n 行各有一个请求：`register name password`、`login name password` 或 `logout name`。用户名和密码区分大小写、非空，至多含 30 个 ASCII 码为 33–126 的字符；不含空白，但可以含标点或等于命令单词。时间限制 0.5 秒，内存限制 64 MB。

## 输出

每个请求一行，严格保持下表英文、冒号、空格和标点。同一命令的条件按表从上到下检查。

| 条件 | 回复 | 更新 |
| --- | --- | --- |
| register: 名字存在 | `fail: user already exists` | 无 |
| register: 否则 | `success: new user added` | 保存密码、未登录 |
| login: 名字缺失 | `fail: no such user` | 无 |
| login: 密码错误 | `fail: incorrect password` | 无 |
| login: 已登录 | `fail: already logged in` | 无 |
| login: 否则 | `success: user logged in` | 登录 |
| logout: 名字缺失 | `fail: no such user` | 无 |
| logout: 已退出 | `fail: already logged out` | 无 |
| logout: 否则 | `success: user logged out` | 退出 |

## 评测方式

仓库以文本模式读取期望输出和实际输出，将 CRLF 和 CR 行结束符规范化为 LF。随后删除各完整输出末尾的所有空白字符，再精确比较剩余字符。末尾空格和多余空行被忽略；其他空格及规范化后的换行必须一致。

## 样例

```
14
register Orbit p!7
login Orbit p!7
login Orbit wrong
register Orbit new
login Orbit p!7
logout Orbit
login orbit p!7
logout Orbit
login Orbit new
login Orbit p!7
logout missing
register logout login
login logout login
logout logout
```

```
success: new user added
success: user logged in
fail: incorrect password
fail: user already exists
fail: already logged in
success: user logged out
fail: no such user
fail: already logged out
fail: incorrect password
success: user logged in
fail: no such user
success: new user added
success: user logged in
success: user logged out
```

自建样例先以 p!7 注册 Orbit 并登录。在线时输入错误密码仍先报密码错误；用 new 重复注册既不换密码，也不改变会话。退出后，小写 orbit 是另一不存在的名字，重复退出失败。被拒绝的替换密码仍不正确，p!7 仍可登录。最后注册名为 logout、密码为 login 的账户并登录、退出。十四条请求覆盖全部八种答复字符串，以及在线和离线两种状态下的密码错误。

## 解法

哈希表将名字映射到密码与在线标志。每条请求查找名字，从上到下检查答复表，第一个满足条件决定回复及唯一状态变化。令 L≤30 同时限制名字、密码长度。假设哈希查询的平均成本为常数，n 条请求的期望处理时间为 O(nL)，并非无条件最坏界。跨这些实现可保守取碰撞密集时 O(n²L)，不声称对每个运行时均为紧界。读取与输出再加 O(I+O)，I、O 为输入／输出字节数。

五份简单代码除至多 n 个账户外，还保存命令历史与答复，共 O(nL) 逻辑数据，含 O(n) 条固定大小答复。普通 Rust 还保留整个输入 String；Java、Python 建历史时读取整个当前请求行。在常规有界行格式下 I=O(nL)，因此空间为 O(nL)。任意大量空白可再带来至多 O(I) 输入／行存储。

注意事项：

- 登录时，密码错误要先于“已经登录”报告；
- 注册不会自动登录；
- 失败的请求什么也不改变，查找也从不创建账户；
- 名字和密码精确比较，区分大小写。

## 优化解法

`2002_implementation_optimized.py` 保留字典、精确字节凭据与错误优先级。一次拆分输入，失败命令也消费全部参数；收集答复后一次拼接、一次写入。期望时间 O(I+O)，账户数据 A 下空间 O(I+O+A)，与流式 Java／Rust 不同，刻意保留输入输出。账户字典和答复列表属于 respond，返回拼接字节时便释放。之后 main 中的 os._exit(0) 跳过保留输入词元的清理及解释器收尾，不会跳过已经结束的 respond 局部数据清理。固定消息来自规范，不是本题答案表。教学版保留。

**仅修改注释并重新提交之前的历史测量。** 精确源代码 Python 3.12 x64 Accepted #11327495：0.078 s / 848 KB。2026 年 11 月 20 日保存的编译器组比较给出时间排名 5/69、内存 66/69。自身内存小于 1024 KB 而免比较，只要求时间：第 5 名通过统一规则，该行无星号正确。早期 PyPy 3.10 x64 的 #11324845（0.109 s / 252 KB）是独立历史指标对，不是本源代码的当前测量。教学版不变。

**仅修改注释并重新提交之前的历史测量。** - `2002_implementation_optimized.py`: 0.078 s / 848 KB; 保留教学基础版 `2002_implementation.py`: 0.093 s / 576 KB.

`2002_implementation_optimized.rs`. 保留账户 HashMap 及登录状态机，含错误优先顺序。每命令立即读处理，仅注册账户保存字节名字/密码，直接输出固定回复，无命令历史及回复串。标准随机哈希下输入/输出字节 I/O 的期望 O(I+O) 时间；账户数据 A、最大当前命令 T 下 O(A+T) 存储。

与 `2002_implementation.rs` 相比：时间 0.046 s → 0.015 s；内存 460 KB → 280 KB。

`2002_implementation_optimized.java`. 保留账户映射及错误优先级，包括先检查密码再检查已登录。逐请求处理并输出答复，不保存全部命令、答复和拼接答案。Java 每个注册名存一个 Account，使用固定输入输出缓冲。空间为 O(U) 账户记录及当前有界长度请求，U<=n。名字、密码至多 30 字符时，哈希处理期望 O(n)，并非最坏情况保证。失败命令不改状态，注册仍为未登录。

与 `2002_implementation.java` 相比：时间 0.140 s → 0.109 s；内存 664 KB → 640 KB。

优化的 C++ 解法用 `scanf` 代替 `iostream`，把单词读入 31 字节的缓冲区，并对每个
请求立即回复，而不是先保存全部请求和回复：212 KB，而不是 516 KB，时间不变。

优化的 Go 解法从 1 KB 的带缓冲读取器手工解析请求，而不是用 `fmt.Fscan`，并通过带
缓冲的写入器立即回答每个请求，不保存命令列表：0.015 s，而不是 0.046 s；936 KB，
而不是 1124 KB。

## 各语言说明

五份简单实现保留命令与答复：C++ 字符串向量、Go 字符串切片、Java String[] 列表、Python 请求列表、Rust 自有字符串与完整输入 String。优化 C++ 以 scanf 读入 31 字节词元数组并用 puts 回复；Go 使用 1 KB 输入／输出缓冲及 30 字节词元数组；Java 使用固定 1 KB 缓冲和账户对象；Rust 以本机 getchar 读字节，仅存已注册账户字节向量并通过 putchar 输出。这四份代码不保存请求历史。Python 批处理及退出时实际对象生命周期见上文。长度至多 30 的 ASCII 33–126 凭据适合固定词元数组，大小写仍有区别。

早期说明引用 2026 年 11 月 18 日快照。保存的 Java 源文件 #11325028（0.109 秒／640 KB）时间排名 26/249、内存 29/249。自身内存小于 1024 KB，只要求时间；第 26 名在前 15% 向上取整的界限 38 内。内存排名仅供描述，与上文 Python 的 66/69 一样。

五个语言族均使用统一[排名标准](../../RATING_CRITERIA.md)，包括自身内存小于 1024 KB 时仅比较时间，以及精确编译器有 1–10 个对手时规定的参考结果和计时刻度容差。在选比较组前排除快于 0.015 秒的对手，仅将自身更快时间归一为 0.015 秒。没有独立第一名目标或 30% 改进规则。独立简单版本须正确，并在仅优化版覆盖快速集合时仍保留。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [2002_implementation.cpp](2002_implementation.cpp) | G++ 13.2 x64 | implementation | O(n L) expected | AC | 0.015 s | 516 KB | 11292443 |
| [2002_implementation.go](2002_implementation.go) | Go 1.14 x64 | implementation | O(n L) expected | AC | 0.046 s | 1124 KB | 11292444 |
| [2002_implementation.java](2002_implementation.java) | Java 1.8 | implementation | O(n L) expected | AC | 0.140 s | 664 KB | 11303527 |
| [2002_implementation.py](2002_implementation.py) | Python 3.12 x64 | implementation | O(n L) expected | AC | 0.093 s | 576 KB | 11292445 |
| [2002_implementation.rs](2002_implementation.rs) | Rust 1.75 x64 | implementation | O(n L) expected | AC | 0.046 s | 460 KB | 11292448 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [2002_implementation_optimized.cpp](2002_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(n L) expected | AC | 0.015 s | 212 KB | 11303656 |
| [2002_implementation_optimized.go](2002_implementation_optimized.go) | Go 1.14 x64 | implementation | O(n L) expected | AC | 0.015 s | 936 KB | 11303790 |
| [2002_implementation_optimized.java](2002_implementation_optimized.java) | Java 1.8 | implementation | O(n) expected | AC | 0.109 s | 640 KB | 11325028 |
| [2002_implementation_optimized.py](2002_implementation_optimized.py) | Python 3.12 x64 | implementation | O(I + O) expected time; O(I + O + A) storage | AC | 0.062 s | 808 KB | 11335706 |
| [2002_implementation_optimized.rs](2002_implementation_optimized.rs) | Rust 1.75 x64 | implementation | Expected O(I+O) time; O(A+T) space | AC | 0.015 s | 280 KB | 11325537 |
