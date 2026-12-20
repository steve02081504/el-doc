# 用 EL 做七道竞赛题

> 题目要求输出圆周率的第 20 个小数位。把一个近似值打印得更长，能保证最后一位正确吗？

!!! abstract "🎯 做完这个项目，你能"
    - 用惰性序列生成斐波那契数列的前 `n` 项
    - 用上下界确认圆周率的一位小数
    - 实现前缀和、广搜、并查集、贪心和有限值域文件排序

    <span class="el-chip">⏱ 约 25 分钟</span> <span class="el-chip">前置：[循环](../beginner/lists.md)、[函数](../beginner/functions.md)</span>

## 七道题，从哪道进

七道题彼此独立，可以按顺序做，也可以只挑一道；难度按本页的写法和代码长度估，不是竞赛原题的评分。

| 题 | 考点 | 难度 | 适合从这里进 |
| --- | --- | --- | --- |
| 1 斐波那契 | 惰性序列、自引用、`zip` | 热身 | 刚学完集合，想写一条不用循环的数列 |
| 2 圆周率第 20 位 | 精确数值、上下界、循环 | 进阶 | 想练“先确认，再返回” |
| 3 区间和 | 前缀和 | 热身 | 只会循环，想用一次减法代替重复累加 |
| 4 无权最短路 | 广搜、数组当队列 | 进阶 | 想练“入队时记距离” |
| 5 连通性 | 并查集、路径压缩 | 进阶 | 想练两个小函数配合 |
| 6 活动选择 | 排序、贪心 | 进阶 | 想练对象数组和一次扫描 |
| 7 4 GiB 排序 | 流式读写、计数排序 | 挑战 | 想碰文件 I/O 和固定值域 |

七道题之间没有依赖，每道都给出可核对的结果。时间不够就先做一道，把它的“过了的标准”走完。

!!! note "实现状态"
    本页按现有精确数值和数学库源码编写，代码尚未用 EL 工具链运行。大文件示例采用有限值域计数排序，小样本和 4 GiB 输入均待 EL 运行验收。

## 第 1 题：用数列本身定义斐波那契数列

**目标：** 用一个能引用自己的数列，取出前 10 项，不逐个列出每一项。

前两项是 0 和 1，之后每一项都是前两项之和。把程序存为 `fib.el`，运行 `el run fib.el`，就能取出前 10 项。

```el
let fibs = lazy(self) @[0, 1, ...zip(self, self.slice(1)).map => sum(...it)]
console.stdout.writeLine(fibs.take(10).collect().join(", "))
```

```text
0, 1, 1, 2, 3, 5, 8, 13, 21, 34
```

`lazy(self)` 让数列可以按需生成，并用 `self` 引用自己。`self.slice(1)` 跳过开头的 0，`zip` 把两列对齐，依次配出 `(0, 1)`、`(1, 1)`、`(1, 2)`。`map` 每次收到的配对就是 `it`，`sum(...it)` 把配对展开成两个实参再相加。数组里的 `...` 把这些和接在 0 和 1 后面。

`take(10)` 只请求前 10 项，`collect()` 把这 10 项收集成数组。生成这段前缀时，数列会保留已经算出的项，供后续配对复用。

!!! example "动手 30 秒"
    把 `take(10)` 改成 `take(2)`，输出应为 `0, 1`。再改成 `take(11)`，末尾应多出一个 `55`。

同一段前缀也可以只用两个变量循环累加，下面把两种写法并排。

??? example "展开对照：用 for 循环更新相邻两项"
    把下面的程序另存为 `fib-loop.el`，运行 `el run fib-loop.el`，会输出同样的前 10 项。

    ```el
    let values: Number[] = @[]
    let current = 0
    let next = 1
    for ..10 {
        values.push(current)
        let afterNext = current + next
        current = next
        next = afterNext
    }
    console.stdout.writeLine(values.join(", "))
    ```

    `..10` 从 0 数到 9，循环体用不到下标，可以省略 `let i in`。每轮先把 `current` 存进结果数组，再用 `current` 和 `next` 算出下一对相邻项。

**过了的标准：** 第一个程序输出 `0, 1, 1, 2, 3, 5, 8, 13, 21, 34`；`take(11)` 末尾多出 `55`；循环版输出同样十项。

## 第 2 题：让两个界给出同一个数字

**目标：** 用两个上下界夹出圆周率的一位，而不是多打印几位再碰运气。

把程序存为 `pi-digit.el`，运行 `el run pi-digit.el`。小数点后从 1 数起，第 20 位预期输出 `6`。

