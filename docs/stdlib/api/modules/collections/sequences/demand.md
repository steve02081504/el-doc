# collections/sequences/demand.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/collections.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 成员总览

- [SequenceCursor.remainingHint](#api-9a3e0869f92a6f27863a)
- [Sequence.findEntry](#api-70b5cf86e06d4a0287bc)
- [Sequence.findLastEntry](#api-a498b0d618ecac911ad4)
- [Sequence.consume](#api-45dc347b6a31d11d535a)
- [Sequence.drop](#api-20db4321c06f72ac55a5)
- [Sequence.take](#api-b415cd6c8b485fb55cfc)
- [Sequence.slice](#api-1a13690071622bccebd0)
- [Sequence.map](#api-a9dd3fbd45fbdbc235ae)
- [Sequence.filter](#api-779750da0080921fdd71)
- [Sequence.collect](#api-12bd7b94b2871a2ffb6c)
- [Sequence.reduce](#api-360f4e25fe583cbb6e9b)
- [Sequence.sum](#api-f18006015ef6f920209d)

## 惰性序列 {#api-7a16f7a075763e8cea09}

源码：`src/stdlib/collections/sequences/demand.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sequences/demand.el#L1)

提供按需迭代、变换、筛选、切片及物化消费的序列接口。

## SequenceCursor.remainingHint {#api-9a3e0869f92a6f27863a}

源码：`src/stdlib/collections/sequences/demand.el:72` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sequences/demand.el#L72)

返回当前剩余数量的可选提示。不读元素、不调用生产者；无提示返回 nil，结束后返回精确零。

```el-signature
fn remainingHint(): RemainingCountHint | nil_t
```

**返回类型**：[`RemainingCountHint`](remaining-count.md#api-c44d294d4afb4c41d7c7) | [`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

### 示例：开始时数量未知，消费到结束后为零

```el
import { SequenceCursor } from "el:collections/sequences/demand.el"
import { IterationStep } from "el:collections/sequences/iteration-step.el"
let cursor = SequenceCursor(() => IterationStep<element: any>(), () => {})
console.stdout.writeLine(cursor.remainingHint() is nil_t)
let final = cursor.next()
let hint = cursor.remainingHint()
if (hint isnot nil_t) console.stdout.writeLine(hint.exact)
```

## SequenceCursor {#api-5b9aab7f52115e710d71}

源码：`src/stdlib/collections/sequences/demand.el:224` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sequences/demand.el#L224)

逐项推进的共享游标，拥有拉取和清理回调。类型别名的元素类型为 any；用迭代步骤的 done 区分元素和结束。

```el-signature
export let SequenceCursor: type
```

**类型**：[`type`](../../../../../reference/language/types.md)

### 示例：创建一次拉取就结束的游标

```el
import { SequenceCursor } from "el:collections/sequences/demand.el"
import { IterationStep } from "el:collections/sequences/iteration-step.el"
let cursor = SequenceCursor(() => IterationStep<element: any>(), () => {})
let last = cursor.next()
console.stdout.writeLine(last.done)
```

## Sequence.findEntry {#api-70b5cf86e06d4a0287bc}

源码：`src/stdlib/collections/sequences/demand.el:247` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sequences/demand.el#L247)

按迭代顺序查找首个满足谓词的元素。谓词接收元素，命中时返回包含零基下标和值的条目，即使值为 nil。未命中时返回 nil。

```el-signature
fn findEntry(predicate): EnumerationEntry<element: element> | nil_t
```

**返回类型**：[`EnumerationEntry`](../../../types.md#api-39572bbaac0d09349eff)<element: [`element`](../../../types.md#api-51dbc689180be5f6f128)> | [`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

### 示例：报告首个合格样本的索引和数值

```el
let samples = lazy @[12, 31, 45]
let hit = samples.findEntry(value => value > 20)
if (hit isnot nil_t) console.stdout.writeLine(hit.index, ": ", hit.value)
```

## Sequence.findLastEntry {#api-a498b0d618ecac911ad4}

源码：`src/stdlib/collections/sequences/demand.el:256` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sequences/demand.el#L256)

按迭代顺序消费至结束，返回末个满足谓词的元素的零基下标和值，即使值为 nil。未命中时返回 nil。

```el-signature
fn findLastEntry(predicate): EnumerationEntry<element: element> | nil_t
```

**返回类型**：[`EnumerationEntry`](../../../types.md#api-39572bbaac0d09349eff)<element: [`element`](../../../types.md#api-51dbc689180be5f6f128)> | [`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

### 示例：找到有限序列中最后一个超过阈值的样本

```el
let samples = lazy @[12, 31, 45, 8]
let last = samples.findLastEntry(value => value > 20)
if (last isnot nil_t) console.stdout.writeLine(last.index, ": ", last.value)
```

## Sequence.consume {#api-45dc347b6a31d11d535a}

源码：`src/stdlib/collections/sequences/demand.el:273` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sequences/demand.el#L273)

完整迭代并丢弃所有元素，以触发序列中的按需计算与清理。

```el-signature
fn consume()
```

### 示例：消费全部序列

```el
let numbers = lazy @[1, 2, 3]
numbers.consume()
```

## Sequence.drop {#api-20db4321c06f72ac55a5}

源码：`src/stdlib/collections/sequences/demand.el:309` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sequences/demand.el#L309)

返回跳过前 count 个元素后的惰性序列。

```el-signature
fn drop(count: Number): SequenceOf<element: element>
```

**返回类型**：[`SequenceOf`](../../../types.md#api-ead95aa0e7e52bcd6fe4)<element: [`element`](../../../types.md#api-51dbc689180be5f6f128)>

**参数**：count 要跳过的非负整数个数。

**返回值**：延迟读取后续元素的序列。

### 示例：跳过首两项

```el
console.stdout.writeLine(lazy @[1, 2, 3].drop(2).collect().join(", "))
```

## Sequence.take {#api-b415cd6c8b485fb55cfc}

源码：`src/stdlib/collections/sequences/demand.el:321` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sequences/demand.el#L321)

返回最多取前 count 个元素的惰性序列；后续元素不会被求值。

```el-signature
fn take(count: Number): SequenceOf<element: element>
```

**返回类型**：[`SequenceOf`](../../../types.md#api-ead95aa0e7e52bcd6fe4)<element: [`element`](../../../types.md#api-51dbc689180be5f6f128)>

**参数**：count 要取的非负整数个数。

**返回值**：最多含 count 个元素的序列。

### 示例：只取前两项

```el
console.stdout.writeLine(lazy @[1, 2, 3].take(2).collect().join(", "))
```

## Sequence.slice {#api-1a13690071622bccebd0}

源码：`src/stdlib/collections/sequences/demand.el:333` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sequences/demand.el#L333)

按半开或闭合的非负整数下标区间惰性取值，最多读取到来源末尾。反向区间返回空序列。

```el-signature
fn slice(range: NumericRange | CountedIndexRange): SequenceOf<element: element>
```

**返回类型**：[`SequenceOf`](../../../types.md#api-ead95aa0e7e52bcd6fe4)<element: [`element`](../../../types.md#api-51dbc689180be5f6f128)>

**参数**：range 要保留的零基下标区间。

**返回值**：区间对应的惰性序列。

### 示例：取中间两项

```el
console.stdout.writeLine(lazy @[1, 2, 3, 4].slice(1..3).collect().join(", "))
```

## Sequence.map {#api-a9dd3fbd45fbdbc235ae}

源码：`src/stdlib/collections/sequences/demand.el:354` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sequences/demand.el#L354)

按需对每个元素应用转换函数，返回新的惰性序列。

```el-signature
fn map(transform)
```

**参数**：transform 将元素转换为新值的函数。

**返回值**：惰性变换序列。

### 示例：延迟加倍元素

```el
console.stdout.writeLine(lazy @[1, 2].map(value => value * 2).collect().join(", "))
```

## Sequence.filter {#api-779750da0080921fdd71}

源码：`src/stdlib/collections/sequences/demand.el:373` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sequences/demand.el#L373)

按需保留谓词为真的元素。

```el-signature
fn filter(predicate): SequenceOf<element: element>
```

**返回类型**：[`SequenceOf`](../../../types.md#api-ead95aa0e7e52bcd6fe4)<element: [`element`](../../../types.md#api-51dbc689180be5f6f128)>

**参数**：predicate 接收元素并返回布尔值的函数。

**返回值**：惰性筛选序列。

### 示例：延迟筛选正数

```el
console.stdout.writeLine(lazy @[-1, 2, 3].filter(value => value > 0).collect().join(", "))
```

## Sequence.collect {#api-12bd7b94b2871a2ffb6c}

源码：`src/stdlib/collections/sequences/demand.el:396` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sequences/demand.el#L396)

迭代至序列结束，并将产生的元素收集到数组。

```el-signature
fn collect(): element[]
```

**返回类型**：[`element`](../../../types.md#api-51dbc689180be5f6f128)[]

**返回值**：按迭代顺序排列的数组。

### 示例：物化序列

```el
let values = lazy @[1, 2, 3].collect()
console.stdout.writeLine(values.count)
```

## Sequence.reduce {#api-360f4e25fe583cbb6e9b}

源码：`src/stdlib/collections/sequences/demand.el:404` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sequences/demand.el#L404)

从 initial 开始，按迭代顺序调用 reducer(累计值, 元素)。空序列返回 initial。

```el-signature
fn reduce(initial, reducer)
```

### 示例：按消费顺序累加样本，不先物化

```el
let samples = lazy @[12, 31, 45]
console.stdout.writeLine(samples.reduce(0, (total, item) => total + item))
```

## Sequence.sum {#api-f18006015ef6f920209d}

源码：`src/stdlib/collections/sequences/demand.el:413` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sequences/demand.el#L413)

按序累加所有元素，初始累加值由调用方指定。

```el-signature
fn sum(initial)
```

**参数**：initial 累加初值。

**返回值**：最终累加值。

### 示例：对惰性数列求和

```el
console.stdout.writeLine(lazy @[1, 2, 3].sum(0))
```

## Sequence {#api-f1b57111a81f88477e0f}

源码：`src/stdlib/collections/sequences/demand.el:425` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sequences/demand.el#L425)

表示可重新打开迭代器的惰性元素序列；每次迭代按需计算元素。

```el-signature
export let Sequence: type
```

**类型**：[`type`](../../../../../reference/language/types.md)

### 示例：映射并筛选惰性值

```el
let numbers = lazy @[1, 2, 3, 4]
let result = numbers.map(value => value * 2).filter(value => value > 4).collect()
console.stdout.writeLine(result.join(", "))
```
