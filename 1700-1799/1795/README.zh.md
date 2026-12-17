# 1795. 队尾标记到达队首前的访问次数

[Timus 1795](https://acm.timus.ru/problem.aspx?space=1&num=1795) · 难度 253 · simulation

原题作者 Andrew Gein，出自 2010 年乌拉尔地区团体程序设计竞赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

队列中有 n 个顾客，最后是一个标记。商店有 m 种商品。每次到柜台耗时一分钟。库存充足时顾客购买所需数量并离开，没有库存时直接离开。若存量为正但不足，顾客记下余量，让后面紧邻的一项先行并打电话确认。再次到柜台时，若余量未变就全部买下并离开，若为零就离开，若减少但仍为正则重复打电话和交换位置的操作。问标记到达队首前要经过多少分钟？

时间限制：1 秒。内存限制：64 MB。半分钟的通话与下次访问重叠。标记到达队首时立即停止计时。

## 输入

第一行是 m（1≤m≤1000），随后 m 行 `amount of name` 表示初始库存。下一行是 n（1≤n≤1000），随后 n 行相同格式的需求，按 标记前面的队列顺序给出。数量是1..1000的整数。名称为非空小写拉丁字母串，最多20个字母；商店初始名称两两不同。顾客可以要求商店没有的商品。

## 输出

分钟数。

## 评测方式

按词元比较输出，多余空白不影响结果。

## 样例

### 样例 1

输入：

```
2
4 of pears
2 of plums
4
6 of pears
1 of pears
5 of plums
1 of dates
```

输出：

```
7
```

## 解法

为每个顾客保存原需求和上次打电话时被告知的正库存，初始为−1。每次到柜台答案加一。库存够原需求则购买所需数量；等于记录则全部买下；为零则离开。否则记录新库存并恰好让一个人先行；若已无其他顾客，则标记移至队首，计数停止。库存只减不增，所以第一次打电话后不可能重新满足更大的原需求。这些转移准确保持库存和队列顺序，故模拟正确。

访问至多2n次。令 A 需要电话，下一位 B 若离开，就把一个电话对应一个离开；若 B 也电话，两次电话没有改变库存，随后 A 买下所记录的全部库存并离开，B 也离开（其商品未变或被 A 清空）。因此两个电话对应两个离开。无电话的访问就是离开，最后未配对的电话可以让标记先行。所以不可能有二次数量的电话。简单 Go 每次电话复制剩余队列，总复制工作 O(n²)，不是 O(n³)。其他简单队列在位置1插入为常数，模拟本身 O(n)，另计字典查找。

记 P=m、C=n、K=P+C，I 为实际输入字节数，名称长度≤20。简单 C++ 有序字典还会插入未知商品的零记录，时间 O(K log(K+2)+I)。简单 Go 期望 O(C²+P+I)，其他哈希基础版期望 O(K+I)；这些哈希基础版的保守碰撞最坏上界 O(K²+I)。存活队列/字典占 O(K)，Python词元和两份 Rust 的整串输入另需 O(I)。Go 累计可分配 O(C²) 个队列复制元素，不表示所有副本必须同时存活。

## 优化解法

五种紧凑实现都在读入时用哈希表为商品分配编号，零表示缺货商品。C++ 的 fread 缓冲区为 4096 字节。Java 将顺序和顾客记录分开保存。队首下标和相邻交换使每次到柜台只需常数时间。名称长度有界，含读取在内的期望时间为 O(I+K)，若哈希冲突导致线性查找则为 O(I+KP)。空间为 O(K) 加输入缓冲区。Rust 保留全部 I 字节输入以借用其中的键。

## 语言说明

C++、Go 和 Rust 用时相同而内存更少。Java 和 Python 两项指标都降低了。样例中 A 为四个梨打电话，B 买一个梨，A 为三个梨打电话，C 为两个李子打电话，A 买三个梨，C 买两个李子，D 没买到椰枣就离开。共七次到柜台。

## 解答

### 简单版本

| 解法 | 语言 | 方法 | 复杂度 | 结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1795_simulation.cpp](1795_simulation.cpp) | G++ 13.2 x64 | simulation | O(K log(K+2)+I) | AC | 0.015 s | 556 KB | 11333869 |
| [1795_simulation.go](1795_simulation.go) | Go 1.14 x64 | simulation | Expected O(C²+P+I); worst O(K²+I) | AC | 0.031 s | 6256 KB | 11333234 |
| [1795_simulation.java](1795_simulation.java) | Java 1.8 | simulation | Expected O(K+I); worst O(K²+I) | AC | 0.125 s | 4616 KB | 11333871 |
| [1795_simulation.py](1795_simulation.py) | Python 3.12 x64 | simulation | Expected O(K+I); worst O(K²+I) | AC | 0.093 s | 1016 KB | 11333866 |
| [1795_simulation.rs](1795_simulation.rs) | Rust 1.75 x64 | simulation | Expected O(K+I); worst O(K²+I) | AC | 0.031 s | 632 KB | 11333951 |

### 优化版本

| 解法 | 语言 | 方法 | 复杂度 | 结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1795_hashing_simulation_optimized.cpp](1795_hashing_simulation_optimized.cpp) | G++ 13.2 x64 | hashing, simulation | Expected O(K+I); worst O(KP+I) | AC | 0.015 s | 264 KB | 11326987 |
| [1795_simulation_optimized.go](1795_simulation_optimized.go) | Go 1.14 x64 | simulation | Expected O(K+I); worst O(KP+I) | AC | 0.031 s | 1132 KB | 11308817 |
| [1795_simulation_optimized.java](1795_simulation_optimized.java) | Java 1.8 | simulation | Expected O(K+I); worst O(KP+I) | AC | 0.093 s | 1076 KB | 11308818 |
| [1795_simulation_optimized.py](1795_simulation_optimized.py) | Python 3.12 x64 | simulation | Expected O(K+I); worst O(KP+I) | AC | 0.078 s | 612 KB | 11308814 |
| [1795_simulation_optimized.rs](1795_simulation_optimized.rs) | Rust 1.75 x64 | simulation | Expected O(K+I); worst O(KP+I) | AC | 0.031 s | 508 KB | 11308820 |
