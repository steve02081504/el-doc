# collections/sets/disjoint-set.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/collections.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 成员总览

- [DisjointSet.constructor](#api-e3272d28eac731f3c2cb)
- [DisjointSet.count](#api-a5d8d7976bc22b39b3e9)
- [DisjointSet.componentCount](#api-787c11e909d3309523aa)
- [DisjointSet.add](#api-5c8a1b8d8f2e7ca94bf8)
- [DisjointSet.find](#api-03179d4be4ad65c628f4)
- [DisjointSet.unite](#api-74930e1f79d839c1a489)
- [DisjointSet.connected](#api-13c86d500b120a3163b8)
- [DisjointSet.componentSize](#api-9b5a7e4311daf0918d70)
- [RollbackDisjointSet.constructor](#api-3c0f513b901b5228a1c8)
- [RollbackDisjointSet.count](#api-358e9ed10804079b1fdd)
- [RollbackDisjointSet.componentCount](#api-0cecb7e1465d8a63df2d)
- [RollbackDisjointSet.historyCount](#api-01476c44bcc0617ce196)
- [RollbackDisjointSet.add](#api-eeb697284f45f5ce949c)
- [RollbackDisjointSet.find](#api-94c12629e518ea5968d3)
- [RollbackDisjointSet.unite](#api-8fb48bb0769a81881d35)
- [RollbackDisjointSet.connected](#api-2f0b568bc81b9f1a7ce5)
- [RollbackDisjointSet.componentSize](#api-3ea0b20f870f0e740ba9)
- [RollbackDisjointSet.checkpoint](#api-6ffafa10ee13f02f928f)
- [RollbackDisjointSet.undo](#api-f8bca1bd12544c27a91e)
- [RollbackDisjointSet.rollback](#api-a9190a1bc682919f0286)

## 并查集 {#api-863d27ce1b01da0b6ee5}

源码：`src/stdlib/collections/sets/disjoint-set.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sets/disjoint-set.el#L1)

提供按秩合并加路径压缩的并查集，以及支持检查点与撤销的可回滚并查集。

## DisjointSet {#api-30d39064ea067db4d996}

源码：`src/stdlib/collections/sets/disjoint-set.el:41` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sets/disjoint-set.el#L41)

维护非负整数编号元素之间不相交集合划分的并查集，采用按秩合并与迭代路径压缩。

```el-signature
@assign(mode: "shared")
export class DisjointSet
```

### 示例：合并集合并查询连通性

```el
import { DisjointSet } from "el:collections/sets/disjoint-set.el"
let sets = DisjointSet(4)
sets.unite(0, 1)
sets.unite(1, 2)
console.stdout.writeLine(sets.connected(0, 2))
```

## DisjointSet.constructor {#api-e3272d28eac731f3c2cb}

源码：`src/stdlib/collections/sets/disjoint-set.el:56` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sets/disjoint-set.el#L56)

创建包含指定数量独立元素的并查集。

```el-signature
constructor(initialCount: Number = 0)
```

**参数**：initialCount 初始元素数量，须为非负有限整数，默认为 0。

### 示例：构造包含四个元素的并查集

```el
import { DisjointSet } from "el:collections/sets/disjoint-set.el"
let sets = DisjointSet(4)
console.stdout.writeLine(sets.count)
```

## DisjointSet.count {#api-a5d8d7976bc22b39b3e9}

源码：`src/stdlib/collections/sets/disjoint-set.el:80` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sets/disjoint-set.el#L80)

返回当前维护的元素总数。

```el-signature
get count(): NativeStorageSize
```

**返回类型**：[`NativeStorageSize`](../../../types.md#api-5cf6bd5ee78fdce6d0c6)

**返回值**：元素总数。

### 示例：查询元素总数

```el
import { DisjointSet } from "el:collections/sets/disjoint-set.el"
let sets = DisjointSet(3)
console.stdout.writeLine(sets.count)
```

## DisjointSet.componentCount {#api-787c11e909d3309523aa}

源码：`src/stdlib/collections/sets/disjoint-set.el:91` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sets/disjoint-set.el#L91)

返回当前不相交连通分量的数量。

```el-signature
get componentCount(): NativeStorageSize
```

**返回类型**：[`NativeStorageSize`](../../../types.md#api-5cf6bd5ee78fdce6d0c6)

**返回值**：连通分量数。

### 示例：合并后查询连通分量数

```el
import { DisjointSet } from "el:collections/sets/disjoint-set.el"
let sets = DisjointSet(3)
sets.unite(0, 1)
console.stdout.writeLine(sets.componentCount)
```

## DisjointSet.add {#api-5c8a1b8d8f2e7ca94bf8}

源码：`src/stdlib/collections/sets/disjoint-set.el:102` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sets/disjoint-set.el#L102)

新增一个独立元素并返回其编号。

```el-signature
@discardable fn add(): NativeStorageSize
```

**返回类型**：[`NativeStorageSize`](../../../types.md#api-5cf6bd5ee78fdce6d0c6)

**返回值**：新分配的元素编号。

### 示例：动态添加新元素

```el
import { DisjointSet } from "el:collections/sets/disjoint-set.el"
let sets = DisjointSet(2)
let id = sets.add()
console.stdout.writeLine(id)
```

## DisjointSet.find {#api-03179d4be4ad65c628f4}

源码：`src/stdlib/collections/sets/disjoint-set.el:121` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sets/disjoint-set.el#L121)

查找元素所在集合的代表元，并迭代压缩查找路径。

```el-signature
fn find(element: Number): NativeStorageSize
```

**返回类型**：[`NativeStorageSize`](../../../types.md#api-5cf6bd5ee78fdce6d0c6)

**参数**：element 元素编号。

**返回值**：所属集合的代表元编号。

### 示例：查找元素所在集合的代表元

```el
import { DisjointSet } from "el:collections/sets/disjoint-set.el"
let sets = DisjointSet(3)
sets.unite(0, 2)
let root = sets.find(2)
```

## DisjointSet.unite {#api-74930e1f79d839c1a489}

源码：`src/stdlib/collections/sets/disjoint-set.el:148` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sets/disjoint-set.el#L148)

合并两个元素所在的集合。

```el-signature
@discardable fn unite(first: Number, second: Number): Bool
```

**返回类型**：[`Bool`](../../language/values.md#api-3f0af31783849ef30c6e)

**参数**：first 第一个元素编号。

**参数**：second 第二个元素编号。

**返回值**：原本不连通并完成合并时返回真，否则返回假。

### 示例：合并两个元素所在集合

```el
import { DisjointSet } from "el:collections/sets/disjoint-set.el"
let sets = DisjointSet(3)
let merged = sets.unite(0, 1)
console.stdout.writeLine(merged)
```

## DisjointSet.connected {#api-13c86d500b120a3163b8}

源码：`src/stdlib/collections/sets/disjoint-set.el:178` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sets/disjoint-set.el#L178)

判断两个元素是否属于同一个连通分量。

```el-signature
fn connected(first: Number, second: Number): Bool
```

**返回类型**：[`Bool`](../../language/values.md#api-3f0af31783849ef30c6e)

**参数**：first 第一个元素编号。

**参数**：second 第二个元素编号。

**返回值**：属于同一集合时返回真。

### 示例：判断两个元素是否连通

```el
import { DisjointSet } from "el:collections/sets/disjoint-set.el"
let sets = DisjointSet(3)
sets.unite(0, 1)
console.stdout.writeLine(sets.connected(0, 1))
```

## DisjointSet.componentSize {#api-9b5a7e4311daf0918d70}

源码：`src/stdlib/collections/sets/disjoint-set.el:193` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sets/disjoint-set.el#L193)

返回元素所在连通分量的大小。

```el-signature
fn componentSize(element: Number): NativeStorageSize
```

**返回类型**：[`NativeStorageSize`](../../../types.md#api-5cf6bd5ee78fdce6d0c6)

**参数**：element 元素编号。

**返回值**：所属集合的元素数量。

### 示例：查询连通分量大小

```el
import { DisjointSet } from "el:collections/sets/disjoint-set.el"
let sets = DisjointSet(4)
sets.unite(0, 1)
sets.unite(1, 2)
console.stdout.writeLine(sets.componentSize(0))
```

## RollbackDisjointSet {#api-6daee8368d84de35e30c}

源码：`src/stdlib/collections/sets/disjoint-set.el:208` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sets/disjoint-set.el#L208)

支持按检查点回滚与单步撤销的可回滚并查集，采用按秩合并且不做破坏性路径压缩。

```el-signature
@assign(mode: "shared")
export class RollbackDisjointSet
```

### 示例：记录检查点并回滚合并

```el
import { RollbackDisjointSet } from "el:collections/sets/disjoint-set.el"
let sets = RollbackDisjointSet(4)
let mark = sets.checkpoint()
sets.unite(0, 1)
sets.rollback(mark)
console.stdout.writeLine(sets.connected(0, 1))
```

## RollbackDisjointSet.constructor {#api-3c0f513b901b5228a1c8}

源码：`src/stdlib/collections/sets/disjoint-set.el:224` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sets/disjoint-set.el#L224)

创建包含指定数量独立元素的可回滚并查集。

```el-signature
constructor(initialCount: Number = 0)
```

**参数**：initialCount 初始元素数量，须为非负有限整数，默认为 0。

### 示例：构造可回滚并查集

```el
import { RollbackDisjointSet } from "el:collections/sets/disjoint-set.el"
let sets = RollbackDisjointSet(4)
console.stdout.writeLine(sets.count)
```

## RollbackDisjointSet.count {#api-358e9ed10804079b1fdd}

源码：`src/stdlib/collections/sets/disjoint-set.el:248` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sets/disjoint-set.el#L248)

返回当前维护的元素总数。

```el-signature
get count(): NativeStorageSize
```

**返回类型**：[`NativeStorageSize`](../../../types.md#api-5cf6bd5ee78fdce6d0c6)

**返回值**：元素总数。

### 示例：查询元素总数

```el
import { RollbackDisjointSet } from "el:collections/sets/disjoint-set.el"
let sets = RollbackDisjointSet(3)
console.stdout.writeLine(sets.count)
```

## RollbackDisjointSet.componentCount {#api-0cecb7e1465d8a63df2d}

源码：`src/stdlib/collections/sets/disjoint-set.el:259` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sets/disjoint-set.el#L259)

返回当前不相交连通分量的数量。

```el-signature
get componentCount(): NativeStorageSize
```

**返回类型**：[`NativeStorageSize`](../../../types.md#api-5cf6bd5ee78fdce6d0c6)

**返回值**：连通分量数。

### 示例：查询连通分量数

```el
import { RollbackDisjointSet } from "el:collections/sets/disjoint-set.el"
let sets = RollbackDisjointSet(3)
sets.unite(0, 1)
console.stdout.writeLine(sets.componentCount)
```

## RollbackDisjointSet.historyCount {#api-01476c44bcc0617ce196}

源码：`src/stdlib/collections/sets/disjoint-set.el:270` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sets/disjoint-set.el#L270)

返回当前可撤销合并操作的历史栈深度。

```el-signature
get historyCount(): NativeStorageSize
```

**返回类型**：[`NativeStorageSize`](../../../types.md#api-5cf6bd5ee78fdce6d0c6)

**返回值**：历史记录数量。

### 示例：查询合并历史栈深度

```el
import { RollbackDisjointSet } from "el:collections/sets/disjoint-set.el"
let sets = RollbackDisjointSet(3)
sets.unite(0, 1)
console.stdout.writeLine(sets.historyCount)
```

## RollbackDisjointSet.add {#api-eeb697284f45f5ce949c}

源码：`src/stdlib/collections/sets/disjoint-set.el:281` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sets/disjoint-set.el#L281)

新增一个独立元素并返回其编号。

```el-signature
@discardable fn add(): NativeStorageSize
```

**返回类型**：[`NativeStorageSize`](../../../types.md#api-5cf6bd5ee78fdce6d0c6)

**返回值**：新分配的元素编号。

### 示例：添加新元素

```el
import { RollbackDisjointSet } from "el:collections/sets/disjoint-set.el"
let sets = RollbackDisjointSet(2)
let id = sets.add()
console.stdout.writeLine(id)
```

## RollbackDisjointSet.find {#api-94c12629e518ea5968d3}

源码：`src/stdlib/collections/sets/disjoint-set.el:300` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sets/disjoint-set.el#L300)

查找元素所在集合的代表元，不修改父指针以保持历史可回滚。

```el-signature
fn find(element: Number): NativeStorageSize
```

**返回类型**：[`NativeStorageSize`](../../../types.md#api-5cf6bd5ee78fdce6d0c6)

**参数**：element 元素编号。

**返回值**：所属集合的代表元编号。

### 示例：查找代表元

```el
import { RollbackDisjointSet } from "el:collections/sets/disjoint-set.el"
let sets = RollbackDisjointSet(3)
sets.unite(0, 2)
let root = sets.find(2)
```

## RollbackDisjointSet.unite {#api-8fb48bb0769a81881d35}

源码：`src/stdlib/collections/sets/disjoint-set.el:321` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sets/disjoint-set.el#L321)

合并两个元素所在的集合，并将成功合并记入历史栈。

```el-signature
@discardable fn unite(first: Number, second: Number): Bool
```

**返回类型**：[`Bool`](../../language/values.md#api-3f0af31783849ef30c6e)

**参数**：first 第一个元素编号。

**参数**：second 第二个元素编号。

**返回值**：原本不连通并完成合并时返回真，否则返回假。

### 示例：合并集合并记录历史

```el
import { RollbackDisjointSet } from "el:collections/sets/disjoint-set.el"
let sets = RollbackDisjointSet(3)
let merged = sets.unite(0, 1)
console.stdout.writeLine(merged)
```

## RollbackDisjointSet.connected {#api-2f0b568bc81b9f1a7ce5}

源码：`src/stdlib/collections/sets/disjoint-set.el:353` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sets/disjoint-set.el#L353)

判断两个元素是否属于同一个连通分量。

```el-signature
fn connected(first: Number, second: Number): Bool
```

**返回类型**：[`Bool`](../../language/values.md#api-3f0af31783849ef30c6e)

**参数**：first 第一个元素编号。

**参数**：second 第二个元素编号。

**返回值**：属于同一集合时返回真。

### 示例：判断两个元素是否连通

```el
import { RollbackDisjointSet } from "el:collections/sets/disjoint-set.el"
let sets = RollbackDisjointSet(3)
sets.unite(0, 1)
console.stdout.writeLine(sets.connected(0, 1))
```

## RollbackDisjointSet.componentSize {#api-3ea0b20f870f0e740ba9}

源码：`src/stdlib/collections/sets/disjoint-set.el:367` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sets/disjoint-set.el#L367)

返回元素所在连通分量的大小。

```el-signature
fn componentSize(element: Number): NativeStorageSize
```

**返回类型**：[`NativeStorageSize`](../../../types.md#api-5cf6bd5ee78fdce6d0c6)

**参数**：element 元素编号。

**返回值**：所属集合的元素数量。

### 示例：查询连通分量大小

```el
import { RollbackDisjointSet } from "el:collections/sets/disjoint-set.el"
let sets = RollbackDisjointSet(4)
sets.unite(0, 1)
console.stdout.writeLine(sets.componentSize(0))
```

## RollbackDisjointSet.checkpoint {#api-6ffafa10ee13f02f928f}

源码：`src/stdlib/collections/sets/disjoint-set.el:380` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sets/disjoint-set.el#L380)

记录当前历史栈深度作为回滚检查点。

```el-signature
fn checkpoint(): NativeStorageSize
```

**返回类型**：[`NativeStorageSize`](../../../types.md#api-5cf6bd5ee78fdce6d0c6)

**返回值**：当前历史栈深度。

### 示例：记录回滚检查点

```el
import { RollbackDisjointSet } from "el:collections/sets/disjoint-set.el"
let sets = RollbackDisjointSet(3)
let mark = sets.checkpoint()
console.stdout.writeLine(mark)
```

## RollbackDisjointSet.undo {#api-f8bca1bd12544c27a91e}

源码：`src/stdlib/collections/sets/disjoint-set.el:393` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sets/disjoint-set.el#L393)

撤销最近一次成功的合并操作。

```el-signature
@discardable fn undo(): Bool
```

**返回类型**：[`Bool`](../../language/values.md#api-3f0af31783849ef30c6e)

**返回值**：存在可撤销操作并完成撤销时返回真，否则返回假。

### 示例：撤销最近一次合并

```el
import { RollbackDisjointSet } from "el:collections/sets/disjoint-set.el"
let sets = RollbackDisjointSet(3)
sets.unite(0, 1)
console.stdout.writeLine(sets.undo())
```

## RollbackDisjointSet.rollback {#api-a9190a1bc682919f0286}

源码：`src/stdlib/collections/sets/disjoint-set.el:416` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sets/disjoint-set.el#L416)

回滚历史栈直至达到指定检查点。

```el-signature
fn rollback(mark: Number)
```

**参数**：mark 由 checkpoint 返回的目标历史栈深度。

### 示例：回滚到指定检查点

```el
import { RollbackDisjointSet } from "el:collections/sets/disjoint-set.el"
let sets = RollbackDisjointSet(3)
let mark = sets.checkpoint()
sets.unite(0, 1)
sets.rollback(mark)
console.stdout.writeLine(sets.connected(0, 1))
```
