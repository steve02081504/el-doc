# collections/maps/persistent-avl.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/collections.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 成员总览

- [PersistentAvlMap.empty](#api-3ba776c821459bc6b9f3)
- [PersistentAvlMap.createValueCache](#api-4caa148fedd854161f09)
- [PersistentAvlMap.count](#api-cf47c4940424d7ae69a1)
- [PersistentAvlMap.isEmpty](#api-4c668c84c3bc75eceb7d)
- [PersistentAvlMap.height](#api-db5b8747f58238c0a9f2)
- [PersistentAvlMap.sameSnapshot](#api-51ad1ef9ff39f18307e8)
- [PersistentAvlMap.get](#api-eef0024cf582925a5a51)
- [PersistentAvlMap.has](#api-619d984a3e1965f5b879)
- [PersistentAvlMap.set](#api-0b302447b47f9fa734e4)
- [PersistentAvlMap.remove](#api-f1f2f866b55c17f0397d)
- [PersistentAvlMap.forEach](#api-4e3831d2c3bb9b01036c)
- [PersistentAvlMap.entries](#api-f12b50f65613a3975fec)
- [PersistentAvlMap.keys](#api-9a591f4a74882a5c8c18)
- [PersistentAvlMap.range](#api-43e68fb20cb7f1cff46a)
- [PersistentAvlMap.merge](#api-e7eaad1d17fd7acca0e9)
- [PersistentAvlMap.mapValues](#api-fd44c31f48e7f9025c3b)

## 持久化 AVL 映射 {#api-a3a4312d7acf83a9ca18}

源码：`src/stdlib/collections/maps/persistent-avl.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/persistent-avl.el#L1)

提供不可变、结构共享的平衡 AVL 有序映射，支持 O(1) 快照共享、O(log N) 路径复制更新、有序范围查询以及带身份记忆化的值映射。

## PersistentAvlEntry {#api-ee6973ef24ce7db4d039}

源码：`src/stdlib/collections/maps/persistent-avl.el:32` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/persistent-avl.el#L32)

持久化 AVL 映射中的不可变键值对条目。

```el-signature
export fn PersistentAvlEntry(key: type, value: type): type
```

**返回类型**：[`type`](../../../../../reference/language/types.md)

**参数**：key 键类型。

**参数**：value 值类型。

**返回值**：可实例化的条目类型。

### 示例：创建并读取持久化有序映射条目

```el
let entry = PersistentAvlEntry<key: Text, value: Number>("ada", 98)
console.stdout.writeLine(entry.key)
console.stdout.writeLine(entry.value)
```

## PersistentAvlMap {#api-2d408179cca83a140c0b}

源码：`src/stdlib/collections/maps/persistent-avl.el:106` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/persistent-avl.el#L106)

创建以键和值类型参数化的持久化平衡 AVL 映射类型。
快照共享树根，插入与删除仅路径复制从根到叶的受影响节点，原映射完全不可变。
`mapValues` 使用基于对象身份（`===`）的 DAG 记忆化缓存，保持共享子树与共享条目在变换后继续共享。

```el-signature
@inferConstruction
export fn PersistentAvlMap(key: type, value: type): type
```

**返回类型**：[`type`](../../../../../reference/language/types.md)

**参数**：key 键类型，须满足全序比较合同。

**参数**：value 映射值类型。

**返回值**：可实例化的 PersistentAvlMap 类型。

### 示例：创建并不可变更新持久化 AVL 映射

```el
let base = PersistentAvlMap<key: Text, value: Number>.empty()
let next = base.set("ada", 98).set("grace", 99)
console.stdout.writeLine(base.count)
console.stdout.writeLine((next.get("ada") ? 0))
```

## PersistentAvlMap.empty {#api-3ba776c821459bc6b9f3}

源码：`src/stdlib/collections/maps/persistent-avl.el:146` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/persistent-avl.el#L146)

返回一个空的持久化 AVL 映射实例。

```el-signature
static fn empty(): PersistentAvlMap<key: key, value: value>
```

**返回类型**：[`PersistentAvlMap`](persistent-avl.md#api-2d408179cca83a140c0b)<key: [`key`](../../../types.md#api-a7ace77f972373517f18), value: [`value`](../../../types.md#api-df0dd215bf76a1ddae61)>

**返回值**：空的持久化映射。

### 示例：创建空的持久化 AVL 映射

```el
import { PersistentAvlMap } from "el:collections/maps/persistent-avl.el"
let map = PersistentAvlMap<key: Text, value: Number>.empty()
console.stdout.writeLine(map.isEmpty)
```

## PersistentAvlMap.createValueCache {#api-4caa148fedd854161f09}

源码：`src/stdlib/collections/maps/persistent-avl.el:161` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/persistent-avl.el#L161)

创建一个可跨多次 `mapValues` 调用复用的 DAG 身份记忆化缓存。
对共享子树的多个历史快照依次调用 `mapValues(transform, cache)` 时，公共子树与条目只会被变换一次。

```el-signature
static fn createValueCache(): ValueMapCache
```

**返回类型**：[`ValueMapCache`](../../../types.md#api-cd10d0b385f3ed4a6ab9)

**返回值**：可传递给 `mapValues` 的记忆化缓存对象。

### 示例：跨快照复用值变换缓存

```el
import { PersistentAvlMap } from "el:collections/maps/persistent-avl.el"
let base = PersistentAvlMap<key: Text, value: Number>.empty().set("a", 1)
let cache = PersistentAvlMap<key: Text, value: Number>.createValueCache()
let mapped = base.mapValues((v) => v + 1, cache)
```

## PersistentAvlMap.count {#api-cf47c4940424d7ae69a1}

源码：`src/stdlib/collections/maps/persistent-avl.el:220` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/persistent-avl.el#L220)

返回当前映射中的键值对数量。

```el-signature
get count(): Number
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)

**返回值**：条目数量。

### 示例：查询映射条目数量

```el
import { PersistentAvlMap } from "el:collections/maps/persistent-avl.el"
let map = PersistentAvlMap<key: Text, value: Number>().set("ada", 98)
console.stdout.writeLine(map.count)
```

## PersistentAvlMap.isEmpty {#api-4c668c84c3bc75eceb7d}

源码：`src/stdlib/collections/maps/persistent-avl.el:231` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/persistent-avl.el#L231)

返回当前映射是否为空。

```el-signature
get isEmpty(): Bool
```

**返回类型**：[`Bool`](../../language/values.md#api-3f0af31783849ef30c6e)

**返回值**：无任何条目时为真。

### 示例：检查映射是否为空

```el
import { PersistentAvlMap } from "el:collections/maps/persistent-avl.el"
let map = PersistentAvlMap<key: Text, value: Number>()
console.stdout.writeLine(map.isEmpty)
```

## PersistentAvlMap.height {#api-db5b8747f58238c0a9f2}

源码：`src/stdlib/collections/maps/persistent-avl.el:242` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/persistent-avl.el#L242)

返回当前 AVL 树的高度，空树为 0。

```el-signature
get height(): Number
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)

**返回值**：树高度。

### 示例：查询 AVL 树高度

```el
import { PersistentAvlMap } from "el:collections/maps/persistent-avl.el"
let map = PersistentAvlMap<key: Text, value: Number>().set("a", 1).set("b", 2)
console.stdout.writeLine(map.height)
```

## PersistentAvlMap.sameSnapshot {#api-51ad1ef9ff39f18307e8}

源码：`src/stdlib/collections/maps/persistent-avl.el:255` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/persistent-avl.el#L255)

以 O(1) 身份比较检查两个持久化映射是否共享同一个根节点快照。

```el-signature
fn sameSnapshot(other: PersistentAvlMap<key: key, value: value>): Bool
```

**返回类型**：[`Bool`](../../language/values.md#api-3f0af31783849ef30c6e)

**参数**：other 另一个持久化 AVL 映射。

**返回值**：共享同一根节点时为真。

### 示例：检查两个映射是否共享同一快照

```el
import { PersistentAvlMap } from "el:collections/maps/persistent-avl.el"
let map = PersistentAvlMap<key: Text, value: Number>().set("a", 1)
let same = map.remove("missing")
console.stdout.writeLine(map.sameSnapshot(same))
```

## PersistentAvlMap.get {#api-eef0024cf582925a5a51}

源码：`src/stdlib/collections/maps/persistent-avl.el:364` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/persistent-avl.el#L364)

按键查找关联值，未找到时返回 `nil`。

```el-signature
fn get(k: key): value | nil_t
```

**返回类型**：[`value`](../../../types.md#api-df0dd215bf76a1ddae61) | [`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

**参数**：k 要查找的键。

**返回值**：对应的值或 `nil`。

### 示例：按键读取值

```el
import { PersistentAvlMap } from "el:collections/maps/persistent-avl.el"
let map = PersistentAvlMap<key: Text, value: Number>().set("ada", 98)
let score = map.get("ada")
```

## PersistentAvlMap.has {#api-619d984a3e1965f5b879}

源码：`src/stdlib/collections/maps/persistent-avl.el:380` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/persistent-avl.el#L380)

检查给定键是否存在于映射中。

```el-signature
fn has(k: key): Bool
```

**返回类型**：[`Bool`](../../language/values.md#api-3f0af31783849ef30c6e)

**参数**：k 要检查的键。

**返回值**：存在时为真。

### 示例：检查键是否存在

```el
import { PersistentAvlMap } from "el:collections/maps/persistent-avl.el"
let map = PersistentAvlMap<key: Text, value: Number>().set("ada", 98)
console.stdout.writeLine(map.has("ada"))
```

## PersistentAvlMap.set {#api-0b302447b47f9fa734e4}

源码：`src/stdlib/collections/maps/persistent-avl.el:396` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/persistent-avl.el#L396)

返回包含新键值对或更新后键值对的新映射，原映射保持不变。

```el-signature
fn set(k: key, val: value): PersistentAvlMap<key: key, value: value>
```

**返回类型**：[`PersistentAvlMap`](persistent-avl.md#api-2d408179cca83a140c0b)<key: [`key`](../../../types.md#api-a7ace77f972373517f18), value: [`value`](../../../types.md#api-df0dd215bf76a1ddae61)>

**参数**：k 要写入的键。

**参数**：val 要关联的值。

**返回值**：更新后的新持久化映射。

### 示例：不可变写入键值对

```el
import { PersistentAvlMap } from "el:collections/maps/persistent-avl.el"
let base = PersistentAvlMap<key: Text, value: Number>()
let next = base.set("ada", 98)
console.stdout.writeLine(next.count)
```

## PersistentAvlMap.remove {#api-f1f2f866b55c17f0397d}

源码：`src/stdlib/collections/maps/persistent-avl.el:413` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/persistent-avl.el#L413)

返回移除给定键后的新映射；键不存在时直接返回当前映射，原映射保持不变。

```el-signature
fn remove(k: key): PersistentAvlMap<key: key, value: value>
```

**返回类型**：[`PersistentAvlMap`](persistent-avl.md#api-2d408179cca83a140c0b)<key: [`key`](../../../types.md#api-a7ace77f972373517f18), value: [`value`](../../../types.md#api-df0dd215bf76a1ddae61)>

**参数**：k 要删除的键。

**返回值**：删除后的持久化映射。

### 示例：不可变删除键

```el
import { PersistentAvlMap } from "el:collections/maps/persistent-avl.el"
let map = PersistentAvlMap<key: Text, value: Number>().set("ada", 98)
let after = map.remove("ada")
console.stdout.writeLine(after.isEmpty)
```

## PersistentAvlMap.forEach {#api-4e3831d2c3bb9b01036c}

源码：`src/stdlib/collections/maps/persistent-avl.el:429` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/persistent-avl.el#L429)

按键升序遍历映射中的每个键值对条目并调用回调函数。

```el-signature
fn forEach(visit)
```

**参数**：visit 接收 `PersistentAvlEntry` 的访问函数。

### 示例：按键升序遍历条目

```el
import { PersistentAvlMap } from "el:collections/maps/persistent-avl.el"
let map = PersistentAvlMap<key: Text, value: Number>().set("b", 2).set("a", 1)
map.forEach((entry) => console.stdout.writeLine(entry.key))
```

## PersistentAvlMap.entries {#api-f12b50f65613a3975fec}

源码：`src/stdlib/collections/maps/persistent-avl.el:443` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/persistent-avl.el#L443)

返回按键升序排列的所有键值对条目数组。

```el-signature
fn entries(): Entry[]
```

**返回类型**：[`Entry`](../../../types.md#api-72bf54f6d64ee74b5a0e)[]

**返回值**：有序条目数组。

### 示例：导出按键升序排列的条目

```el
import { PersistentAvlMap } from "el:collections/maps/persistent-avl.el"
let map = PersistentAvlMap<key: Text, value: Number>().set("b", 2).set("a", 1)
let items = map.entries()
console.stdout.writeLine(items.count)
```

## PersistentAvlMap.keys {#api-9a591f4a74882a5c8c18}

源码：`src/stdlib/collections/maps/persistent-avl.el:459` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/persistent-avl.el#L459)

返回按键升序排列的所有键数组。

```el-signature
fn keys(): key[]
```

**返回类型**：[`key`](../../../types.md#api-a7ace77f972373517f18)[]

**返回值**：有序键数组。

### 示例：导出有序键数组

```el
import { PersistentAvlMap } from "el:collections/maps/persistent-avl.el"
let map = PersistentAvlMap<key: Text, value: Number>().set("b", 2).set("a", 1)
let keys = map.keys()
console.stdout.writeLine(keys.count)
```

## PersistentAvlMap.range {#api-43e68fb20cb7f1cff46a}

源码：`src/stdlib/collections/maps/persistent-avl.el:477` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/persistent-avl.el#L477)

返回键落在闭区间 `[minKey, maxKey]` 内的所有有序条目。

```el-signature
fn range(minKey: key, maxKey: key): Entry[]
```

**返回类型**：[`Entry`](../../../types.md#api-72bf54f6d64ee74b5a0e)[]

**参数**：minKey 范围下界（含）。

**参数**：maxKey 范围上界（含）。

**返回值**：满足范围条件的有序条目数组。

### 示例：查询闭区间内的有序条目

```el
import { PersistentAvlMap } from "el:collections/maps/persistent-avl.el"
let map = PersistentAvlMap<key: Number, value: Text>().set(1, "a").set(2, "b").set(5, "e")
let slice = map.range(1, 3)
console.stdout.writeLine(slice.count)
```

## PersistentAvlMap.merge {#api-e7eaad1d17fd7acca0e9}

源码：`src/stdlib/collections/maps/persistent-avl.el:496` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/persistent-avl.el#L496)

合并另一个持久化 AVL 映射，重复键以 `other` 的值为准，原映射均保持不变。

```el-signature
fn merge(other: PersistentAvlMap<key: key, value: value>): PersistentAvlMap<key: key, value: value>
```

**返回类型**：[`PersistentAvlMap`](persistent-avl.md#api-2d408179cca83a140c0b)<key: [`key`](../../../types.md#api-a7ace77f972373517f18), value: [`value`](../../../types.md#api-bcabe68f273a3b049ab8)>

**参数**：other 要合并进来的映射。

**返回值**：合并后的新持久化映射。

### 示例：合并两个持久化 AVL 映射

```el
import { PersistentAvlMap } from "el:collections/maps/persistent-avl.el"
let left = PersistentAvlMap<key: Text, value: Number>().set("a", 1)
let right = PersistentAvlMap<key: Text, value: Number>().set("b", 2)
let merged = left.merge(right)
console.stdout.writeLine(merged.count)
```

## PersistentAvlMap.mapValues {#api-fd44c31f48e7f9025c3b}

源码：`src/stdlib/collections/maps/persistent-avl.el:520` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/persistent-avl.el#L520)

对映射中的每个值应用变换函数并返回保持相同树形结构的新映射。
使用基于对象身份（`===`）的 DAG 记忆化缓存，使共享子树与共享条目在结果中继续共享。

```el-signature
fn mapValues(transform, cache: ValueMapCache | nil_t = nil): PersistentAvlMap<key: key, value: value>
```

**返回类型**：[`PersistentAvlMap`](persistent-avl.md#api-2d408179cca83a140c0b)<key: [`key`](../../../types.md#api-a7ace77f972373517f18), value: [`value`](../../../types.md#api-df0dd215bf76a1ddae61)>

**参数**：transform 值变换函数 `(val) => newVal`。

**参数**：cache 可选的可复用记忆化缓存，由 `PersistentAvlMap.createValueCache()` 创建。

**返回值**：变换后的新持久化映射。

### 示例：批量变换映射中的值

```el
import { PersistentAvlMap } from "el:collections/maps/persistent-avl.el"
let map = PersistentAvlMap<key: Text, value: Number>().set("a", 2).set("b", 3)
let doubled = map.mapValues((v) => v * 2)
console.stdout.writeLine(doubled.count)
```
