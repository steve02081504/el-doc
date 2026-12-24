# collections/sequences/sliding-extrema.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/collections.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 滑动窗口极值 {#api-f7452c4608d7b98dfe9a}

源码：`src/stdlib/collections/sequences/sliding-extrema.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sequences/sliding-extrema.el#L1)



## sliding_min {#api-e9e619b3b6624bd8ecdb}

源码：`src/stdlib/collections/sequences/sliding-extrema.el:77` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sequences/sliding-extrema.el#L77)

按顺序返回每个完整窗口的最小值。

```el-signature
@bounded(sizes: {m: values.count}, time: O(m), memory: O(m))
export fn sliding_min(values: Number[], width: Number): Number[]
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)[]

**复杂度预算（声明值，未验证）**：时间 `O(m)`；空间 `O(m)`

规模：`m = values.count`

**参数**：values 有限数值数组，不修改。

**参数**：width 正整数窗口宽度。

**返回值**：当窗口比输入长时返回空数组。

**失败与异常**：宽度非法或数值非有限时抛出 RangeError。

### 示例：查询每个连续三项窗口的最低读数

```el
import { sliding_min } from "el:collections/sequences/sliding-extrema.el"
console.stdout.writeLine(sliding_min(@[7, 4, 9, 2], 3).join(", "))
```

## sliding_max {#api-f8a5e9f93796db99f2cd}

源码：`src/stdlib/collections/sequences/sliding-extrema.el:90` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sequences/sliding-extrema.el#L90)

按顺序返回每个完整窗口的最大值。

```el-signature
@bounded(sizes: {m: values.count}, time: O(m), memory: O(m))
export fn sliding_max(values: Number[], width: Number): Number[]
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)[]

**复杂度预算（声明值，未验证）**：时间 `O(m)`；空间 `O(m)`

规模：`m = values.count`

**参数**：values 有限数值数组，不修改。

**参数**：width 正整数窗口宽度。

**返回值**：当窗口比输入长时返回空数组。

**失败与异常**：宽度非法或数值非有限时抛出 RangeError。

### 示例：查询每个连续两项窗口的最高读数

```el
import { sliding_max } from "el:collections/sequences/sliding-extrema.el"
console.stdout.writeLine(sliding_max(@[7, 4, 9, 2], 2).join(", "))
```
