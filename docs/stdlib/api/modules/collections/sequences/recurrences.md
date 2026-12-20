# collections/sequences/recurrences.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/collections.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 序列动态规划 {#api-3b1a65ac539e321b281d}

源码：`src/stdlib/collections/sequences/recurrences.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sequences/recurrences.el#L1)

编辑距离与严格递增子序列；不要求元素可哈希。

## edit_distance {#api-b3914edf4e5bfdba0dc1}

源码：`src/stdlib/collections/sequences/recurrences.el:41` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sequences/recurrences.el#L41)

单位代价的 Levenshtein 距离。输入支持 count 和零基下标；equal 必须是等价关系。

```el-signature
@bounded(sizes: {a: left.count, b: right.count}, time: O(a * b), memory: O(a + b))
export fn edit_distance(left, right, equal = (a, b) => a == b): UnsignedInteger
```

**返回类型**：[`UnsignedInteger`](../../number/integer-types.md#api-463502a3ebd53d95a880)

**复杂度预算（声明值，未验证）**：时间 `O(a * b)`；空间 `O(a + b)`

规模：`a = left.count`、`b = right.count`

### 示例：比较只差一次替换的两条样本序列

```el
import { edit_distance } from "el:collections/sequences/recurrences.el"
console.stdout.writeLine(edit_distance(@[1, 2, 3], @[1, 9, 3]))
```

## longest_increasing_subsequence_length {#api-07fe344fed201d99482e}

源码：`src/stdlib/collections/sequences/recurrences.el:70` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sequences/recurrences.el#L70)

按严格弱序 less 求最长严格递增子序列的长度，不构造回溯表。

```el-signature
@bounded(sizes: {m: values.count}, time: O(m * log(m)), memory: O(m))
export fn longest_increasing_subsequence_length(values, less = (a, b) => a < b): UnsignedInteger
```

**返回类型**：[`UnsignedInteger`](../../number/integer-types.md#api-463502a3ebd53d95a880)

**复杂度预算（声明值，未验证）**：时间 `O(m * log(m))`；空间 `O(m)`

规模：`m = values.count`

### 示例：重复值不能延长严格递增序列

```el
import { longest_increasing_subsequence_length } from "el:collections/sequences/recurrences.el"
console.stdout.writeLine(longest_increasing_subsequence_length(@[3, 1, 2, 2, 4]))
```

## longest_increasing_subsequence_indices {#api-33d0830318de3541df7c}

源码：`src/stdlib/collections/sequences/recurrences.el:84` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sequences/recurrences.el#L84)

返回任意一条最长严格递增子序列的原始下标，按下标升序排列。

```el-signature
@bounded(sizes: {m: values.count}, time: O(m * log(m)), memory: O(m))
export fn longest_increasing_subsequence_indices(values, less = (a, b) => a < b): Number[]
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)[]

**复杂度预算（声明值，未验证）**：时间 `O(m * log(m))`；空间 `O(m)`

规模：`m = values.count`

### 示例：用返回的下标取回原序列的元素

```el
import { longest_increasing_subsequence_indices } from "el:collections/sequences/recurrences.el"
let values = @[3, 1, 2, 4]
let indices = longest_increasing_subsequence_indices(values)
for (let index in indices) console.stdout.writeLine(values[index])
```