```el
import { PiRefinement, floor } from "el:mathematics/index.el"

fn piDigit(position: Number): Number {
	if (position < 1 | position % 1 != 0) throw "Expected a positive position"
	let scale = 10 ^ position
	let tolerance = 1 / (10 * scale)
	let pi = PiRefinement()
	while (t) {
		let bounds = pi.bounds(Number(tolerance).fraction())
		let lower = floor(Number(bounds.low) * scale)
		let upper = floor(Number(bounds.high) * scale)
		if (lower == upper) return lower % 10
		tolerance /= 10
	}
}

console.stdout.writeLine(piDigit(20))
```

`10 ^ position` 把目标位移到个位。两个界乘上相同的倍数后向下取整，只要整数部分相同，夹在中间的真实值也有同一个整数部分。最后取余数得到个位。每次收紧容差时，`PiRefinement` 可以复用已有的计算状态。

??? question "先猜：两个界算出的个位一样，能直接返回吗？"
    不能。要先比较整个整数部分。比如两个界取整后分别为 13 和 23，个位都是 3，中间仍跨过了其他数字。

**过了的标准：** 程序输出 `6`；你能用 13 和 23 这个例子说清为什么不能只比个位。

## 第 3 至 6 题：用四组小输入检查不变量

四道题共用一段程序，各用自己的小输入。先看目标与过关标准，再读代码。

| 题 | 目标 | 不变量 | 过了的标准 |
| --- | --- | --- | --- |
| 3 区间和 | 用两次前缀和相减答出任一区间和 | 两个前缀和抵消查询起点之前的元素 | 输出 `4`；查 `[2, 2)` 得 `0` |
| 4 无权最短路 | 标出 0 到节点 2 的距离 | 入队时就记录距离，每个节点入队一次 | 输出 `1`；查节点 3 得 `-1` |
| 5 连通性查询 | 判断 0 与 2 是否连通 | 有相同根的节点属于同一个分量 | 输出 `连通`；比较 0 与 3 得“不连通” |
| 6 最多活动数 | 数出最多能参加几场 | 选最早结束的一场，为后面的活动留下最多时间 | 输出 `3`；只留一场得 `1` |

把这四题存成 `algorithms.el`，运行 `el run algorithms.el`，应依次得到 `4`、`1`、`连通`、`3`。

```el
// 第 3 题：prefix[i] 是前 i 项之和，区间使用左闭右开。
let values = @[2, 7, -3, 4]
let prefix: Number[] = @[0]
for (let value in values) prefix.push(prefix[prefix.count - 1] + value)
console.stdout.writeLine(prefix[3] - prefix[1])

// 第 4 题：节点 0、1、2 互相连通，3 是孤立点。
let neighbors: Number[][] = @[@[1, 2], @[0, 2], @[0, 1], @[]]
let distance: Number[] = @[0, -1, -1, -1]
let queue: Number[] = @[0]
for (let head = 0; head < queue.count; head++) {
	let node = queue[head]
	for (let next in neighbors[node]) {
		if (distance[next] >= 0) continue
		distance[next] = distance[node] + 1
		queue.push(next)
	}
}
console.stdout.writeLine(distance[2])

// 第 5 题：用根节点表示连通分量，把小树接到大树。
let parent: Number[] = @[0, 1, 2, 3]
let size: Number[] = @[1, 1, 1, 1]
fn rootOf(node: Number): Number {
	let current = node
	while (parent[current] != current) {
		parent[current] = parent[parent[current]]
		current = parent[current]
	}
	return current
}
fn join(first: Number, second: Number) {
	let left = rootOf(first)
	let right = rootOf(second)
	if (left == right) return
	if (size[left] < size[right]) {
		parent[left] = right
		size[right] += size[left]
	} else {
		parent[right] = left
		size[left] += size[right]
	}
}
join(0, 1)
join(1, 2)
console.stdout.writeLine(if (rootOf(0) == rootOf(2)) "连通" else "不连通")

// 第 6 题：每次选结束最早、起点不早于上一场终点的活动。
let activities = @[@{start: 0, end: 4}, @{start: 1, end: 2}, @{start: 2, end: 3}, @{start: 3, end: 5}]
let ordered = activities.sortedBy(activity => activity.end)
let lastEnd: Number | nil_t = nil
let accepted = 0
for (let activity in ordered) {
	if (lastEnd is Number & activity.start < lastEnd) continue
	lastEnd = activity.end
	accepted++
}
console.stdout.writeLine(accepted)
```

