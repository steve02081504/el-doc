# collections/arrays/operations.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/collections.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 数组操作 {#api-0bf83efb11c5d50a2109}

源码：`src/stdlib/collections/arrays/operations.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/operations.el#L1)

对序列执行查询、变换和排序。

## any {#api-1fff05563d7e913b33e0}

源码：`src/stdlib/collections/arrays/operations.el:35` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/operations.el#L35)

判断序列中是否有元素满足谓词。

```el-signature
@optimize(using: optimize_array, data: @{ stage: "any", receiver: "argument" })
export fn any(values, predicate = => it): Bool
```

**返回类型**：[`Bool`](../../language/values.md#api-3f0af31783849ef30c6e)

**参数**：values 被检查的可迭代值。

**参数**：predicate 可省略的条件函数；省略时按元素本身的普通条件行为判断。

### 示例：检查是否存在正数

```el
import { any } from "el:collections/arrays/operations.el"
any(@[-2, 0, 5], => it > 0)
```
预期结果：真。

**返回值**：Bool；空来源返回 f。

### 示例：直接归约生成式的条件值

```el
import { any } from "el:collections/arrays/operations.el"
let result = any(a == b for let a in ..2 for let b in ..2) // t
```

## none {#api-1e145e1a1577e85ae421}

源码：`src/stdlib/collections/arrays/operations.el:52` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/operations.el#L52)

判断序列中没有元素满足谓词。

```el-signature
@optimize(using: optimize_array, data: @{ stage: "none", receiver: "argument" })
export fn none(values, predicate = => it): Bool
```

**返回类型**：[`Bool`](../../language/values.md#api-3f0af31783849ef30c6e)

**参数**：values 被检查的可迭代值。

**参数**：predicate 可省略的条件函数；省略时按元素本身的普通条件行为判断。

### 示例：检查是否没有负数

```el
import { none } from "el:collections/arrays/operations.el"
none(@[1, 2, 3], => it < 0)
```
预期结果：真。

**返回值**：Bool；空来源返回 t。

## all {#api-aac2646339bc62f9f5a9}

源码：`src/stdlib/collections/arrays/operations.el:73` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/operations.el#L73)

判断所有元素是否满足谓词；遇到首个不满足项时停止。

```el-signature
@optimize(using: optimize_array, data: @{ stage: "all", receiver: "argument" })
export fn all(values, predicate = => it): Bool
```

**返回类型**：[`Bool`](../../language/values.md#api-3f0af31783849ef30c6e)

**参数**：values 被检查的可迭代值。

**参数**：predicate 可省略的条件函数；省略时按元素本身的普通条件行为判断。

### 示例：检查序列中的每个值

```el
import { all } from "el:collections/arrays/operations.el"
all(@[1, 2, 3], => it > 0)
```
预期结果：真。

**返回值**：Bool；空来源返回 t。

### 示例：直接归约生成式的条件值

```el
import { all } from "el:collections/arrays/operations.el"
let result = all(a == b for let a in ..2 for let b in ..2) // f
```

## concat {#api-719bd5f02346e2576f74}

源码：`src/stdlib/collections/arrays/operations.el:90` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/operations.el#L90)

依次把两个序列的元素复制到新数组。

```el-signature
export fn concat(left, right)
```

**返回类型**：Array

**参数**：left 结果前段的序列。

**参数**：right 接在前段之后的序列。

### 示例：拼接两个数组

```el
import { concat } from "el:collections/arrays/operations.el"
concat(@[1, 2], @[3])
```
预期结果：[1, 2, 3]。

**返回值**：新数组。

## has {#api-ed0f03f2a383e28f9e0b}

源码：`src/stdlib/collections/arrays/operations.el:106` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/operations.el#L106)

判断序列是否包含与给定值相等的元素。

```el-signature
export fn has(values, value): Bool
```

**返回类型**：[`Bool`](../../language/values.md#api-3f0af31783849ef30c6e)

**参数**：values 提供元素比较操作的序列。

**参数**：value 要查找的值。

### 示例：检查数组是否包含元素

```el
import { has } from "el:collections/arrays/operations.el"
has(@["red", "blue"], "blue")
```
预期结果：真。

**返回值**：Bool。

## containsSequence {#api-a653c1259d3e9d5814b1}

源码：`src/stdlib/collections/arrays/operations.el:119` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/operations.el#L119)

判断连续片段是否在序列中出现。空片段总是匹配。

```el-signature
export fn containsSequence(values, pattern): Bool
```

**返回类型**：[`Bool`](../../language/values.md#api-3f0af31783849ef30c6e)

### 示例：在数组中查找相邻的两项

```el
import { containsSequence } from "el:collections/arrays/operations.el"
let found = containsSequence(@[10, 20, 30], @[20, 30])
```
found 为 t。

<span id="api-3e781a07fe2531eed17f"></span>

## map~transform {#api-aabb1564064c8bd3cf0f}

源码：`src/stdlib/collections/arrays/operations.el:132` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/operations.el#L132)

将变换函数应用于每个元素，并按原顺序收集结果。

```el-signature
@optimize(using: optimize_array, data: @{ stage: "map", receiver: "argument" })
export fn map(values, transform)
```

**参数**：values 输入序列。

**参数**：transform 接收一个元素并产生对应结果的函数。

### 示例：将数组元素加一

```el
import { map } from "el:collections/arrays/operations.el"
map(@[1, 2], => it + 1)
```
预期结果：[2, 3]。

**返回值**：保存变换结果的新数组。

## reduceOr {#api-2d211277de656c11a05b}

源码：`src/stdlib/collections/arrays/operations.el:155` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/operations.el#L155)

非空序列从首项开始按顺序归约；空序列调用 empty，单项序列不调用 combine。

```el-signature
export fn reduceOr(values, combine, empty)
```

**参数**：values 被归约的序列。

**参数**：combine 接收累计结果和当前项的可调用值。

**参数**：empty 零参数回调，仅在序列为空时执行。

**返回值**：归约结果，或 empty 的结果。

**失败与异常**：迭代、归约与空序列回调的异常原样传播，迭代器始终关闭。

### 示例：求和

```el
import { reduceOr } from "el:collections/arrays/operations.el"
reduceOr(@[1, 2, 3], (sum, value) => sum + value, () => 0)
```

## filter {#api-b8bf1cd68b49358dbdef}

源码：`src/stdlib/collections/arrays/operations.el:180` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/operations.el#L180)

保留满足谓词的元素，并保持其相对顺序。

```el-signature
@optimize(using: optimize_array, data: @{ stage: "filter", receiver: "argument" })
export fn filter(values, predicate)
```

**参数**：values 输入序列。

**参数**：predicate 接收元素并返回布尔值的函数。

### 示例：筛选奇数

```el
import { filter } from "el:collections/arrays/operations.el"
filter(@[1, 2, 3], => it % 2 == 1)
```
预期结果：[1, 3]。

**返回值**：保存符合谓词元素的新数组。

## drop {#api-6f4f6cc4e32930aa04c8}

源码：`src/stdlib/collections/arrays/operations.el:198` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/operations.el#L198)

跳过指定数量的前置元素并复制剩余元素。

```el-signature
@optimize(using: optimize_array, data: @{ stage: "drop", receiver: "argument", prepare: normalize_count })
export fn drop(values, count: UnsignedInteger)
```

**参数**：values 输入序列。

**参数**：count 要跳过的元素数，以 UnsignedInteger 表示。

### 示例：跳过第一个元素

```el
import { drop } from "el:collections/arrays/operations.el"
drop(@[1, 2, 3], 1)
```
预期结果：[2, 3]。

**返回值**：跳过指定前缀后的新数组。

## take {#api-9aad8a70644d002e329e}

源码：`src/stdlib/collections/arrays/operations.el:220` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/operations.el#L220)

复制序列开头至多指定数量的元素。

```el-signature
@optimize(using: optimize_array, data: @{ stage: "take", receiver: "argument", prepare: normalize_count })
export fn take(values, count: UnsignedInteger)
```

**参数**：values 输入序列。

**参数**：count 最多复制的元素数，以 UnsignedInteger 表示。

### 示例：取得前两个元素

```el
import { take } from "el:collections/arrays/operations.el"
take(@[1, 2, 3], 2)
```
预期结果：[1, 2]。

**返回值**：输入前缀的新数组。

## each {#api-abd0044e05f4d936ba48}

源码：`src/stdlib/collections/arrays/operations.el:239` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/operations.el#L239)

按迭代顺序对每个元素调用回调。

```el-signature
@optimize(using: optimize_array, data: @{ stage: "each", receiver: "argument" })
export fn each(values, callback): nil_t
```

**返回类型**：[`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

