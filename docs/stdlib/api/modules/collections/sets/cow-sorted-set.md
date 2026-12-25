# collections/sets/cow-sorted-set.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/collections.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 成员总览

- [CowOrderedSet.empty](#api-7df6fcf74389e27db4b4)
- [CowOrderedSet.count](#api-0ccc6069f1384281f88d)
- [CowOrderedSet.copy](#api-6ab9c67d9066a6cbd6d9)
- [CowOrderedSet.has](#api-f24171f791270957a5ed)
- [CowOrderedSet.add](#api-b1b3da08dda04976d5c4)
- [CowOrderedSet.remove](#api-c5258487153f2b29c861)
- [CowOrderedSet.clear](#api-5c06a5a528ca4b222841)
- [CowOrderedSet.equals](#api-3b4a42f4cd55b486b498)
- [CowOrderedSet.isSubsetOf](#api-db5c5220937f8c3e3359)
- [CowOrderedSet.union](#api-10bd6ecbb1fc2146be0c)
- [CowOrderedSet.intersection](#api-9b8e56b4e9d5851d78e0)
- [CowOrderedSet.difference](#api-b07e302b74f2027a2096)
- [CowOrderedSet.symmetricDifference](#api-e326f052b5f6f54c8f53)
- [CowOrderedSet.values](#api-fb23d2c40075390b555c)
- [CowOrderedSet.forEach](#api-8b26ddc3fea18d927e73)
- [CompactIntSet.empty](#api-1dd51d68c2d3972885fa)
- [CompactIntSet.fromUnsorted](#api-57a18752226a0472acc7)
- [CompactIntSet.count](#api-790952cf42a796cc160f)
- [CompactIntSet.copy](#api-bb1d4e42a8b0a7744fee)
- [CompactIntSet.has](#api-1fcf78d9ff676e032faf)
- [CompactIntSet.equals](#api-765d7281521c32a297c5)
- [CompactIntSet.isSubsetOf](#api-5093c23370e93d1cf79a)
- [CompactIntSet.union](#api-5ac3873f6817bdef1399)
- [CompactIntSet.intersection](#api-b5f878af8c76532d20c9)
- [CompactIntSet.difference](#api-b69642c992b3f9ac0515)
- [CompactIntSet.symmetricDifference](#api-b8849411fba7e2d77d68)
- [CompactIntSet.values](#api-ec25e401eea2ede7182f)
- [CompactIntSet.forEach](#api-736314d3ca83f09d8bd9)

## 写时复制有序集合与紧凑整数集合 {#api-bfb3964b7e33a873b74e}

源码：`src/stdlib/collections/sets/cow-sorted-set.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sets/cow-sorted-set.el#L1)

提供基于不可变共享排序数组的写时复制有序集合（`CowOrderedSet`）以及基于目标进制 LSD 基数排序的紧凑整数集合（`CompactIntSet`）。

## CowOrderedSet {#api-45f195351ae1b74e7ae7}

源码：`src/stdlib/collections/sets/cow-sorted-set.el:71` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sets/cow-sorted-set.el#L71)

创建写时复制（Copy-on-Write）的有序集合类型。
底层由共享排序数组包装承载：空集合零分配，独占写入时原地修改，`copy()` 与 `snapshot()` 为 O(1) 共享，
`equals`、`union` 与 `isSubsetOf` 均具备 O(1) 身份（`===`）快速路径，
`isSubsetOf` 会根据规模比例自适应切换二分查找与线性归并扫描。

```el-signature
@inferConstruction
export fn CowOrderedSet<value: type>: type
```

**返回类型**：[`type`](../../../../../reference/language/types.md)

**参数**：value 元素类型，须满足全序比较合同。

**返回值**：可实例化的 CowOrderedSet 类型。

### 示例：共享克隆与集合运算

```el
let a = CowOrderedSet<value: Number>.empty()
a.add(3); a.add(1)
let b = a.copy()
b.add(2)
console.stdout.writeLine(a.isSubsetOf(b))
```

## CowOrderedSet.empty {#api-7df6fcf74389e27db4b4}

源码：`src/stdlib/collections/sets/cow-sorted-set.el:108` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sets/cow-sorted-set.el#L108)

返回一个零分配的空写时复制有序集合。

```el-signature
static fn empty(): CowOrderedSet<value: value>
```

**返回类型**：[`CowOrderedSet`](cow-sorted-set.md#api-45f195351ae1b74e7ae7)<value: `value`>

未解析：`value`

**返回值**：空集合。

### 示例：创建空有序集合

```el
import { CowOrderedSet } from "el:collections/sets/cow-sorted-set.el"
let set = CowOrderedSet<value: Number>.empty()
console.stdout.writeLine(set.isEmpty)
```

## CowOrderedSet.count {#api-0ccc6069f1384281f88d}

源码：`src/stdlib/collections/sets/cow-sorted-set.el:121` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sets/cow-sorted-set.el#L121)

返回集合中元素的数量。

```el-signature
override get count(): NativeStorageSize
```

**返回类型**：[`NativeStorageSize`](../../../types.md#api-5cf6bd5ee78fdce6d0c6)

**返回值**：元素数量。

### 示例：查询集合元素数量

```el
import { CowOrderedSet } from "el:collections/sets/cow-sorted-set.el"
let set = CowOrderedSet<value: Number>()
set.add(10)
console.stdout.writeLine(set.count)
```

## CowOrderedSet.copy {#api-6ab9c67d9066a6cbd6d9}

源码：`src/stdlib/collections/sets/cow-sorted-set.el:155` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sets/cow-sorted-set.el#L155)

以 O(1) 时间共享底层排序数组，返回新的集合句柄。

```el-signature
fn copy(): CowOrderedSet<value: value>
```

**返回类型**：[`CowOrderedSet`](cow-sorted-set.md#api-45f195351ae1b74e7ae7)<value: `value`>

未解析：`value`

**返回值**：共享同一底层存储的新集合。

### 示例：共享复制集合

```el
import { CowOrderedSet } from "el:collections/sets/cow-sorted-set.el"
let a = CowOrderedSet<value: Number>()
a.add(1)
let b = a.copy()
console.stdout.writeLine(a.equals(b))
```

## CowOrderedSet.has {#api-f24171f791270957a5ed}

源码：`src/stdlib/collections/sets/cow-sorted-set.el:171` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sets/cow-sorted-set.el#L171)

使用二分查找判断元素是否在集合中。

```el-signature
override fn has(item: value): Bool
```

**返回类型**：[`Bool`](../../language/values.md#api-3f0af31783849ef30c6e)

**参数**：item 要查找的元素。

**返回值**：存在时为真。

### 示例：检查元素是否存在

```el
import { CowOrderedSet } from "el:collections/sets/cow-sorted-set.el"
let set = CowOrderedSet<value: Number>()
set.add(3)
console.stdout.writeLine(set.has(3))
```

## CowOrderedSet.add {#api-b1b3da08dda04976d5c4}

源码：`src/stdlib/collections/sets/cow-sorted-set.el:190` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sets/cow-sorted-set.el#L190)

将元素加入集合；元素已存在时保持共享存储不分离并返回 `f`。独占存储时原地修改，共享存储时写时复制。

```el-signature
@discardable fn add(item: value): Bool
```

**返回类型**：[`Bool`](../../language/values.md#api-3f0af31783849ef30c6e)

**参数**：item 要加入的元素。

**返回值**：元素原先不存在并成功加入时为真。

### 示例：向集合添加元素

```el
import { CowOrderedSet } from "el:collections/sets/cow-sorted-set.el"
let set = CowOrderedSet<value: Number>()
let inserted = set.add(5)
console.stdout.writeLine(inserted)
```

## CowOrderedSet.remove {#api-c5258487153f2b29c861}

源码：`src/stdlib/collections/sets/cow-sorted-set.el:238` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sets/cow-sorted-set.el#L238)

从集合中删除给定元素；元素不存在时保持共享存储不分离并返回 `f`。独占存储时原地修改，共享存储时写时复制。

```el-signature
@discardable fn remove(item: value): Bool
```

**返回类型**：[`Bool`](../../language/values.md#api-3f0af31783849ef30c6e)

**参数**：item 要删除的元素。

**返回值**：找到并删除时为真。

### 示例：从集合删除元素

```el
import { CowOrderedSet } from "el:collections/sets/cow-sorted-set.el"
let set = CowOrderedSet<value: Number>()
set.add(5)
console.stdout.writeLine(set.remove(5))
```

## CowOrderedSet.clear {#api-5c06a5a528ca4b222841}

源码：`src/stdlib/collections/sets/cow-sorted-set.el:278` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sets/cow-sorted-set.el#L278)

清空集合并释放对共享存储的引用。

```el-signature
fn clear()
```

### 示例：清空集合

```el
import { CowOrderedSet } from "el:collections/sets/cow-sorted-set.el"
let set = CowOrderedSet<value: Number>()
set.add(1)
set.clear()
console.stdout.writeLine(set.isEmpty)
```

## CowOrderedSet.equals {#api-3b4a42f4cd55b486b498}

源码：`src/stdlib/collections/sets/cow-sorted-set.el:294` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sets/cow-sorted-set.el#L294)

判断两个集合是否包含完全相同的元素；共享同一存储时走 O(1) 身份快速路径。

```el-signature
fn equals(other: CowOrderedSet<value: value>): Bool
```

**返回类型**：[`Bool`](../../language/values.md#api-3f0af31783849ef30c6e)

**参数**：other 另一个写时复制有序集合。

**返回值**：相等时为真。

### 示例：比较两个集合是否相等

```el
import { CowOrderedSet } from "el:collections/sets/cow-sorted-set.el"
let a = CowOrderedSet<value: Number>()
a.add(1)
let b = CowOrderedSet<value: Number>()
b.add(1)
console.stdout.writeLine(a.equals(b))
```

## CowOrderedSet.isSubsetOf {#api-db5c5220937f8c3e3359}

源码：`src/stdlib/collections/sets/cow-sorted-set.el:324` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sets/cow-sorted-set.el#L324)

判断当前集合是否为 `other` 的子集。
当 `other` 同为 `CowOrderedSet` 且 `this.count * 4 < other.count` 时采用 O(m log n) 二分查找，否则采用 O(m + n) 线性归并扫描。

```el-signature
override fn isSubsetOf(other): Bool
```

**返回类型**：[`Bool`](../../language/values.md#api-3f0af31783849ef30c6e)

**参数**：other 候选超集。

**返回值**：当前集合所有元素均存在于 `other` 时为真。

### 示例：判断集合子集关系

```el
import { CowOrderedSet } from "el:collections/sets/cow-sorted-set.el"
let sub = CowOrderedSet<value: Number>()
sub.add(1)
let sup = sub.copy()
sup.add(2)
console.stdout.writeLine(sub.isSubsetOf(sup))
```

## CowOrderedSet.union {#api-10bd6ecbb1fc2146be0c}

源码：`src/stdlib/collections/sets/cow-sorted-set.el:375` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sets/cow-sorted-set.el#L375)

返回当前集合与 `other` 的并集；具备身份共享与子集快速路径。

```el-signature
fn union(other: CowOrderedSet<value: value>): CowOrderedSet<value: value>
```

**返回类型**：[`CowOrderedSet`](cow-sorted-set.md#api-45f195351ae1b74e7ae7)<value: `value`>

未解析：`value`

**参数**：other 参与并集的集合。

**返回值**：新的并集集合。

### 示例：计算两个集合的并集

```el
import { CowOrderedSet } from "el:collections/sets/cow-sorted-set.el"
let a = CowOrderedSet<value: Number>()
a.add(1)
let b = CowOrderedSet<value: Number>()
b.add(2)
let merged = a.union(b)
console.stdout.writeLine(merged.count)
```

## CowOrderedSet.intersection {#api-9b8e56b4e9d5851d78e0}

源码：`src/stdlib/collections/sets/cow-sorted-set.el:433` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sets/cow-sorted-set.el#L433)

返回当前集合与 `other` 的交集。

```el-signature
fn intersection(other: CowOrderedSet<value: value>): CowOrderedSet<value: value>
```

**返回类型**：[`CowOrderedSet`](cow-sorted-set.md#api-45f195351ae1b74e7ae7)<value: `value`>

未解析：`value`

**参数**：other 参与交集的集合。

**返回值**：新的交集集合。

### 示例：计算两个集合的交集

```el
import { CowOrderedSet } from "el:collections/sets/cow-sorted-set.el"
let a = CowOrderedSet<value: Number>()
a.add(1); a.add(2)
let b = CowOrderedSet<value: Number>()
b.add(2); b.add(3)
let common = a.intersection(b)
console.stdout.writeLine(common.count)
```

## CowOrderedSet.difference {#api-b07e302b74f2027a2096}

源码：`src/stdlib/collections/sets/cow-sorted-set.el:474` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sets/cow-sorted-set.el#L474)

返回存在于当前集合但不在 `other` 中的元素集合。

```el-signature
fn difference(other: CowOrderedSet<value: value>): CowOrderedSet<value: value>
```

**返回类型**：[`CowOrderedSet`](cow-sorted-set.md#api-45f195351ae1b74e7ae7)<value: `value`>

未解析：`value`

**参数**：other 要排除的集合。

**返回值**：新的差集集合。

### 示例：计算两个集合的差集

```el
import { CowOrderedSet } from "el:collections/sets/cow-sorted-set.el"
let a = CowOrderedSet<value: Number>()
a.add(1); a.add(2)
let b = CowOrderedSet<value: Number>()
b.add(2)
let diff = a.difference(b)
console.stdout.writeLine(diff.has(1))
```

## CowOrderedSet.symmetricDifference {#api-e326f052b5f6f54c8f53}

源码：`src/stdlib/collections/sets/cow-sorted-set.el:519` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sets/cow-sorted-set.el#L519)

返回只出现在其中一个集合中的元素集合。

```el-signature
fn symmetricDifference(other: CowOrderedSet<value: value>): CowOrderedSet<value: value>
```

**返回类型**：[`CowOrderedSet`](cow-sorted-set.md#api-45f195351ae1b74e7ae7)<value: `value`>

未解析：`value`

**参数**：other 参与对称差运算的集合。

**返回值**：新的对称差集合。

### 示例：计算两个集合的对称差

```el
import { CowOrderedSet } from "el:collections/sets/cow-sorted-set.el"
let a = CowOrderedSet<value: Number>()
a.add(1); a.add(2)
let b = CowOrderedSet<value: Number>()
b.add(2); b.add(3)
let sym = a.symmetricDifference(b)
console.stdout.writeLine(sym.count)
```

## CowOrderedSet.values {#api-fb23d2c40075390b555c}

源码：`src/stdlib/collections/sets/cow-sorted-set.el:570` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sets/cow-sorted-set.el#L570)

返回当前集合有序元素的新数组副本。

```el-signature
override fn values(): value[]
```

**返回类型**：`value`[]

未解析：`value`

**返回值**：升序排列的元素数组。

### 示例：导出升序元素数组

```el
import { CowOrderedSet } from "el:collections/sets/cow-sorted-set.el"
let set = CowOrderedSet<value: Number>()
set.add(3); set.add(1)
let items = set.values()
console.stdout.writeLine(items.count)
```

## CowOrderedSet.forEach {#api-8b26ddc3fea18d927e73}

源码：`src/stdlib/collections/sets/cow-sorted-set.el:600` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sets/cow-sorted-set.el#L600)

按升序遍历集合中的每个元素并调用回调函数。

```el-signature
fn forEach(visit)
```

**参数**：visit 元素访问函数。

### 示例：按升序遍历元素

```el
import { CowOrderedSet } from "el:collections/sets/cow-sorted-set.el"
let set = CowOrderedSet<value: Number>()
set.add(3); set.add(1)
set.forEach((item) => console.stdout.writeLine(item))
```

## CompactIntSet {#api-49a69c224577c907a629}

源码：`src/stdlib/collections/sets/cow-sorted-set.el:632` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sets/cow-sorted-set.el#L632)

进制原生的紧凑有序去重整数集合。
使用目标 `dit_radix()` 派生的桶数执行无符号偏移 LSD 基数排序，支持任意带符号或无符号整数，不依赖二进制移位或固定字节宽度。

```el-signature
export @assign(mode: "shared") class CompactIntSet extends @shared CompactIntSetBase
```

### 示例：从无序整数构建并执行集合运算

```el
let ids = CompactIntSet.fromUnsorted(@[9, -2, 4, 9, -2, 0])
console.stdout.writeLine(ids.count)
console.stdout.writeLine(ids.has(-2))
```

## CompactIntSet.empty {#api-1dd51d68c2d3972885fa}

源码：`src/stdlib/collections/sets/cow-sorted-set.el:655` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sets/cow-sorted-set.el#L655)

返回一个零分配的空紧凑整数集合。

```el-signature
static fn empty(): CompactIntSet
```

**返回类型**：[`CompactIntSet`](cow-sorted-set.md#api-49a69c224577c907a629)

**返回值**：空集合。

### 示例：创建空紧凑整数集合

```el
import { CompactIntSet } from "el:collections/sets/cow-sorted-set.el"
let set = CompactIntSet.empty()
console.stdout.writeLine(set.isEmpty)
```

## CompactIntSet.fromUnsorted {#api-57a18752226a0472acc7}

源码：`src/stdlib/collections/sets/cow-sorted-set.el:668` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sets/cow-sorted-set.el#L668)

使用进制原生 LSD 基数排序对无序整数数组排序并去重，构造共享的紧凑整数集合。

```el-signature
static fn fromUnsorted(values: Number[]): CompactIntSet
```

**返回类型**：[`CompactIntSet`](cow-sorted-set.md#api-49a69c224577c907a629)

**参数**：values 有限整数数组（支持负数、零和正数）。

**返回值**：排序去重后的 `CompactIntSet`。

### 示例：从无序数组构造紧凑整数集合

```el
import { CompactIntSet } from "el:collections/sets/cow-sorted-set.el"
let set = CompactIntSet.fromUnsorted(@[4, -1, 4, 2])
console.stdout.writeLine(set.count)
```

## CompactIntSet.count {#api-790952cf42a796cc160f}

源码：`src/stdlib/collections/sets/cow-sorted-set.el:752` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sets/cow-sorted-set.el#L752)

返回集合中不重复整数的数量。

```el-signature
override get count(): NativeStorageSize
```

**返回类型**：[`NativeStorageSize`](../../../types.md#api-5cf6bd5ee78fdce6d0c6)

**返回值**：元素数量。

### 示例：查询不重复整数数量

```el
import { CompactIntSet } from "el:collections/sets/cow-sorted-set.el"
let set: CompactIntSet = CompactIntSet.fromUnsorted(@[1, 2, 2, 3])
console.stdout.writeLine(set.count)
```

## CompactIntSet.copy {#api-bb1d4e42a8b0a7744fee}

源码：`src/stdlib/collections/sets/cow-sorted-set.el:767` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sets/cow-sorted-set.el#L767)

以 O(1) 时间共享底层不可变排序数组，返回新的集合句柄。

```el-signature
fn copy(): CompactIntSet
```

**返回类型**：[`CompactIntSet`](cow-sorted-set.md#api-49a69c224577c907a629)

**返回值**：共享同一底层存储的新集合。

### 示例：复制紧凑整数集合

```el
import { CompactIntSet } from "el:collections/sets/cow-sorted-set.el"
let set: CompactIntSet = CompactIntSet.fromUnsorted(@[1, 2])
let cloned = set.copy()
console.stdout.writeLine(set.equals(cloned))
```

## CompactIntSet.has {#api-1fcf78d9ff676e032faf}

源码：`src/stdlib/collections/sets/cow-sorted-set.el:780` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sets/cow-sorted-set.el#L780)

使用二分查找检查给定整数是否存在于集合中。

```el-signature
override fn has(value: Number): Bool
```

**返回类型**：[`Bool`](../../language/values.md#api-3f0af31783849ef30c6e)

**参数**：value 要查找的整数。

**返回值**：存在时为真。

### 示例：检查整数是否存在

```el
import { CompactIntSet } from "el:collections/sets/cow-sorted-set.el"
let set: CompactIntSet = CompactIntSet.fromUnsorted(@[5, 1, 9])
console.stdout.writeLine(set.has(5))
```

## CompactIntSet.equals {#api-765d7281521c32a297c5}

源码：`src/stdlib/collections/sets/cow-sorted-set.el:797` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sets/cow-sorted-set.el#L797)

判断两个紧凑整数集合是否相等；共享同一底层数组时为 O(1)。

```el-signature
fn equals(other: CompactIntSet): Bool
```

**返回类型**：[`Bool`](../../language/values.md#api-3f0af31783849ef30c6e)

**参数**：other 另一个紧凑整数集合。

**返回值**：相等时为真。

### 示例：比较两个紧凑整数集合是否相等

```el
import { CompactIntSet } from "el:collections/sets/cow-sorted-set.el"
let a: CompactIntSet = CompactIntSet.fromUnsorted(@[2, 1])
let b: CompactIntSet = CompactIntSet.fromUnsorted(@[1, 2, 2])
console.stdout.writeLine(a.equals(b))
```

## CompactIntSet.isSubsetOf {#api-5093c23370e93d1cf79a}

源码：`src/stdlib/collections/sets/cow-sorted-set.el:824` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sets/cow-sorted-set.el#L824)

判断当前集合是否为 `other` 的子集，当 `other` 同为 `CompactIntSet` 时按规模比例自适应选择二分查找或线性归并。

```el-signature
override fn isSubsetOf(other): Bool
```

**返回类型**：[`Bool`](../../language/values.md#api-3f0af31783849ef30c6e)

**参数**：other 候选超集。

**返回值**：当前集合是 `other` 的子集时为真。

### 示例：判断子集关系

```el
import { CompactIntSet } from "el:collections/sets/cow-sorted-set.el"
let sub: CompactIntSet = CompactIntSet.fromUnsorted(@[1, 3])
let sup: CompactIntSet = CompactIntSet.fromUnsorted(@[1, 2, 3])
console.stdout.writeLine(sub.isSubsetOf(sup))
```

## CompactIntSet.union {#api-5ac3873f6817bdef1399}

源码：`src/stdlib/collections/sets/cow-sorted-set.el:870` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sets/cow-sorted-set.el#L870)

返回当前集合与 `other` 的并集，具备身份共享与子集快速路径。

```el-signature
fn union(other: CompactIntSet): CompactIntSet
```

**返回类型**：[`CompactIntSet`](cow-sorted-set.md#api-49a69c224577c907a629)

**参数**：other 参与并集的集合。

**返回值**：新的并集集合。

### 示例：计算两个紧凑整数集合的并集

```el
import { CompactIntSet } from "el:collections/sets/cow-sorted-set.el"
let a: CompactIntSet = CompactIntSet.fromUnsorted(@[1, 2])
let b: CompactIntSet = CompactIntSet.fromUnsorted(@[2, 3])
let merged = a.union(b)
console.stdout.writeLine(merged.count)
```

## CompactIntSet.intersection {#api-b5f878af8c76532d20c9}

源码：`src/stdlib/collections/sets/cow-sorted-set.el:919` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sets/cow-sorted-set.el#L919)

返回当前集合与 `other` 的交集。

```el-signature
fn intersection(other: CompactIntSet): CompactIntSet
```

**返回类型**：[`CompactIntSet`](cow-sorted-set.md#api-49a69c224577c907a629)

**参数**：other 参与交集的集合。

**返回值**：新的交集集合。

### 示例：计算两个紧凑整数集合的交集

```el
import { CompactIntSet } from "el:collections/sets/cow-sorted-set.el"
let a: CompactIntSet = CompactIntSet.fromUnsorted(@[1, 2, 3])
let b: CompactIntSet = CompactIntSet.fromUnsorted(@[2, 3, 4])
let common = a.intersection(b)
console.stdout.writeLine(common.count)
```

## CompactIntSet.difference {#api-b69642c992b3f9ac0515}

源码：`src/stdlib/collections/sets/cow-sorted-set.el:957` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sets/cow-sorted-set.el#L957)

返回存在于当前集合但不在 `other` 中的元素集合。

```el-signature
fn difference(other: CompactIntSet): CompactIntSet
```

**返回类型**：[`CompactIntSet`](cow-sorted-set.md#api-49a69c224577c907a629)

**参数**：other 要排除的集合。

**返回值**：新的差集集合。

### 示例：计算两个紧凑整数集合的差集

```el
import { CompactIntSet } from "el:collections/sets/cow-sorted-set.el"
let a: CompactIntSet = CompactIntSet.fromUnsorted(@[1, 2, 3])
let b: CompactIntSet = CompactIntSet.fromUnsorted(@[2, 4])
let diff = a.difference(b)
console.stdout.writeLine(diff.count)
```

## CompactIntSet.symmetricDifference {#api-b8849411fba7e2d77d68}

源码：`src/stdlib/collections/sets/cow-sorted-set.el:999` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sets/cow-sorted-set.el#L999)

返回只出现在其中一个集合中的元素集合。

```el-signature
fn symmetricDifference(other: CompactIntSet): CompactIntSet
```

**返回类型**：[`CompactIntSet`](cow-sorted-set.md#api-49a69c224577c907a629)

**参数**：other 参与对称差运算的集合。

**返回值**：新的对称差集合。

### 示例：计算两个紧凑整数集合的对称差

```el
import { CompactIntSet } from "el:collections/sets/cow-sorted-set.el"
let a: CompactIntSet = CompactIntSet.fromUnsorted(@[1, 2])
let b: CompactIntSet = CompactIntSet.fromUnsorted(@[2, 3])
let sym = a.symmetricDifference(b)
console.stdout.writeLine(sym.count)
```

## CompactIntSet.values {#api-ec25e401eea2ede7182f}

源码：`src/stdlib/collections/sets/cow-sorted-set.el:1045` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sets/cow-sorted-set.el#L1045)

返回包含所有有序不重复整数的新数组副本。

```el-signature
override fn values(): Number[]
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)[]

**返回值**：升序整数数组。

### 示例：导出升序整数数组

```el
import { CompactIntSet } from "el:collections/sets/cow-sorted-set.el"
let set: CompactIntSet = CompactIntSet.fromUnsorted(@[3, 1, 2])
let items = set.values()
console.stdout.writeLine(items.count)
```

## CompactIntSet.forEach {#api-736314d3ca83f09d8bd9}

源码：`src/stdlib/collections/sets/cow-sorted-set.el:1072` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sets/cow-sorted-set.el#L1072)

按升序遍历集合中的每个整数并调用回调函数。

```el-signature
fn forEach(visit)
```

**参数**：visit 整数访问函数。

### 示例：按升序遍历整数

```el
import { CompactIntSet } from "el:collections/sets/cow-sorted-set.el"
let set: CompactIntSet = CompactIntSet.fromUnsorted(@[3, 1, 2])
set.forEach((value) => console.stdout.writeLine(value))
```
