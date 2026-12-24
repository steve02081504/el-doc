# collections/spatial/rtree.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/collections.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 成员总览

- [RTree3D.count](#api-fdf98e8fefaea17bdb15)
- [RTree3D.bounds](#api-382a0943127fa386a70f)
- [RTree3D.clear](#api-cfa2f41ae5c354cbed45)
- [RTree3D.insert](#api-2c5bb70c352746042f5a)
- [RTree3D.remove](#api-7df38c1d0dad30a3f4a3)
- [RTree3D.queryBox](#api-fb1fca31462d7d0821bd)
- [RTree3D.queryPoint](#api-d6051dcab6b6dec8850d)

## 三维动态空间索引 R-Tree {#api-46db88c8bfd2f5d4b1b2}

源码：`src/stdlib/collections/spatial/rtree.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/spatial/rtree.el#L1)



## RTreeEntry {#api-16ef236117b3053b73ca}

源码：`src/stdlib/collections/spatial/rtree.el:18` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/spatial/rtree.el#L18)

R-Tree 叶节点条目，关联外部标识 `id` 与三维包围盒 `box`。

```el-signature
export @assign(mode: "copy") @readonly(fields: t) class RTreeEntry
```

### 示例：构造并读取 R-Tree 条目标识

```el
import { Vec3, Aabb3D } from "el:collections/spatial/"
import { RTreeEntry } from "el:collections/spatial/rtree.el"
let entry = RTreeEntry(1, Aabb3D(Vec3(0, 0, 0), Vec3(1, 1, 1)))
console.stdout.writeLine(entry.id)
```

## RTree3D {#api-a6f34794a08ac8f722f9}

源码：`src/stdlib/collections/spatial/rtree.el:100` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/spatial/rtree.el#L100)

三维动态 R-Tree 空间索引，支持增量插入、二次分裂（Quadratic Split）、删除重插与范围/点查询。

```el-signature
export @assign(mode: "shared") class RTree3D
```

**失败与异常**：当 `maxEntries < 4`、`minEntries < 2` 或 `minEntries * 2 > maxEntries` 时抛出 `RangeError`。

### 示例：插入包围盒并执行相交查询

```el
import { Vec3, Aabb3D, RTree3D } from "el:collections/spatial/"
let tree = RTree3D()
tree.insert(1, Aabb3D(Vec3(0, 0, 0), Vec3(1, 1, 1)))
tree.insert(2, Aabb3D(Vec3(5, 5, 5), Vec3(6, 6, 6)))
console.stdout.writeLine(tree.queryPoint(Vec3(0.5, 0.5, 0.5)).count)
```

## RTree3D.count {#api-fdf98e8fefaea17bdb15}

源码：`src/stdlib/collections/spatial/rtree.el:123` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/spatial/rtree.el#L123)

返回当前树中存储的条目总数。

```el-signature
get count(): NativeStorageSize
```

**返回类型**：[`NativeStorageSize`](../../../types.md#api-5cf6bd5ee78fdce6d0c6)

### 示例：查询 R-Tree 中的条目数量

```el
import { Vec3, Aabb3D, RTree3D } from "el:collections/spatial/"
let tree = RTree3D()
tree.insert(1, Aabb3D(Vec3(0, 0, 0), Vec3(1, 1, 1)))
console.stdout.writeLine(tree.count)
```

## RTree3D.bounds {#api-382a0943127fa386a70f}

源码：`src/stdlib/collections/spatial/rtree.el:133` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/spatial/rtree.el#L133)

返回根节点的整体包围盒；空树时返回 `nil`。

```el-signature
get bounds(): Aabb3D | nil_t
```

**返回类型**：[`Aabb3D`](../../geometry/aabb-3d.md#api-d56c3eb2cccec12ad88b) | [`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

### 示例：读取 R-Tree 的整体包围盒

```el
import { Vec3, Aabb3D, RTree3D } from "el:collections/spatial/"
let tree = RTree3D()
tree.insert(1, Aabb3D(Vec3(0, 0, 0), Vec3(1, 1, 1)))
console.stdout.writeLine(tree.bounds isnot nil_t)
```

## RTree3D.clear {#api-cfa2f41ae5c354cbed45}

源码：`src/stdlib/collections/spatial/rtree.el:148` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/spatial/rtree.el#L148)

清空整棵 R-Tree。

```el-signature
fn clear()
```

### 示例：清空 R-Tree 中全部条目

```el
import { Vec3, Aabb3D, RTree3D } from "el:collections/spatial/"
let tree = RTree3D()
tree.insert(1, Aabb3D(Vec3(0, 0, 0), Vec3(1, 1, 1)))
tree.clear()
console.stdout.writeLine(tree.count)
```

## RTree3D.insert {#api-2c5bb70c352746042f5a}

源码：`src/stdlib/collections/spatial/rtree.el:161` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/spatial/rtree.el#L161)

插入一条 `(id, box)` 记录；必要时执行二次分裂并逐层向上更新包围盒。

```el-signature
fn insert(id: Number, box: Aabb3D)
```

### 示例：向 R-Tree 插入包围盒条目

```el
import { Vec3, Aabb3D, RTree3D } from "el:collections/spatial/"
let tree = RTree3D()
tree.insert(1, Aabb3D(Vec3(0, 0, 0), Vec3(1, 1, 1)))
console.stdout.writeLine(tree.count)
```

## RTree3D.remove {#api-7df38c1d0dad30a3f4a3}

源码：`src/stdlib/collections/spatial/rtree.el:218` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/spatial/rtree.el#L218)

删除一条与 `(id, box)` 完全匹配的条目；若节点下溢则摘除并重新插入孤立条目以维持平衡。
找到并删除时返回 `t`，未找到返回 `f`。

```el-signature
fn remove(id: Number, box: Aabb3D): Bool
```

**返回类型**：[`Bool`](../../language/values.md#api-3f0af31783849ef30c6e)

### 示例：按标识和包围盒删除条目

```el
import { Vec3, Aabb3D, RTree3D } from "el:collections/spatial/"
let tree = RTree3D()
let box = Aabb3D(Vec3(0, 0, 0), Vec3(1, 1, 1))
tree.insert(1, box)
console.stdout.writeLine(tree.remove(1, box))
```

## RTree3D.queryBox {#api-fb1fca31462d7d0821bd}

源码：`src/stdlib/collections/spatial/rtree.el:275` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/spatial/rtree.el#L275)

返回所有与查询包围盒相交的条目 `id` 列表。

```el-signature
fn queryBox(box: Aabb3D): Number[]
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)[]

### 示例：查询与包围盒相交的条目

```el
import { Vec3, Aabb3D, RTree3D } from "el:collections/spatial/"
let tree = RTree3D()
tree.insert(1, Aabb3D(Vec3(0, 0, 0), Vec3(1, 1, 1)))
let hits = tree.queryBox(Aabb3D(Vec3(0.5, 0.5, 0.5), Vec3(2, 2, 2)))
console.stdout.writeLine(hits.count)
```

## RTree3D.queryPoint {#api-d6051dcab6b6dec8850d}

源码：`src/stdlib/collections/spatial/rtree.el:288` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/spatial/rtree.el#L288)

返回所有包含指定点的条目 `id` 列表。

```el-signature
fn queryPoint(point: Vec3): Number[]
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)[]

### 示例：查询包含指定点的条目

```el
import { Vec3, Aabb3D, RTree3D } from "el:collections/spatial/"
let tree = RTree3D()
tree.insert(1, Aabb3D(Vec3(0, 0, 0), Vec3(1, 1, 1)))
let hits = tree.queryPoint(Vec3(0.5, 0.5, 0.5))
console.stdout.writeLine(hits.count)
```