**参数**：values 输入序列。

**参数**：callback 接收一个元素的函数。

### 示例：按顺序访问元素

```el
import { each } from "el:collections/arrays/operations.el"
each(@[1, 2], => it)
```
预期结果：回调依次接收 1 和 2。

**返回值**：nil_t。

## index_of {#api-1d673464d0f4a1e9259f}

源码：`src/stdlib/collections/arrays/operations.el:255` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/operations.el#L255)

返回首个与目标值相等的元素下标；未找到时返回 nil。

```el-signature
export fn index_of(values, wanted): Number | nil_t
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4) | [`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

**参数**：values 输入序列。

**参数**：wanted 要查找的值。

### 示例：查找元素下标

```el
import { index_of } from "el:collections/arrays/operations.el"
index_of(@[4, 7, 9], 7)
```
预期结果：1。

**返回值**：从零开始的整数下标，或 nil。

## last_index_of {#api-50a8a16bb0d13ccfc3a9}

源码：`src/stdlib/collections/arrays/operations.el:275` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/operations.el#L275)

从末尾向前查找与目标值相等的元素。

```el-signature
export fn last_index_of(values, wanted): Number | nil_t
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4) | [`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

**参数**：values 支持 count 和下标读取的序列。

**参数**：wanted 要查找的值。

