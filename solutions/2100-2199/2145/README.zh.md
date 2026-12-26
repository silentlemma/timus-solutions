# 2145. 统计每个学生都能解出所分题目的分配方式

[Timus 2145](https://acm.timus.ru/problem.aspx?space=1&num=2145) · 难度 375 · combinatorics, sorting

原题作者 Valentin Zuev，出自 2019 年乌拉尔团队程序设计竞赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

n 名学生的知识水平为 aᵢ，n 道题的难度为 bⱼ；当 aᵢ ≥ bⱼ 时学生能解出该题。求给每名学生恰好分一道互不相同的题、使每人都能解出自己那道题的方式数，对 p 取模。时间限制 3 秒，内存限制 256 MB。

## 输入

恰好四行：整数n（1≤n≤100000）；n个整数知识值aᵢ；n个整数难度bⱼ；整数p。每个aᵢ,bⱼ在0..10⁹，1≤p≤10⁹。即使数值相同，学生和题目仍各自不同；统计双射，不仅是难度值的分配。

## 输出

方式数对 p 取模。

## 评测方式

本地精确检查对完整字符串rstrip()后比较，只忽略整个输出末尾空白。开头/内部空白、正号、十进制前导零、小数记法和额外词元有区别。输出一个整数0≤答案<p，p=1时也为0。无浮点容差。

## 样例

### 样例 1

输入：

```
2
0 5
5 0
7
```

输出：

```
1
```

### 样例 2

输入：

```
3
4 4 4
0 2 4
10
```

输出：

```
6
```

## 解法

将学生按知识水平非递减排序，知识相同的学生可以任意排序。设 cᵢ 为学生 i（从 0 开始）能解的题数。此前学生的知识都不高于学生 i，包括知识相同的情况，因此此前分配的每道题也都在这 cᵢ 道题之内。前 i 名学生已取走 i 道不同的题，所以学生 i 恰有 cᵢ − i 种选择，答案为这些因子的乘积。出现零因子后，乘积保持为零。

也将题目难度排序。单个指针 c 在 b[c] ≤ a[i] 时向前移动，其位置就是 cᵢ。由于学生能力非递减，c 从不后退，总共至多前进 n 次。因此排序后的可选题数统计为线性时间。

自编样例1只有一个双射：知识0的学生只能取难度0，知识5再取难度5。样例2三个不同学生均能解三道不同题，即使知识相等，仍有3!=6模10种。

cᵢ−i第一次不为正时先到0，因为cᵢ不降、i每次加1。因此继续计算的基础版遇到负因子之前ways早已为0，之后仍为0，不是在计负选择数。所有因子为正时，嵌套可解集合保证每个部分分配均有该数量的扩展。无须除法、p为质数或阶乘逆元。合数p可使存在方案时余数也为0，后续乘法仍为0。

令I为输入字节。七个源码完整最坏时间O(I+n*log(n+1))。Java8对原始long[]两次Arrays.sort，固定JDK双轴快排递归无heap/depth回退，所以表中采用保守最坏上界O(I+n²)，不声称当前测试达到此界。排序后扫描线性。原生基础数组含排序栈/辅助空间O(n)；Python保留全部词元、两个排序整数数组和临时切片/列表，固定整数范围下峰值O(I+n)。Rust保留完整String和两向量，也是O(I+n)。优化Python的map/islice免去基础版显式切片列表，但活跃迭代器仍保留完整split输入词元，O(I+n)，并非流式O(n)。C++/Go事件缓冲另计如下。

值≤10⁹编码事件≤2000000001，适合32位；事件数≤2n≤200000。取模累加器绝对值<p、选择因子绝对值≤n，乘积绝对值<10¹⁴适合有符号64位；事件版本的乘法用uint64，事件本身以uint32存储。Java StreamTokenizer先精确表示每个≤10⁹词元再做long运算。保留八个实现，包括五个清晰的基础版本。

## 优化解法

优化C++/Go将题目记为2b、学生为2a+1，存入一个2n个uint32事件数组，替代两个n元素64位数组。同值时题目先出现，实现b≤a。题目增加free；学生乘入free后检查ways==0并在free--前退出，因此无可选项或p=1时不会无符号下溢。合数p下模零提前退出也正确。

C++用实际16384字节fread补充缓冲解析替换scanf；Go用4096字节固定缓冲bufio.Scanner/ScanWords和直接十进制转换替代Fscan，以sort.Sort排序uint32事件，输出缓冲16字节。事件载荷8n字节，基础两数组16n，另加缓冲及排序栈。

优化Python仍是双数组，不是事件法。用共享map迭代器上的islice构造排序数组，积模p为0时停止。main打印后，独立guard在os._exit(0)前刷新stdout和stderr两个流。它改变进程清理，不改变数学复杂度。简单版保留。Java/Rust使用清晰双数组基础版，不要求复制或另建优化文件。

## 各语言说明

采用统一[排名标准](../../../docs/RATING_CRITERIA.md)。C++ 使用通常排名；Go、Java、Python 和 Rust 的同编译器小样本使用指定的第三名对手及考虑时间刻度的上限。内存严格低于 1024 KB 时免比较，否则两项指标都要通过。当前基础 Go、Java、Python 和 Rust 已达标。基础 C++ 保留用于学习，由优化 C++ 提供达标覆盖。优化 Python 也达标，其记录时间和内存均低于基础版本。下表给出与精确源码绑定的当前成对测量值。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [2145_combinatorics_sorting.cpp](2145_combinatorics_sorting.cpp) | G++ 13.2 x64 | combinatorics, sorting | O(I+n*log(n+1)) | AC | 0.203 s | 1748 KB | 11345832 |
| [2145_combinatorics_sorting.go](2145_combinatorics_sorting.go) | Go 1.14 x64 | combinatorics, sorting | O(I+n*log(n+1)) | AC | 0.218 s | 5708 KB | 11345837 |
| [2145_combinatorics_sorting.java](2145_combinatorics_sorting.java) | Java 1.8 | combinatorics, sorting | O(I+n²) | AC | 0.203 s | 2116 KB | 11345844 |
| [2145_combinatorics_sorting.py](2145_combinatorics_sorting.py) | Python 3.12 x64 | combinatorics, sorting | O(I+n*log(n+1)) | AC | 0.203 s | 21412 KB | 11345848 |
| [2145_combinatorics_sorting.rs](2145_combinatorics_sorting.rs) | Rust 1.75 x64 | combinatorics, sorting | O(I+n*log(n+1)) | AC | 0.046 s | 6348 KB | 11345850 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [2145_combinatorics_sorting_optimized.cpp](2145_combinatorics_sorting_optimized.cpp) | G++ 13.2 x64 | combinatorics, sorting | O(I+n*log(n+1)) | AC | 0.031 s | 924 KB | 11310444 |
| [2145_combinatorics_sorting_optimized.go](2145_combinatorics_sorting_optimized.go) | Go 1.14 x64 | combinatorics, sorting | O(I+n*log(n+1)) | AC | 0.078 s | 1740 KB | 11310447 |
| [2145_combinatorics_sorting_optimized.py](2145_combinatorics_sorting_optimized.py) | Python 3.12 x64 | combinatorics, sorting | O(I+n*log(n+1)) | AC | 0.171 s | 20788 KB | 11345852 |