**一起验收：** 四段代码共用一次运行，四行输出按题号排列；每道题都要主输入和复查输入都对。

## 第 7 题：给 4 GiB 的随机数排序

**目标：** 用一张大小只由值域决定的计数表，把 4 GiB 输入排好。

约定输入是小端无符号 32 位整数，范围为 0 到 65,535。4 GiB 对应 1,073,741,824 条记录。选计数排序，每个可能的值维护一个计数。文件以块读取，块尾不够四字节的数据留给下一块。输出时按计数从小到大重复写各个值。

把 `sort-file.el`、`input.bin` 放进一个空目录，执行 `el run sort-file.el`。示例使用同名练习输出文件，已有 `sorted.bin` 会被覆盖。

```el
import { openFileReader, openFileWriter } from "el:filesystem/low-level.el"
import { append_u32le, read_u32le } from "el:formats/binary/integers.el"

let counts: Number[] = @[]
for (let value = 0; value <= 65535; value++) counts.push(0)

let input = openFileReader("file:./input.bin")
try {
	let pending: Number[] = @[]
	while (t) {
		let bytes = input.read(FileSize.fromAddressUnits(65536))
		if (bytes.count == 0) break
		for (let byte in bytes) {
			pending.push(byte)
			if (pending.count != 4) continue
			let value = read_u32le(pending, 0)
			if (value > 65535) throw "整数超出题目值域"
			counts[value]++
			pending = @[]
		}
	}
	if (pending.count != 0) throw "末尾记录不足四字节"
} finally {
	input.close()
}

let output = openFileWriter("file:./sorted.bin")
try {
	let bytes: Number[] = @[]
	for (let value = 0; value <= 65535; value++) {
		for (let occurrence = 0; occurrence < counts[value]; occurrence++) {
			append_u32le(bytes, value)
			if (bytes.count == 65536) {
				discard(output.write(bytes))
				bytes = @[]
			}
		}
	}
	if (bytes.count != 0) discard(output.write(bytes))
	discard(output.flush())
} finally {
	output.close()
}
```

先用小样本验证。把下面的程序存成 `sample.el`，运行它生成输入：

```el
import { writeFileAs } from "el:filesystem/"
import { formats } from "el:formats/"
import { append_u32le } from "el:formats/binary/integers.el"

let bytes: Number[] = @[]
for (let value in @[7, 0, 65535, 7, 2]) append_u32le(bytes, value)
discard(writeFileAs(formats.Buffer, "input.bin", Buffer.from(bytes)))
```

排序后按相同编码读回，应是 `0, 2, 7, 7, 65535`，共 20 字节。把读取块大小从 65,536 改为 3，输出应一致。输入末尾追加一字节，程序应报告不完整记录。在 4 GiB 输入上执行前准备同等大小的输出空间，并用独立的流式检查确认长度、单调性和各值频次。这是教学实现，逐条数组操作的吞吐量需要实测。值域过大时改用分块排序与多路归并，每次归并只保留各输入块的当前头部。

**过了的标准：** 小样本排序后读回是 `0, 2, 7, 7, 65535`、共 20 字节；把读取块大小改成 3，结果不变；输入末尾多一字节时，程序在读取阶段报错，还不会开始写 `sorted.bin`。

## 交卷前：不看表格，答出这四道

??? question "合上页面：第 1、3、6、7 题各要看到什么才算过？"
    **提示：** 第 1 题看末尾多项，第 3 与 6 题看上面表格的“过了的标准”列，第 7 题看小样本的五个数。

    **答案：** 第 1 题输出 `0, 1, 1, 2, 3, 5, 8, 13, 21, 34`，`take(11)` 末尾是 `55`；第 3 题输出 `4`，查 `[2, 2)` 得 `0`；第 6 题输出 `3`，只留一场得 `1`；第 7 题小样本排序后是 `0, 2, 7, 7, 65535`，共 20 字节。

这四道都答得出，七道题里至少有一道你能不看上文重写出来。

## 带走这三样

- 惰性数列把“定义”和“取前几项”分开；上下界让返回前多一道确认。
- 前缀和、广搜、并查集、贪心各有一条不变量，换输入时先检查它。
- 值域固定的排序可以先数频次再写回；文件按块读写，块尾不完整的记录要留到下一块。

## 下一站：[矩阵与数值脚本](numerics.md)

> 竞赛题有标准答案，实验数据没有。数值脚本怎么知道自己算得够准？

竞赛题通常给出固定输入和标准答案。换成实验数据，还需要检查数据的形状以及数值误差。