**返回值**：从零开始的末个匹配下标，或 nil。

### 示例：查找末个匹配

```el
import { last_index_of } from "el:collections/arrays/operations.el"
last_index_of(@[1, 2, 1], 1)
```
预期结果：2。

## find {#api-460916110d52e2afe0bc}

源码：`src/stdlib/collections/arrays/operations.el:301` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/operations.el#L301)

返回首个满足谓词的值；没有匹配项时返回 nil。

```el-signature
@optimize(using: optimize_array, data: @{ stage: "find", receiver: "argument" })
export fn find(values, predicate)
```

**参数**：values 输入序列。

**参数**：predicate 接收元素并返回布尔值的函数。

### 示例：查找首个奇数

```el
import { find } from "el:collections/arrays/operations.el"
find(@[2, 4, 5], => it % 2 == 1)
```
预期结果：5。

**返回值**：首个匹配值；匹配值可以是 nil、f 或零。未命中时返回 nil。

**注意**：只判断是否存在匹配时使用 any(predicate)。匹配位置用 findIndex(predicate)，以 isnot nil_t 检查结果。

### 示例：一次遍历取得首个匹配的下标和元素

```el
let found = find(enumerate(@[nil, 7]), entry => entry.value is nil_t)
if (found isnot nil_t) console.stdout.writeLine(found.index)
```

## findIndex {#api-cb6954016fef68318e3b}

源码：`src/stdlib/collections/arrays/operations.el:315` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/operations.el#L315)

按迭代顺序返回首个匹配项的零基下标。没有匹配时返回 nil。

```el-signature
export fn findIndex(values, predicate): Number | nil_t
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4) | [`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

### 示例：查找第一个大于 10 的位置

```el
import { findIndex } from "el:collections/arrays/operations.el"
let position = findIndex(@[3, 12, 20], value => value > 10)
```
position 为 1。

## find_index {#api-7e95e21aee4d0391c23b}

源码：`src/stdlib/collections/arrays/operations.el:334` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/operations.el#L334)

按下标递增顺序查找首个满足谓词的元素。

```el-signature
export fn find_index(values, predicate): Number | nil_t
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4) | [`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

**参数**：values 支持 count 和下标读取的序列。

**参数**：predicate 接收一个元素并返回布尔值的函数。

**返回值**：从零开始的匹配下标，或 nil。

### 示例：查找首个匹配下标

```el
import { find_index } from "el:collections/arrays/operations.el"
find_index(@[1, 2, 3], => it > 1)
```

## find_last_index {#api-93eb1a48b92e3c419f6e}

源码：`src/stdlib/collections/arrays/operations.el:352` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/operations.el#L352)

按下标递减顺序查找首个满足谓词的元素。

