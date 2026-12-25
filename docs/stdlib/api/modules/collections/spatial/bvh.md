# collections/spatial/bvh.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/collections.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 成员总览

- [Bvh3D.count](#api-80a3cdfb4339262aa612)
- [Bvh3D.bounds](#api-53922cc8c95264c6ab14)
- [Bvh3D.queryBox](#api-fcb94cbf512fd0a8727b)
- [Bvh3D.queryPoint](#api-80d22f4f22153b5d01ce)
- [Bvh3D.raycast](#api-53190057dc5717e61216)
- [Bvh3D.nearest](#api-372ddf8e96cf39d68dc1)

## 三维层次包围盒（BVH） {#api-19bab85ebd05b007fd36}

源码：`src/stdlib/collections/spatial/bvh.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/spatial/bvh.el#L1)



## BvhRayHit {#api-b8428bde40f88335986a}

源码：`src/stdlib/collections/spatial/bvh.el:53` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/spatial/bvh.el#L53)

BVH 射线检测命中结果，记录命中的原始包围盒索引及射线参数距离。

```el-signature
export @assign(mode: "copy") class BvhRayHit
```

### 示例：构造并读取射线命中结果

```el
import { BvhRayHit } from "el:collections/spatial/bvh.el"
let hit = BvhRayHit(0, 2.5)
console.stdout.writeLine(hit.distance)
```

## Bvh3D {#api-f604e3a2a6cd9bc6920c}

源码：`src/stdlib/collections/spatial/bvh.el:134` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/spatial/bvh.el#L134)

静态三维层次包围盒（BVH），使用分桶表面积启发式（SAH）自顶向下构建，
支持范围查询、点查询、近节点优先剪枝的射线求交及最近图元查询。

```el-signature
export @assign(mode: "shared") class Bvh3D
```

### 示例：构建 BVH 并执行射线求交

```el
import { Vec3, Aabb3D, Bvh3D } from "el:collections/spatial/"
let boxes: Aabb3D[] = @[
	Aabb3D(Vec3(0, 0, 0), Vec3(1, 1, 1)),
	Aabb3D(Vec3(3, 0, 0), Vec3(4, 1, 1))
]
let bvh = Bvh3D(boxes)
let hit = bvh.raycast(Vec3(-2, 0.5, 0.5), Vec3(1, 0, 0))
```

## Bvh3D.count {#api-80a3cdfb4339262aa612}

源码：`src/stdlib/collections/spatial/bvh.el:295` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/spatial/bvh.el#L295)

返回索引中包含的图元数量。

```el-signature
get count(): Number
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)

### 示例：查询 BVH 中的图元数量

```el
import { Vec3, Aabb3D, Bvh3D } from "el:collections/spatial/"
let boxes: Aabb3D[] = @[Aabb3D(Vec3(0, 0, 0), Vec3(1, 1, 1))]
let bvh = Bvh3D(boxes)
console.stdout.writeLine(bvh.count)
```

## Bvh3D.bounds {#api-53922cc8c95264c6ab14}

源码：`src/stdlib/collections/spatial/bvh.el:305` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/spatial/bvh.el#L305)

返回根节点的整体包围盒；空树时返回 `nil`。

```el-signature
get bounds(): Aabb3D | nil_t
```

**返回类型**：[`Aabb3D`](../../geometry/aabb-3d.md#api-d56c3eb2cccec12ad88b) | [`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

### 示例：获取 BVH 根节点包围盒

```el
import { Vec3, Aabb3D, Bvh3D } from "el:collections/spatial/"
let boxes: Aabb3D[] = @[Aabb3D(Vec3(0, 0, 0), Vec3(1, 1, 1))]
let bvh = Bvh3D(boxes)
console.stdout.writeLine(bvh.bounds isnot nil_t)
```

## Bvh3D.queryBox {#api-fcb94cbf512fd0a8727b}

源码：`src/stdlib/collections/spatial/bvh.el:319` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/spatial/bvh.el#L319)

返回所有与查询包围盒相交的原始图元索引列表。

```el-signature
fn queryBox(box: Aabb3D): Number[]
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)[]

### 示例：查询与包围盒相交的图元

```el
import { Vec3, Aabb3D, Bvh3D } from "el:collections/spatial/"
let boxes: Aabb3D[] = @[Aabb3D(Vec3(0, 0, 0), Vec3(1, 1, 1)), Aabb3D(Vec3(3, 0, 0), Vec3(4, 1, 1))]
let bvh = Bvh3D(boxes)
let hits = bvh.queryBox(Aabb3D(Vec3(0.5, 0.5, 0.5), Vec3(2, 2, 2)))
console.stdout.writeLine(hits.count)
```

## Bvh3D.queryPoint {#api-80d22f4f22153b5d01ce}

源码：`src/stdlib/collections/spatial/bvh.el:332` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/spatial/bvh.el#L332)

返回所有包含指定点的原始图元索引列表。

```el-signature
fn queryPoint(point: Vec3): Number[]
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)[]

### 示例：查询包含指定点的图元

```el
import { Vec3, Aabb3D, Bvh3D } from "el:collections/spatial/"
let boxes: Aabb3D[] = @[Aabb3D(Vec3(0, 0, 0), Vec3(1, 1, 1))]
let bvh = Bvh3D(boxes)
let hits = bvh.queryPoint(Vec3(0.5, 0.5, 0.5))
console.stdout.writeLine(hits.count)
```

## Bvh3D.raycast {#api-53190057dc5717e61216}

源码：`src/stdlib/collections/spatial/bvh.el:346` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/spatial/bvh.el#L346)

沿射线按近节点优先剪枝遍历，返回最近命中包围盒的原始索引与距离；未命中返回 `nil`。
`maxDistance` 为 `nil` 时不设距离上限，仅要求命中参数非负。

```el-signature
fn raycast(origin: Vec3, direction: Vec3, maxDistance: (Number where { it.finite() & it >= 0 }) | nil_t = nil): BvhRayHit | nil_t
```

**返回类型**：[`BvhRayHit`](bvh.md#api-b8428bde40f88335986a) | [`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

### 示例：沿射线查找最近命中的图元

```el
import { Vec3, Aabb3D, Bvh3D } from "el:collections/spatial/"
let boxes: Aabb3D[] = @[Aabb3D(Vec3(0, 0, 0), Vec3(1, 1, 1))]
let bvh = Bvh3D(boxes)
let hit = bvh.raycast(Vec3(-2, 0.5, 0.5), Vec3(1, 0, 0))
console.stdout.writeLine(hit isnot nil_t)
```

## Bvh3D.nearest {#api-372ddf8e96cf39d68dc1}

源码：`src/stdlib/collections/spatial/bvh.el:396` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/spatial/bvh.el#L396)

按包围盒最小平方距离剪枝查找距离 `point` 最近的原始图元索引；空树时返回 `nil`。

```el-signature
fn nearest(point: Vec3): Number | nil_t
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4) | [`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

### 示例：查找距离目标点最近的图元索引

```el
import { Vec3, Aabb3D, Bvh3D } from "el:collections/spatial/"
let boxes: Aabb3D[] = @[Aabb3D(Vec3(0, 0, 0), Vec3(1, 1, 1)), Aabb3D(Vec3(5, 0, 0), Vec3(6, 1, 1))]
let bvh = Bvh3D(boxes)
let index = bvh.nearest(Vec3(0.2, 0.2, 0.2))
console.stdout.writeLine(index isnot nil_t)
```
