# random/shuffled-indices.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/random.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 成员总览

- [ShuffledIndices.remainingHint](#api-04cedc3f83335dde385f)
- [ShuffledIndices.next](#api-b0b947830c349ff074e0)
- [ShuffledIndices.append](#api-789767186c16ebfcb7b6)
- [ShuffledIndices.iterator](#api-05abc011096b797c3e64)

## 不放回洗牌 {#api-48219b6113dc00d45050}

源码：`src/stdlib/random/shuffled-indices.el:3` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/random/shuffled-indices.el#L3)



## ShuffledIndices {#api-9235e03f104343c44d0c}

源码：`src/stdlib/random/shuffled-indices.el:169` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/random/shuffled-indices.el#L169)

按可复现的伪随机次序遍历从零开始的编号，一轮内不重不漏。
未追加时不分配索引数组；追加的记录按批增长，而非按元素增长。

```el-signature
@assign(mode: "shared")
export class ShuffledIndices
```

**参数**：size 初始编号数量，必须为有限非负整数。

**参数**：seed 非负的精确整数种子。

### 示例：创建有种子的游标

```el
import { ShuffledIndices } from "el:random/index.el"
let indices = ShuffledIndices(100, 72)
let first = indices.next()
```
预期结果：`first` 是 0 到 99 的编号。

## ShuffledIndices.remainingHint {#api-04cedc3f83335dde385f}

源码：`src/stdlib/random/shuffled-indices.el:193` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/random/shuffled-indices.el#L193)

返回剩余编号的精确数量，不前进游标。

```el-signature
fn remainingHint(): RemainingCountHint
```

**返回类型**：[`RemainingCountHint`](../collections/sequences/remaining-count.md#api-c44d294d4afb4c41d7c7)

### 示例：读取剩余数量

```el
import { ShuffledIndices } from "el:random/index.el"
let indices = ShuffledIndices(3, 72)
indices.next()
let remaining = indices.remainingHint().exact
```
预期结果：`remaining` 为 2。

## ShuffledIndices.next {#api-b0b947830c349ff074e0}

源码：`src/stdlib/random/shuffled-indices.el:205` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/random/shuffled-indices.el#L205)

读出下一个尚未使用的编号；耗尽时返回 nil，之后仍可追加。

```el-signature
fn next(): Natural | nil_t
```

**返回类型**：[`Natural`](../number/integer-types.md#api-8ac361966b3f4b035f56) | [`nil_t`](../language/values.md#api-86357ad50ef0535f6333)

**返回值**：非负整数编号，或表示耗尽的 nil。

### 示例：读取单元素区间

```el
import { ShuffledIndices } from "el:random/index.el"
let indices = ShuffledIndices(1, 72)
let first = indices.next()
let end = indices.next()
```
预期结果：`first` 为 0，`end` 为 `nil`。

## ShuffledIndices.append {#api-789767186c16ebfcb7b6}

源码：`src/stdlib/random/shuffled-indices.el:223` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/random/shuffled-indices.el#L223)

将这一批新编号与所有未读编号重新洗牌，不改变已经读出的编号。

```el-signature
fn append(size: Natural)
```

**参数**：size 追加的数量（不是新总数），零不会重洗。

### 示例：混入新编号

```el
import { ShuffledIndices } from "el:random/index.el"
let indices = ShuffledIndices(3, 72)
indices.next()
indices.append(2)
let remaining = indices.remainingHint().exact
```
预期结果：`remaining` 为 4，已读编号不再出现。

## ShuffledIndices.iterator {#api-05abc011096b797c3e64}

源码：`src/stdlib/random/shuffled-indices.el:249` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/random/shuffled-indices.el#L249)

以标准迭代器读取同一个游标，不复制或重置位置。

```el-signature
fn iterator()
```

### 示例：用循环读取全部编号

```el
import { ShuffledIndices } from "el:random/index.el"
let sum = 0
for (let slot in ShuffledIndices(4, 72)) sum += slot
```
预期结果：`sum` 为 6。