```el-signature
export fn find_last_index(values, predicate): Number | nil_t
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4) | [`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

**参数**：values 支持 count 和下标读取的序列。

**参数**：predicate 接收一个元素并返回布尔值的函数。

**返回值**：从零开始的匹配下标，或 nil。

### 示例：查找末个匹配下标

```el
import { find_last_index } from "el:collections/arrays/operations.el"
find_last_index(@[1, 2, 3], => it > 1)
```

## find_last {#api-e4b243086fa3bbe7c974}

源码：`src/stdlib/collections/arrays/operations.el:371` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/operations.el#L371)

从末尾向前查找满足谓词的值。

```el-signature
export fn find_last(values, predicate)
```

**参数**：values 支持 count 和下标读取的序列。

**参数**：predicate 接收一个元素并返回布尔值的函数。

**返回值**：匹配值或 nil；命中 nil 与没有匹配项不可区分。

### 示例：查找末个匹配值

```el
import { find_last } from "el:collections/arrays/operations.el"
find_last(@[1, 2, 3], => it > 1)
```

## find_or_add {#api-067148f9a59780a84648}

源码：`src/stdlib/collections/arrays/operations.el:394` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/operations.el#L394)

查找满足谓词的元素；若不存在则创建、追加并返回新元素。

```el-signature
export fn find_or_add(values, predicate, create)
```

**参数**：values 支持 push 的可变序列。

**参数**：predicate 查找谓词。

**参数**：create 无参数的创建函数。

### 示例：找不到时追加新值

```el
import { find_or_add } from "el:collections/arrays/operations.el"
let values = @[1, 3]
find_or_add(values, => it == 2, => 2)
```
预期结果：2。

**返回值**：已存在的匹配值，或创建并追加的新值。

## sorted {#api-6e3ba81e5d651be3b8d2}

源码：`src/stdlib/collections/arrays/operations.el:413` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/operations.el#L413)

对输入副本排序并返回排序结果，输入保持不变。

```el-signature
@optimize(using: optimize_sort, data: @{ receiver: "argument", independent: t, copy: copy_sort_input, dispatch: automatic_sort_with, pass: insertion_pass, tail: insertion_tail, ascending: ascending, merge: merge_sort, adaptive: adaptive_number_sort, insertion: insertion_sort, bucket: bounded_number_sort })
export fn sorted(values, less = (left, right) => left < right, strategy = nil)
```

**参数**：values 支持迭代且其副本可排序。

**参数**：less 当左值应排在右值之前时返回真。

**参数**：strategy 显式策略使用独立内存工作区。省略时按数组能力选择稳定排序。

**返回值**：排序后的新序列；输入通过复制路径排序，不原地修改。

### 示例：排序数组副本

```el
import { sorted } from "el:collections/arrays/operations.el"
sorted(@[3, 1, 2])
```
预期结果：[1, 2, 3]。

## sortedBy {#api-d399127a79081b331b88}

源码：`src/stdlib/collections/arrays/operations.el:433` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/operations.el#L433)

先浅复制全部元素，再按来源顺序为每个槽调用一次 key，稳定地按缓存键升序排列。

```el-signature
export fn sortedBy(values, key)
```

**参数**：values 可迭代的输入序列。

**参数**：key 接收元素并返回可用 < 比较的键。

**返回值**：排序后的独立数组。

**失败与异常**：复制、提取键、比较或结果构造失败时传播异常。

### 示例：按除以二的余数稳定排序

```el
import { sortedBy } from "el:collections/arrays/operations.el"
console.stdout.writeLine(sortedBy(@[4, 1, 3, 2], value => value % 2).join(", "))
```
```text
4, 2, 1, 3
```

## reverse {#api-e7e440001fd92e7e7aab}

源码：`src/stdlib/collections/arrays/operations.el:459` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/operations.el#L459)

按相反顺序复制序列元素到新数组，不改写来源。

```el-signature
export fn reverse(values)
```

**参数**：values 支持按下标读取的输入序列。

### 示例：反向复制数组

```el
import { reverse } from "el:collections/arrays/operations.el"
reverse(@[1, 2, 3])
```
预期结果：[3, 2, 1]。

**返回值**：顺序反转的新数组；元素遵守自身的 Copy/shared 合同。
