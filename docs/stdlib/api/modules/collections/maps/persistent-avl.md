# collections/maps/persistent-avl.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/collections.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 成员总览

- [PersistentAvlMap.empty](#api-3ba776c821459bc6b9f3)
- [PersistentAvlMap.createValueCache](#api-4caa148fedd854161f09)
- [PersistentAvlMap.count](#api-cf47c4940424d7ae69a1)
- [PersistentAvlMap.height](#api-db5b8747f58238c0a9f2)
- [PersistentAvlMap.sameSnapshot](#api-51ad1ef9ff39f18307e8)
- [PersistentAvlMap.with](#api-f6dfbc919c70657e2bc5)
- [PersistentAvlMap.without](#api-7edfd048725f5702dda4)
- [PersistentAvlMap.range](#api-43e68fb20cb7f1cff46a)
- [PersistentAvlMap.rangeClosed](#api-f3f87c0d06247321f193)
- [PersistentAvlMap.merge](#api-e7eaad1d17fd7acca0e9)
- [PersistentAvlMap.mapValues](#api-fd44c31f48e7f9025c3b)

## 持久化 AVL 映射 {#api-a3a4312d7acf83a9ca18}

源码：`src/stdlib/collections/maps/persistent-avl.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/persistent-avl.el#L1)

提供不可变、结构共享的平衡 AVL 有序映射，支持 O(1) 快照共享、O(log N) 路径复制更新、有序范围查询以及带身份记忆化的值映射。

## PersistentAvlEntry {#api-ee6973ef24ce7db4d039}

源码：`src/stdlib/collections/maps/persistent-avl.el:36` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/persistent-avl.el#L36)

持久化 AVL 映射中的不可变键值对条目。

```el-signature
export @assign(mode: "shared") class PersistentAvlEntry<key: type, value: type> extends @shared MapEntry<key: key, value: value>
```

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

源码：`src/stdlib/collections/maps/persistent-avl.el:102` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/persistent-avl.el#L102)

创建以键和值类型参数化的持久化平衡 AVL 映射类型。
快照共享树根，插入与删除仅路径复制从根到叶的受影响节点，原映射完全不可变。
`mapValues` 使用基于对象身份（`===`）的 DAG 记忆化缓存，保持共享子树与共享条目在变换后继续共享。

```el-signature
@inferConstruction
export fn PersistentAvlMap<key: type, value: type>: type
```

**返回类型**：[`type`](../../../../../reference/language/types.md)

**参数**：key 键类型，须满足全序比较合同。

**参数**：value 映射值类型。

**返回值**：可实例化的 PersistentAvlMap 类型。

### 示例：创建并不可变更新持久化 AVL 映射

```el
let base = PersistentAvlMap<key: Text, value: Number>.empty()
let next = base.with("ada", 98).with("grace", 99)
console.stdout.writeLine(base.count)
console.stdout.writeLine((next.get("ada") ? 0))
```

## PersistentAvlMap.empty {#api-3ba776c821459bc6b9f3}

源码：`src/stdlib/collections/maps/persistent-avl.el:148` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/persistent-avl.el#L148)

返回一个空的持久化 AVL 映射实例。

```el-signature
static fn empty(): PersistentAvlMap<key: key, value: value>
```

**返回类型**：[`PersistentAvlMap`](persistent-avl.md#api-2d408179cca83a140c0b)<key: `key`, value: `value`>

未解析：`key`、`value`

**返回值**：空的持久化映射。

### 示例：创建空的持久化 AVL 映射

```el
import { PersistentAvlMap } from "el:collections/maps/persistent-avl.el"
let map = PersistentAvlMap<key: Text, value: Number>.empty()
console.stdout.writeLine(map.isEmpty)
```

## PersistentAvlMap.createValueCache {#api-4caa148fedd854161f09}

源码：`src/stdlib/collections/maps/persistent-avl.el:162` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/persistent-avl.el#L162)

创建一个可跨多次 `mapValues` 调用复用的 DAG 身份记忆化缓存。
对共享子树的多个历史快照依次调用 `mapValues(transform, cache)` 时，公共子树与条目只会被变换一次。

```el-signature
static fn createValueCache(): ValueMapCache
```

**返回类型**：`ValueMapCache`

未解析：`ValueMapCache`

**返回值**：可传递给 `mapValues` 的记忆化缓存对象。

### 示例：跨快照复用值变换缓存

```el
import { PersistentAvlMap } from "el:collections/maps/persistent-avl.el"
let base = PersistentAvlMap<key: Text, value: Number>.empty().with("a", 1)
let cache = PersistentAvlMap<key: Text, value: Number>.createValueCache()
let mapped = base.mapValues((v) => v + 1, cache)
```

## PersistentAvlMap.count {#api-cf47c4940424d7ae69a1}

源码：`src/stdlib/collections/maps/persistent-avl.el:220` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/persistent-avl.el#L220)

返回当前映射中的键值对数量。

```el-signature
override get count(): NativeStorageSize
```

**返回类型**：[`NativeStorageSize`](../../../types.md#api-5cf6bd5ee78fdce6d0c6)

**返回值**：条目数量。

### 示例：查询映射条目数量

```el
import { PersistentAvlMap } from "el:collections/maps/persistent-avl.el"
let map = PersistentAvlMap<key: Text, value: Number>().with("ada", 98)
console.stdout.writeLine(map.count)
```

## PersistentAvlMap.height {#api-db5b8747f58238c0a9f2}

源码：`src/stdlib/collections/maps/persistent-avl.el:230` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/persistent-avl.el#L230)

返回当前 AVL 树的高度，空树为 0。

```el-signature
get height(): NativeStorageSize
```

**返回类型**：[`NativeStorageSize`](../../../types.md#api-5cf6bd5ee78fdce6d0c6)

**返回值**：树高度。

### 示例：查询 AVL 树高度

```el
import { PersistentAvlMap } from "el:collections/maps/persistent-avl.el"
let map = PersistentAvlMap<key: Text, value: Number>().with("a", 1).with("b", 2)
console.stdout.writeLine(map.height)
```

## PersistentAvlMap.sameSnapshot {#api-51ad1ef9ff39f18307e8}

源码：`src/stdlib/collections/maps/persistent-avl.el:242` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/persistent-avl.el#L242)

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
let map = PersistentAvlMap<key: Text, value: Number>().with("a", 1)
let same = map.without("missing")
console.stdout.writeLine(map.sameSnapshot(same))
```

## PersistentAvlMap.with {#api-f6dfbc919c70657e2bc5}

源码：`src/stdlib/collections/maps/persistent-avl.el:389` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/persistent-avl.el#L389)

返回包含新键值对或更新后键值对的新映射，原映射保持不变。

```el-signature
fn with(k: key, val: value): PersistentAvlMap<key: key, value: value>
```

**返回类型**：[`PersistentAvlMap`](persistent-avl.md#api-2d408179cca83a140c0b)<key: `key`, value: `value`>

未解析：`key`、`value`

**参数**：k 要写入的键。

**参数**：val 要关联的值。

**返回值**：更新后的新持久化映射。

### 示例：不可变写入键值对

```el
import { PersistentAvlMap } from "el:collections/maps/persistent-avl.el"
let base = PersistentAvlMap<key: Text, value: Number>()
let next = base.with("ada", 98)
console.stdout.writeLine(next.count)
```

## PersistentAvlMap.without {#api-7edfd048725f5702dda4}

源码：`src/stdlib/collections/maps/persistent-avl.el:405` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/persistent-avl.el#L405)

返回移除给定键后的新映射；键不存在时直接返回当前映射，原映射保持不变。

```el-signature
fn without(k: key): PersistentAvlMap<key: key, value: value>
```

**返回类型**：[`PersistentAvlMap`](persistent-avl.md#api-2d408179cca83a140c0b)<key: `key`, value: `value`>

未解析：`key`、`value`

**参数**：k 要删除的键。

**返回值**：删除后的持久化映射。

### 示例：不可变删除键

```el
import { PersistentAvlMap } from "el:collections/maps/persistent-avl.el"
let map = PersistentAvlMap<key: Text, value: Number>().with("ada", 98)
let after = map.without("ada")
console.stdout.writeLine(after.isEmpty)
```

## PersistentAvlMap.range {#api-43e68fb20cb7f1cff46a}

源码：`src/stdlib/collections/maps/persistent-avl.el:485` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/persistent-avl.el#L485)

返回键落在左闭右开区间 `[start, end)` 内的所有有序条目。

```el-signature
fn range(start: key, end: key): Entry[]
```

**返回类型**：`Entry`[]

未解析：`Entry`

**参数**：start 范围下界（含）。

**参数**：end 范围上界（不含）。

**返回值**：满足范围条件的有序条目数组。

### 示例：查询左闭右开区间内的有序条目

```el
import { PersistentAvlMap } from "el:collections/maps/persistent-avl.el"
let map = PersistentAvlMap<key: Number, value: Text>().with(1, "a").with(2, "b").with(5, "e")
let slice = map.range(1, 3)
console.stdout.writeLine(slice.count)
```

## PersistentAvlMap.rangeClosed {#api-f3f87c0d06247321f193}

源码：`src/stdlib/collections/maps/persistent-avl.el:503` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/persistent-avl.el#L503)

返回键落在闭区间 `[minKey, maxKey]` 内的所有有序条目。

```el-signature
fn rangeClosed(minKey: key, maxKey: key): Entry[]
```

**返回类型**：`Entry`[]

未解析：`Entry`

**参数**：minKey 范围下界（含）。

**参数**：maxKey 范围上界（含）。

**返回值**：满足范围条件的有序条目数组。

### 示例：查询闭区间内的有序条目

```el
import { PersistentAvlMap } from "el:collections/maps/persistent-avl.el"
let map = PersistentAvlMap<key: Number, value: Text>().with(1, "a").with(2, "b").with(5, "e")
let slice = map.rangeClosed(1, 2)
console.stdout.writeLine(slice.count)
```

## PersistentAvlMap.merge {#api-e7eaad1d17fd7acca0e9}

源码：`src/stdlib/collections/maps/persistent-avl.el:525` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/persistent-avl.el#L525)

合并另一个持久化 AVL 映射，重复键以 `other` 的值为准，原映射均保持不变。

```el-signature
fn merge(other: PersistentAvlMap<key: key, value: value>): PersistentAvlMap<key: key, value: value>
```

**返回类型**：[`PersistentAvlMap`](persistent-avl.md#api-2d408179cca83a140c0b)<key: `key`, value: [`value`](../../../types.md#api-108449499b5ec541352c)>

未解析：`key`

**参数**：other 要合并进来的映射。

**返回值**：合并后的新持久化映射。

### 示例：合并两个持久化 AVL 映射

```el
import { PersistentAvlMap } from "el:collections/maps/persistent-avl.el"
let left = PersistentAvlMap<key: Text, value: Number>().with("a", 1)
let right = PersistentAvlMap<key: Text, value: Number>().with("b", 2)
let merged = left.merge(right)
console.stdout.writeLine(merged.count)
```

## PersistentAvlMap.mapValues {#api-fd44c31f48e7f9025c3b}

源码：`src/stdlib/collections/maps/persistent-avl.el:548` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/persistent-avl.el#L548)

对映射中的每个值应用变换函数并返回保持相同树形结构的新映射。
使用基于对象身份（`===`）的 DAG 记忆化缓存，使共享子树与共享条目在结果中继续共享。

```el-signature
fn mapValues(transform, cache: ValueMapCache | nil_t = nil): PersistentAvlMap<key: key, value: value>
```

**返回类型**：[`PersistentAvlMap`](persistent-avl.md#api-2d408179cca83a140c0b)<key: `key`, value: `value`>

未解析：`key`、`value`

**参数**：transform 值变换函数 `(val) => newVal`。

**参数**：cache 可选的可复用记忆化缓存，由 `PersistentAvlMap.createValueCache()` 创建。

**返回值**：变换后的新持久化映射。

### 示例：批量变换映射中的值

```el
import { PersistentAvlMap } from "el:collections/maps/persistent-avl.el"
let map = PersistentAvlMap<key: Text, value: Number>().with("a", 2).with("b", 3)
let doubled = map.mapValues((v) => v * 2)
console.stdout.writeLine(doubled.count)
```
