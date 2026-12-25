# collections/arrays/dynamic.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/collections.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 成员总览

- [Array.count](#api-dc53f1b7c7bb205456fe)
- [ResizableArrayBase.compact](#api-2d0e6ad8ca92b1449b77)
- [ResizableArrayBase.pushFront](#api-5a41fdce5f83509a922c)
- [Array.any](#api-3e72c76a32bca390629b)
- [Array.all](#api-8981ea4aa2a88e2d41b5)
- [Array.filter](#api-e9c5cd664038d0ffd435)
- [Array.drop](#api-effa05c31b8b8f5e7352)
- [Array.take](#api-c5fa66ab34cdd427c5c8)
- [Array.indexOf](#api-ecbded967606961a0653)
- [Array.lastIndexOf](#api-cff140a5b29c28e662f2)
- [Array.find](#api-866538ff33791d0ec19a)
- [Array.findEntry](#api-c718e98f90ab50a3db85)
- [Array.findLastEntry](#api-e4ccfe9a9287df56e11d)
- [Array.findIndex](#api-632fabd9f6338d6ce759)
- [Array.findLastIndex](#api-c3ff93098165e551ff0a)
- [Array.findLast](#api-0c516e2b015251cfd317)
- [Array.sorted](#api-a74159e47fec961f7db3)
- [Array.reverse](#api-87bcb7d8c6070a3515c9)
- [Array.slice](#api-798006d6685ff5c33c0b)
- [Array.sliceClamped](#api-e0a3a8d0e4a021feebae)
- [Array.join](#api-2f72f73fba18bd804573)
- [Array.map](#api-1721eda4a7e77ea6fcdc)
- [Array.reduce](#api-28af2b38210f1ace265f)
- [Array.reduceOr](#api-451e6974bf33b2ba3eb0)
- [Array.has](#api-49c6f26fc5af0733e153)
- [ResizableArray.push](#api-e350fd886f0f6440e62e)
- [ResizableArray.pushFront](#api-700369383dbf0bcd7027)
- [ResizableArray.pushIfAbsent](#api-0e88e5a16d979ae3c554)
- [ResizableArray.pop](#api-bfa906633a204ece71ed)
- [ResizableArray.popFront](#api-b4454d6a090b066a8f51)
- [ResizableArray.clear](#api-a614e36ac0d263686cf2)
- [ResizableArray.findOrAdd](#api-a54b44c3eea34dab6d75)

## 动态数组 {#api-ac2cbfeb62dc24b1405f}

源码：`src/stdlib/collections/arrays/dynamic.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/dynamic.el#L1)

提供可变长数组类型及映射、过滤、查找、切片、排序和拼接操作。

## Array.count {#api-dc53f1b7c7bb205456fe}

源码：`src/stdlib/collections/arrays/dynamic.el:63` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/dynamic.el#L63)

返回数组中当前元素数量。

```el-signature
@valueDomain(projection: "length")
	virtual get count(): Natural
```

**返回类型**：[`Natural`](../../number/integer-types.md#api-463502a3ebd53d95a880)

**返回值**：数组长度，以精确的 Natural 表示。

### 示例：读取数组长度

```el
console.stdout.writeLine(@[10, 20, 30].count)
```

## ResizableArrayBase {#api-37042a7e6fdbd6a4ce4c}

源码：`src/stdlib/collections/arrays/dynamic.el:86` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/dynamic.el#L86)

可变长数组的共享基类，供调用方在不指定元素类型时访问同一个数组。

```el-signature
@assign(mode: "shared")
export class ResizableArrayBase extends @shared Array
```

### 示例：通过基类引用追加元素

```el
import { ResizableArrayBase } from "el:collections/arrays/dynamic.el"
let readings = @[18]
let resizable: ResizableArrayBase = readings
resizable.push(21)
console.stdout.writeLine(readings[1])
```

```text
21
```

## ResizableArrayBase.compact {#api-2d0e6ad8ca92b1449b77}

源码：`src/stdlib/collections/arrays/dynamic.el:94` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/dynamic.el#L94)

释放可回收的预留存储，保留元素及顺序；可能使物理元素引用失效。

```el-signature
virtual fn compact()
```

### 示例：回收数组预留容量

```el
let values = @[1, 2, 3]
values.compact()
```

## ResizableArrayBase.pushFront {#api-5a41fdce5f83509a922c}

源码：`src/stdlib/collections/arrays/dynamic.el:122` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/dynamic.el#L122)

将元素插入数组开头，并返回数组。

```el-signature
@valueDomain(effect: "prepend_element", returns: "receiver")
	@discardable fn pushFront(value): ResizableArrayBase
```

**返回类型**：[`ResizableArrayBase`](dynamic.md#api-37042a7e6fdbd6a4ce4c)

**参数**：value 要插入的元素。

**返回值**：当前数组。

### 示例：在开头插入元素

```el
import { ResizableArrayBase } from "el:collections/arrays/dynamic.el"
let values: ResizableArrayBase = @[10, 20]
values.pushFront(0)
console.stdout.writeLine(values[0])
```

## Array {#api-02f04934b15030edb96d}

源码：`src/stdlib/collections/arrays/dynamic.el:167` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/dynamic.el#L167)

创建带元素类型的数组接口，实例支持索引读写和常用遍历操作。

```el-signature
@inferConstruction
export fn Array<element: type>: type
```

**返回类型**：[`type`](../../../../../reference/language/types.md)

**参数**：element 数组元素类型。

**返回值**：可实例化的 Array 类型。

### 示例：通过数组接口读取元素

```el
let values = @[1, 2]
console.stdout.writeLine(values[1])
console.stdout.writeLine(values.count)
```

## Array.any {#api-3e72c76a32bca390629b}

源码：`src/stdlib/collections/arrays/dynamic.el:204` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/dynamic.el#L204)

判断是否至少有一个元素满足谓词；找到首个匹配项后即停止遍历。

```el-signature
fn any(predicate): Bool
```

**返回类型**：[`Bool`](../../language/values.md#api-3f0af31783849ef30c6e)

**参数**：predicate 接收元素并返回布尔值的函数。

**返回值**：存在匹配元素时为真。

### 示例：判断数组是否含大数

```el
console.stdout.writeLine(@[1, 30, 2].any => it > 20)
```

## Array.all {#api-8981ea4aa2a88e2d41b5}

源码：`src/stdlib/collections/arrays/dynamic.el:215` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/dynamic.el#L215)

判断所有元素是否都满足谓词；遇到首个不匹配项后即停止遍历。

```el-signature
fn all(predicate): Bool
```

**返回类型**：[`Bool`](../../language/values.md#api-3f0af31783849ef30c6e)

**参数**：predicate 接收元素并返回布尔值的函数。

**返回值**：全部匹配时为真；空数组返回真。

### 示例：检查数值范围

```el
console.stdout.writeLine(@[1, 2, 3].all => it > 0)
```

## Array.filter {#api-e9c5cd664038d0ffd435}

源码：`src/stdlib/collections/arrays/dynamic.el:226` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/dynamic.el#L226)

保留谓词返回真的元素，并按原有顺序组成新数组。

```el-signature
fn filter(predicate)
```

**参数**：predicate 接收一个元素并返回布尔值的函数。

**返回值**：满足谓词的元素数组。

### 示例：筛选较大的数

```el
let values = @[10, 30, 20]
let large = values.filter => it > 15
console.stdout.writeLine(large.join(", "))
```

## Array.drop {#api-effa05c31b8b8f5e7352}

源码：`src/stdlib/collections/arrays/dynamic.el:240` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/dynamic.el#L240)

返回跳过开头指定数量元素后的数组。

```el-signature
@optimize(using: optimize_array, data: @{ stage: "drop", receiver: "member", prepare: normalize_count })
		fn drop(count: Natural)
```

**参数**：count 要跳过的元素数。

**返回值**：新数组，不改变原数组。

### 示例：跳过首项

```el
console.stdout.writeLine(@[1, 2, 3].drop(1).join(", "))
```

## Array.take {#api-c5fa66ab34cdd427c5c8}

源码：`src/stdlib/collections/arrays/dynamic.el:249` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/dynamic.el#L249)

返回开头指定数量的元素组成的新数组。

```el-signature
@optimize(using: optimize_array, data: @{ stage: "take", receiver: "member", prepare: normalize_count })
		fn take(count: Natural)
```

**参数**：count 要保留的元素数。

**返回值**：最多含 count 个元素的新数组。

### 示例：取前两项

```el
console.stdout.writeLine(@[1, 2, 3].take(2).join(", "))
```

## Array.indexOf {#api-ecbded967606961a0653}

源码：`src/stdlib/collections/arrays/dynamic.el:277` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/dynamic.el#L277)

查找与给定值相等的第一个元素位置。

```el-signature
fn indexOf(value: element): Natural | nil_t
```

**返回类型**：[`Natural`](../../number/integer-types.md#api-463502a3ebd53d95a880) | [`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

**参数**：value 要查找的元素。

**返回值**：首个匹配下标；未找到时返回 nil。

### 示例：查找数组元素

```el
console.stdout.writeLine(@[10, 20, 30].indexOf(20))
```

## Array.lastIndexOf {#api-cff140a5b29c28e662f2}

源码：`src/stdlib/collections/arrays/dynamic.el:285` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/dynamic.el#L285)

从数组末尾向前查找与给定值相等的元素。

```el-signature
fn lastIndexOf(value: element): Natural | nil_t
```

**返回类型**：[`Natural`](../../number/integer-types.md#api-463502a3ebd53d95a880) | [`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

**参数**：value 要查找的元素。

**返回值**：从零开始的末个匹配下标；未找到时返回 nil。

### 示例：查找重复元素的最后一次出现

```el
console.stdout.writeLine(@[10, 20, 10].lastIndexOf(10))
```

## Array.find {#api-866538ff33791d0ec19a}

源码：`src/stdlib/collections/arrays/dynamic.el:293` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/dynamic.el#L293)

返回首个满足谓词的元素，未命中时返回 nil。可用 findEntry 区分命中 nil 与未命中。

```el-signature
@optimize(using: optimize_array, data: @{ stage: "find", receiver: "member" })
		fn find(predicate)
```

### 示例：选择第一笔超过预算的支出

```el
let expenses = @[12, 31, 45]
console.stdout.writeLine(expenses.find(value => value > 20))
```

## Array.findEntry {#api-c718e98f90ab50a3db85}

源码：`src/stdlib/collections/arrays/dynamic.el:301` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/dynamic.el#L301)

从头查找满足谓词的元素，返回包含零基 index 和 value 的记录。未命中时返回 nil。

```el-signature
fn findEntry(predicate): EnumerationEntry<element: element> | nil_t
```

**返回类型**：[`EnumerationEntry`](../../../types.md#api-39572bbaac0d09349eff)<element: `element`> | [`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

未解析：`element`

### 示例：查找值为 nil 的元素

```el
let entry = @[nil, 7].findEntry => it is nil_t
if (entry isnot nil_t) console.stdout.writeLine(entry.index)
```

## Array.findLastEntry {#api-e4ccfe9a9287df56e11d}

源码：`src/stdlib/collections/arrays/dynamic.el:309` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/dynamic.el#L309)

从尾查找满足谓词的元素。命中时返回包含零基下标和值的条目，即使值为 nil。未命中时返回 nil。

```el-signature
fn findLastEntry(predicate): EnumerationEntry<element: element> | nil_t
```

**返回类型**：[`EnumerationEntry`](../../../types.md#api-39572bbaac0d09349eff)<element: `element`> | [`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

未解析：`element`

### 示例：找出最后一笔大额支出的原位置

```el
let expenses = @[12, 31, 45, 8]
let hit = expenses.findLastEntry(value => value > 20)
if (hit isnot nil_t) console.stdout.writeLine(hit.index, ": ", hit.value)
```

## Array.findIndex {#api-632fabd9f6338d6ce759}

源码：`src/stdlib/collections/arrays/dynamic.el:315` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/dynamic.el#L315)

从头查找满足谓词的元素，返回从零开始的下标或 nil。

```el-signature
fn findIndex(predicate): Natural | nil_t
```

**返回类型**：[`Natural`](../../number/integer-types.md#api-463502a3ebd53d95a880) | [`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

### 示例：查找首个匹配下标

```el
@[1, 2, 3].findIndex => it > 1
```

## Array.findLastIndex {#api-c3ff93098165e551ff0a}

源码：`src/stdlib/collections/arrays/dynamic.el:321` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/dynamic.el#L321)

从尾查找满足谓词的元素，返回从零开始的下标或 nil。

```el-signature
fn findLastIndex(predicate): Natural | nil_t
```

**返回类型**：[`Natural`](../../number/integer-types.md#api-463502a3ebd53d95a880) | [`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

### 示例：查找末个匹配下标

```el
@[1, 2, 3].findLastIndex => it > 1
```

## Array.findLast {#api-0c516e2b015251cfd317}

源码：`src/stdlib/collections/arrays/dynamic.el:327` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/dynamic.el#L327)

从尾查找满足谓词的元素，返回匹配值或 nil。

```el-signature
fn findLast(predicate)
```

### 示例：查找末个匹配值

```el
@[1, 2, 3].findLast => it > 1
```

## Array.sorted {#api-a74159e47fec961f7db3}

源码：`src/stdlib/collections/arrays/dynamic.el:338` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/dynamic.el#L338)

按比较函数排序并返回新数组，保留原数组不变。

```el-signature
fn sorted(less = (left, right) => left < right, strategy = nil)
```

**参数**：less 当左值应排在右值之前时返回真的比较函数。

**参数**：strategy 显式策略使用独立内存工作区，省略时按存储能力选择。

**返回值**：排序后的新数组。

### 示例：排序数值

```el
let ordered = @[3, 1, 2].sorted()
console.stdout.writeLine(ordered.join(", "))
```

## Array.reverse {#api-87bcb7d8c6070a3515c9}

源码：`src/stdlib/collections/arrays/dynamic.el:347` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/dynamic.el#L347)

返回元素顺序相反的新数组，不改变原数组。

```el-signature
fn reverse()
```

**返回值**：反转顺序的数组副本。

### 示例：保留原数组并取反序副本

```el
let values = @[1, 2, 3]
console.stdout.writeLine(values.reverse().join(", "))
```

## Array.slice {#api-798006d6685ff5c33c0b}

源码：`src/stdlib/collections/arrays/dynamic.el:356` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/dynamic.el#L356)

严格复制指定的下标区间，反向区间返回空数组。

```el-signature
fn slice(range)
```

**参数**：range 半开或闭合的整数下标区间。

**返回值**：长度静态已知时返回定长数组，否则返回变长数组。

### 示例：取中间两个元素

```el
let middle = @[10, 20, 30, 40].slice(1..3)
console.stdout.writeLine(middle[0], middle[1])
```

## Array.sliceClamped {#api-e0a3a8d0e4a021feebae}

源码：`src/stdlib/collections/arrays/dynamic.el:365` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/dynamic.el#L365)

将整数端点夹到有效下标范围，再复制区间。反向区间返回空数组。

```el-signature
fn sliceClamped(range): DynamicArray<element: element>
```

**返回类型**：[`DynamicArray`](dynamic.md#api-1d30e7929db536315a31)<element: `element`>

未解析：`element`

**参数**：range 半开或闭合的整数下标区间。

**返回值**：区间内容的变长数组副本。

### 示例：复制数组片段

```el
let copy = @[10, 20, 30].sliceClamped(1..3)
console.stdout.writeLine(copy.join(", "))
```

## Array.join {#api-2f72f73fba18bd804573}

源码：`src/stdlib/collections/arrays/dynamic.el:375` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/dynamic.el#L375)

将元素依次转换为文本并用分隔文本连接。

```el-signature
fn join(separator: Text = Text()): Text
```

**返回类型**：[`Text`](../../text/text.md#api-6116e54b075df026a90a)

**参数**：separator 元素之间插入的文本，默认为空文本。

**返回值**：连接后的文本。

### 示例：用逗号连接单词

```el
let words = @["red", "blue"]
console.stdout.writeLine(words.join(", "))
```

## Array.map {#api-1721eda4a7e77ea6fcdc}

源码：`src/stdlib/collections/arrays/dynamic.el:386` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/dynamic.el#L386)

按原顺序对每个元素调用转换函数，并返回转换结果数组。

```el-signature
fn map(transform)
```

**参数**：transform 接收一个元素并返回新值的函数。

**返回值**：转换后的数组。

### 示例：将数值加倍

```el
let doubled = @[1, 2, 3].map => it * 2
console.stdout.writeLine(doubled.join(", "))
```

## Array.reduce {#api-28af2b38210f1ace265f}

源码：`src/stdlib/collections/arrays/dynamic.el:393` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/dynamic.el#L393)

从 initial 开始，按元素顺序调用 reducer(累计值, 元素)。空数组返回 initial。

```el-signature
fn reduce(initial, reducer)
```

### 示例：加总当日支出并保留期初欠款

```el
let expenses = @[12, 31, 45]
console.stdout.writeLine(expenses.reduce(5, (total, amount) => total + amount))
```

## Array.reduceOr {#api-451e6974bf33b2ba3eb0}

源码：`src/stdlib/collections/arrays/dynamic.el:403` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/dynamic.el#L403)

从首项开始按顺序调用 combine 归约。如果数组为空，则返回零参数回调 empty 的结果。

```el-signature
fn reduceOr(combine, empty)
```

### 示例：空读数用明确的缺省值，非空取最大值

```el
let missing: Number[] = @[]
let readings = @[2, 7, 3]
let larger = (left: Number, right: Number) => if (left > right) left else right
console.stdout.writeLine(missing.reduceOr(larger, () => 0))
console.stdout.writeLine(readings.reduceOr(larger, () => 0))
```

## Array.has {#api-49c6f26fc5af0733e153}

源码：`src/stdlib/collections/arrays/dynamic.el:412` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/dynamic.el#L412)

判断数组是否含有与给定值相等的元素。

```el-signature
fn has(value: element): Bool
```

**返回类型**：[`Bool`](../../language/values.md#api-3f0af31783849ef30c6e)

**参数**：value 要查找的元素。

**返回值**：找到相等元素时为真。

### 示例：查找目标值

```el
console.stdout.writeLine(@["red", "blue"].has("blue"))
```

## MutableArray {#api-a00f73da2c7805ca0529}

源码：`src/stdlib/collections/arrays/dynamic.el:431` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/dynamic.el#L431)

按元素类型构造支持下标写入的数组基类，在只读 Array<element> 上叠加原位写入能力。

```el-signature
export @assign(mode: "shared") class MutableArray<element: type> extends @shared Array<element: element>
```

### 示例：通过 MutableArray 修改数组元素

```el
import { MutableArray } from "el:collections/arrays/dynamic.el"
let scores: MutableArray<element: Number> = @[10, 20]
scores[0] = 30
console.stdout.writeLine(scores[0])
```

```text
30
```

## ResizableArray {#api-14bf2452083fbf2cbefc}

源码：`src/stdlib/collections/arrays/dynamic.el:448` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/dynamic.el#L448)

按元素类型构造可变长数组的共享基类，供动态数组和文本等实现提供保留元素类型的可变长访问。

```el-signature
export @assign(mode: "shared") class ResizableArray<element: type> extends @shared MutableArray<element: element>, @shared ResizableArrayBase
```

### 示例：通过带元素类型的引用追加读数

```el
import { ResizableArray } from "el:collections/arrays/dynamic.el"
let readings: ResizableArray<element: Number> = @[18]
readings.push(21)
console.stdout.writeLine(readings[1])
```

```text
21
```

## ResizableArray.push {#api-e350fd886f0f6440e62e}

源码：`src/stdlib/collections/arrays/dynamic.el:459` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/dynamic.el#L459)

将一个元素追加到数组末尾，并返回数组以便继续链式操作。

```el-signature
@valueDomain(effect: "append_element", returns: "receiver")
	@discardable virtual fn push(value: element): ResizableArray<element: element>
```

**返回类型**：[`ResizableArray`](dynamic.md#api-14bf2452083fbf2cbefc)<element: `element`>

未解析：`element`

**参数**：value 要追加的元素。

**返回值**：当前数组。

### 示例：追加元素

```el
import { ResizableArray } from "el:collections/arrays/dynamic.el"
let values: ResizableArray<element: Number> = @[1]
values.push(2)
console.stdout.writeLine(values[1])
```

## ResizableArray.pushFront {#api-700369383dbf0bcd7027}

源码：`src/stdlib/collections/arrays/dynamic.el:475` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/dynamic.el#L475)

将一个元素插入数组开头，并返回数组以便继续链式操作。

```el-signature
@valueDomain(effect: "prepend_element", returns: "receiver")
	@discardable virtual fn pushFront(value: element): ResizableArray<element: element>
```

**返回类型**：[`ResizableArray`](dynamic.md#api-14bf2452083fbf2cbefc)<element: `element`>

未解析：`element`

**参数**：value 要插入的元素。

**返回值**：当前数组。

### 示例：在数组开头插入元素

```el
import { ResizableArray } from "el:collections/arrays/dynamic.el"
let values: ResizableArray<element: Number> = @[2, 3]
values.pushFront(1)
console.stdout.writeLine(values[0])
```

```text
1
```

## ResizableArray.pushIfAbsent {#api-0e88e5a16d979ae3c554}

源码：`src/stdlib/collections/arrays/dynamic.el:487` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/dynamic.el#L487)

按 has 检查元素，缺失时追加到末尾。

```el-signature
@discardable fn pushIfAbsent(value: element): Bool
```

**返回类型**：[`Bool`](../../language/values.md#api-3f0af31783849ef30c6e)

**参数**：value 要追加的元素。

**返回值**：已追加时为真，已存在时为假。

**失败与异常**：需要追加时会传播 push 的错误。

### 示例：追加缺失元素

```el
import { ResizableArray } from "el:collections/arrays/dynamic.el"
let values: ResizableArray<element: Number> = @[1, 2]
values.pushIfAbsent(3)
```

## ResizableArray.pop {#api-bfa906633a204ece71ed}

源码：`src/stdlib/collections/arrays/dynamic.el:502` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/dynamic.el#L502)

移除并返回数组末尾元素。

```el-signature
@discardable virtual fn pop(): element
```

**返回类型**：`element`

未解析：`element`

**返回值**：原末尾元素。

**失败与异常**：DynamicArray 为空时抛出 RangeError。

### 示例：取走末尾元素

```el
import { ResizableArray } from "el:collections/arrays/dynamic.el"
let values: ResizableArray<element: Number> = @[1, 2]
let last = values.pop()
console.stdout.writeLine(last)
```

## ResizableArray.popFront {#api-b4454d6a090b066a8f51}

源码：`src/stdlib/collections/arrays/dynamic.el:514` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/dynamic.el#L514)

移除并返回数组首元素。

```el-signature
@discardable virtual fn popFront(): element
```

**返回类型**：`element`

未解析：`element`

**返回值**：原首元素。

**失败与异常**：DynamicArray 为空时抛出 RangeError。

### 示例：取走首元素

```el
import { ResizableArray } from "el:collections/arrays/dynamic.el"
let values: ResizableArray<element: Number> = @[1, 2]
let first = values.popFront()
console.stdout.writeLine(first)
```

## ResizableArray.clear {#api-a614e36ac0d263686cf2}

源码：`src/stdlib/collections/arrays/dynamic.el:526` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/dynamic.el#L526)

原地移除全部元素；空数组调用后仍为空。

```el-signature
virtual fn clear(): nil_t
```

**返回类型**：[`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

### 示例：清空数组

```el
import { ResizableArray } from "el:collections/arrays/dynamic.el"
let values: ResizableArray<element: Number> = @[1, 2]
values.clear()
console.stdout.writeLine(values.count)
```

```text
0
```

## ResizableArray.findOrAdd {#api-a54b44c3eea34dab6d75}

源码：`src/stdlib/collections/arrays/dynamic.el:535` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/dynamic.el#L535)

返回首个满足谓词的元素。未命中时调用零参数回调 create，追加并返回所得元素。

```el-signature
fn findOrAdd(predicate, create)
```

### 示例：只在缺少时补入一种标签

```el
let tags = DynamicArray<element: Text>(@["work"])
tags.findOrAdd(tag => tag == "work", () => "work")
tags.findOrAdd(tag => tag == "home", () => "home")
console.stdout.writeLine(tags.count)
```

## DynamicArray {#api-1d30e7929db536315a31}

源码：`src/stdlib/collections/arrays/dynamic.el:576` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/dynamic.el#L576)

构造可伸缩数组的类型，按元素类型约束读写。

```el-signature
@inferConstruction(defaultElement: any)
export fn DynamicArray<element: type>: type
```

**返回类型**：[`type`](../../../../../reference/language/types.md)

### 示例：创建可以追加的文本数组

```el
let names = DynamicArray<element: Text>(@["甲"])
names.push("乙")
console.stdout.writeLine(names.count)
```
