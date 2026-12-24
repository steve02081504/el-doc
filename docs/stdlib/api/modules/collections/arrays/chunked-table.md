# collections/arrays/chunked-table.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/collections.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 成员总览

- [ChunkedTable.chunkSize](#api-2e27ca2b58b9b982674e)
- [ChunkedTable.count](#api-bfe5e01d4f88ea3dc24b)
- [ChunkedTable.isEmpty](#api-272b4a9d0c40000f41a0)
- [ChunkedTable.chunkCount](#api-d1369c1a2d2cccb26f6a)
- [ChunkedTable.pooledChunkCount](#api-6049f77227233be426cb)
- [ChunkedTable.push](#api-51a027b239d297582569)
- [ChunkedTable.get](#api-cb7b5645a200b5251859)
- [ChunkedTable.set](#api-827493817e2e24b9e635)
- [ChunkedTable.reserve](#api-8161330f5432e648a783)
- [ChunkedTable.clear](#api-0e51f339fec4f07b27a7)
- [ChunkedTable.forEach](#api-b1b07ad7e1312d56d82a)
- [ChunkedTable.toArray](#api-9efab5b4abb9ac05119f)

## 分块稳定索引表 {#api-07c8efa4fa57f42ceef0}

源码：`src/stdlib/collections/arrays/chunked-table.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/chunked-table.el#L1)

提供固定块大小的分块索引存储（`ChunkedTable`）：追加元素时按块增长，绝不搬移已分配的旧块，并支持通过块池复用释放后的块存储。

## ChunkedTable {#api-14185f82debe81a06df0}

源码：`src/stdlib/collections/arrays/chunked-table.el:47` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/chunked-table.el#L47)

创建以固定块大小组织元素的稳定索引表类型。
追加元素仅在当前尾块写满时分配或从块池复用新块，已分配块内的元素不会随扩容搬移。

```el-signature
@inferConstruction
export fn ChunkedTable<value: type>: type
```

**返回类型**：[`type`](../../../../../reference/language/types.md)

**参数**：value 存储的元素类型。

**返回值**：可实例化的 ChunkedTable 类型。

### 示例：追加、随机访问与块池复用

```el
let table = ChunkedTable<value: Number>(32)
table.push(10)
table.push(20)
console.stdout.writeLine(table.get(1))
table.clear(retainChunks: t)
```

## ChunkedTable.chunkSize {#api-2e27ca2b58b9b982674e}

源码：`src/stdlib/collections/arrays/chunked-table.el:80` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/chunked-table.el#L80)

返回每个固定存储块的容量上限。

```el-signature
get chunkSize(): NativeStorageSize
```

**返回类型**：[`NativeStorageSize`](../../../types.md#api-5cf6bd5ee78fdce6d0c6)

**返回值**：块大小。

### 示例：读取存储块容量上限

```el
import { ChunkedTable } from "el:collections/arrays/chunked-table.el"
let table = ChunkedTable<value: Number>(32)
console.stdout.writeLine(table.chunkSize)
```

## ChunkedTable.count {#api-bfe5e01d4f88ea3dc24b}

源码：`src/stdlib/collections/arrays/chunked-table.el:91` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/chunked-table.el#L91)

返回表中当前已存储的元素总数。

```el-signature
get count(): NativeStorageSize
```

**返回类型**：[`NativeStorageSize`](../../../types.md#api-5cf6bd5ee78fdce6d0c6)

**返回值**：元素总数。

### 示例：查询表内元素总数

```el
import { ChunkedTable } from "el:collections/arrays/chunked-table.el"
let table = ChunkedTable<value: Number>(16)
table.push(10)
console.stdout.writeLine(table.count)
```

## ChunkedTable.isEmpty {#api-272b4a9d0c40000f41a0}

源码：`src/stdlib/collections/arrays/chunked-table.el:101` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/chunked-table.el#L101)

返回表是否为空。

```el-signature
get isEmpty(): Bool
```

**返回类型**：[`Bool`](../../language/values.md#api-3f0af31783849ef30c6e)

**返回值**：无任何元素时为真。

### 示例：检查表是否为空

```el
import { ChunkedTable } from "el:collections/arrays/chunked-table.el"
let table = ChunkedTable<value: Number>(16)
console.stdout.writeLine(table.isEmpty)
```

## ChunkedTable.chunkCount {#api-d1369c1a2d2cccb26f6a}

源码：`src/stdlib/collections/arrays/chunked-table.el:114` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/chunked-table.el#L114)

返回当前活动数据块的数量。

```el-signature
get chunkCount(): NativeStorageSize
```

**返回类型**：[`NativeStorageSize`](../../../types.md#api-5cf6bd5ee78fdce6d0c6)

**返回值**：活动块数。

### 示例：查询活动数据块数量

```el
import { ChunkedTable } from "el:collections/arrays/chunked-table.el"
let table = ChunkedTable<value: Number>(2)
table.push(1)
table.push(2)
table.push(3)
console.stdout.writeLine(table.chunkCount)
```

## ChunkedTable.pooledChunkCount {#api-6049f77227233be426cb}

源码：`src/stdlib/collections/arrays/chunked-table.el:125` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/chunked-table.el#L125)

返回块池中保留待复用的空闲块数量。

```el-signature
get pooledChunkCount(): NativeStorageSize
```

**返回类型**：[`NativeStorageSize`](../../../types.md#api-5cf6bd5ee78fdce6d0c6)

**返回值**：池中空闲块数。

### 示例：查询块池中的空闲块数量

```el
import { ChunkedTable } from "el:collections/arrays/chunked-table.el"
let table = ChunkedTable<value: Number>(4)
table.reserve(8)
console.stdout.writeLine(table.pooledChunkCount)
```

## ChunkedTable.push {#api-51a027b239d297582569}

源码：`src/stdlib/collections/arrays/chunked-table.el:152` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/chunked-table.el#L152)

在表尾追加一个元素并返回其索引位置；不搬移已有块中的元素。

```el-signature
@discardable fn push(item: value): NativeStorageSize
```

**返回类型**：[`NativeStorageSize`](../../../types.md#api-5cf6bd5ee78fdce6d0c6)

**参数**：item 要追加的元素。

**返回值**：新元素所在的索引。

### 示例：向表尾追加元素

```el
import { ChunkedTable } from "el:collections/arrays/chunked-table.el"
let table = ChunkedTable<value: Number>(16)
let index = table.push(72)
console.stdout.writeLine(index)
```

## ChunkedTable.get {#api-cb7b5645a200b5251859}

源码：`src/stdlib/collections/arrays/chunked-table.el:174` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/chunked-table.el#L174)

按索引读取元素；越界时抛出 `RangeError`。

```el-signature
fn get(index: Number): value
```

**返回类型**：`value`

未解析：`value`

**参数**：index 目标索引。

**返回值**：对应位置的元素。

### 示例：按索引读取元素

```el
import { ChunkedTable } from "el:collections/arrays/chunked-table.el"
let table = ChunkedTable<value: Number>(16)
table.push(7)
console.stdout.writeLine(table.get(0))
```

## ChunkedTable.set {#api-827493817e2e24b9e635}

源码：`src/stdlib/collections/arrays/chunked-table.el:192` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/chunked-table.el#L192)

按索引覆写已有位置的元素；越界时抛出 `RangeError`。

```el-signature
fn set(index: Number, item: value)
```

**参数**：index 目标索引。

**参数**：item 要写入的新元素。

### 示例：覆写指定索引处的元素

```el
import { ChunkedTable } from "el:collections/arrays/chunked-table.el"
let table = ChunkedTable<value: Number>(16)
table.push(7)
table.set(0, 99)
console.stdout.writeLine(table.get(0))
```

## ChunkedTable.reserve {#api-8161330f5432e648a783}

源码：`src/stdlib/collections/arrays/chunked-table.el:208` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/chunked-table.el#L208)

预先在块池中准备足够容纳 `expected` 个元素的存储块。

```el-signature
fn reserve(expected: Number)
```

**参数**：expected 预期元素总数。

### 示例：预分配空闲块到块池

```el
import { ChunkedTable } from "el:collections/arrays/chunked-table.el"
let table = ChunkedTable<value: Number>(4)
table.reserve(12)
console.stdout.writeLine(table.pooledChunkCount)
```

## ChunkedTable.clear {#api-0e51f339fec4f07b27a7}

源码：`src/stdlib/collections/arrays/chunked-table.el:230` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/chunked-table.el#L230)

清空表中的所有元素。当 `retainChunks` 为 `t` 时，已分配的数据块清空后回收至块池供后续追加复用。

```el-signature
fn clear(retainChunks: Bool = f)
```

**参数**：retainChunks 是否将已分配块保留到块池中复用，默认为 `f`。

### 示例：清空元素并保留块池

```el
import { ChunkedTable } from "el:collections/arrays/chunked-table.el"
let table = ChunkedTable<value: Number>(4)
table.push(1)
table.clear(retainChunks: t)
console.stdout.writeLine(table.pooledChunkCount)
```

## ChunkedTable.forEach {#api-b1b07ad7e1312d56d82a}

源码：`src/stdlib/collections/arrays/chunked-table.el:258` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/chunked-table.el#L258)

按索引顺序遍历表中的每个元素并调用回调函数。

```el-signature
fn forEach(visit)
```

**参数**：visit 接收元素（及可选索引）的访问函数。

### 示例：顺序遍历表中全部元素

```el
import { ChunkedTable } from "el:collections/arrays/chunked-table.el"
let table = ChunkedTable<value: Number>(4)
table.push(1)
table.push(2)
table.forEach((item: Number) => console.stdout.writeLine(item))
```

## ChunkedTable.toArray {#api-9efab5b4abb9ac05119f}

源码：`src/stdlib/collections/arrays/chunked-table.el:284` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/chunked-table.el#L284)

按索引顺序将表中所有元素复制到新的扁平数组中返回。

```el-signature
fn toArray(): value[]
```

**返回类型**：`value`[]

未解析：`value`

**返回值**：包含全部元素的数组。

### 示例：导出全部元素为扁平数组

```el
import { ChunkedTable } from "el:collections/arrays/chunked-table.el"
let table = ChunkedTable<value: Number>(4)
table.push(3)
table.push(5)
let items = table.toArray()
console.stdout.writeLine(items.count)
```
