# collections/optimization/index.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/collections.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 选择优化 {#api-86c2a64de1c01a1a7963}

源码：`src/stdlib/collections/optimization/index.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/optimization/index.el#L1)

背包与带权区间调度。允许不选任何项目，不修改输入。

## KnapsackItem {#api-4b4ed11dc96d12e0c7b2}

源码：`src/stdlib/collections/optimization/index.el:21` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/optimization/index.el#L21)

背包问题中的物品，重量是非负整数，价值是有限数。

```el-signature
@assign(mode: "copy")
export class KnapsackItem
```

### 示例：构造重 2、价值 5 的物品

```el
import { KnapsackItem } from "el:collections/optimization/index.el"
let item = KnapsackItem(2, 5)
console.stdout.writeLine(item.value)
```

## knapsack01 {#api-8e3e5fb582d7fc9b4689}

源码：`src/stdlib/collections/optimization/index.el:85` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/optimization/index.el#L85)

总重不超过 capacity，每件物品最多取一次，返回最大总价值。
正价值零重物品各取一次；空选项的价值为零。
时间为 O(n·(C+1))，附加空间为 O(C+1)；C 不超过可用物品总重。

```el-signature
@bounded(sizes: {m: items.count}, time: O(m * capacity), memory: O(capacity))
export fn knapsack01(items: KnapsackItem[], capacity: UnsignedInteger): Number
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)

**复杂度预算（声明值，未验证）**：时间 `O(m * capacity)`；空间 `O(capacity)`

规模：`m = items.count`

### 示例：容量四，每种物品只能使用一次

```el
import { KnapsackItem, knapsack01 } from "el:collections/optimization/index.el"
let items = @[KnapsackItem(2, 4), KnapsackItem(3, 5)]
console.stdout.writeLine(knapsack01(items, 4))
```

## knapsackUnbounded {#api-e50da1e4e3a43d56e6a9}

源码：`src/stdlib/collections/optimization/index.el:100` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/optimization/index.el#L100)

总重不超过 capacity，每种物品可重复取，返回最大总价值。

```el-signature
@bounded(sizes: {m: items.count}, time: O(m * capacity), memory: O(capacity))
export fn knapsackUnbounded(items: KnapsackItem[], capacity: UnsignedInteger): Number
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)

**复杂度预算（声明值，未验证）**：时间 `O(m * capacity)`；空间 `O(capacity)`

规模：`m = items.count`

**失败与异常**：正价值零重物品导致不存在有限最优值时抛出 RangeError。

时间为 O(n·(capacity+1))，附加空间为 O(capacity+1)。

### 示例：同样容量四，允许取两件轻物品

```el
import { KnapsackItem, knapsackUnbounded } from "el:collections/optimization/index.el"
let items = @[KnapsackItem(2, 4), KnapsackItem(3, 5)]
console.stdout.writeLine(knapsackUnbounded(items, 4))
```

## WeightedInterval {#api-4f6b4b5b35822b9b04cd}

源码：`src/stdlib/collections/optimization/index.el:113` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/optimization/index.el#L113)

带收益的区间。起止和收益必须有限，起点必须早于终点。调度时一个区间的终点可以与下一段的起点相接。

```el-signature
@assign(mode: "copy")
export class WeightedInterval
```

### 示例：给时段 2 到 5 记一笔收益

```el
import { WeightedInterval } from "el:collections/optimization/index.el"
let interval = WeightedInterval(2, 5, 9)
console.stdout.writeLine(interval.value)
```

## weightedIntervalSchedule {#api-8429e9f3031f4390a289}

源码：`src/stdlib/collections/optimization/index.el:161` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/optimization/index.el#L161)

从非空半开区间中选互不重叠者，使总价值最大。首尾相接允许。
返回总价值和按时间排序的原输入下标。同收益时跳过当前区间。
使用稳定排序与前驱二分，时间 O(n log n)，附加空间 O(n)。

```el-signature
@bounded(sizes: {m: intervals.count}, time: O(m * log(m)), memory: O(m))
export fn weightedIntervalSchedule(intervals: WeightedInterval[]): WeightedIntervalSchedule
```

**返回类型**：[`WeightedIntervalSchedule`](../../../types.md#api-a59949b33905f7847927)

**复杂度预算（声明值，未验证）**：时间 `O(m * log(m))`；空间 `O(m)`

规模：`m = intervals.count`

### 示例：选择两个首尾相接的活动

```el
import { WeightedInterval, weightedIntervalSchedule } from "el:collections/optimization/index.el"
let intervals = @[WeightedInterval(0, 2, 4), WeightedInterval(2, 4, 5), WeightedInterval(0, 4, 8)]
let best = weightedIntervalSchedule(intervals)
console.stdout.writeLine(best.value)
```
