# collections/spatial/grid.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/collections.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 成员总览

- [SpatialGrid3D.visitWithin](#api-dceb2342b45a24bd506f)
- [SpatialGrid3D.visitPairs](#api-b9c04e2ed4206df5df5e)

## 三维邻居查询与邻居列表 {#api-117e9a7d071031fef37a}

源码：`src/stdlib/collections/spatial/grid.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/spatial/grid.el#L1)



## SpatialNeighbor {#api-f74cd22e9a555e7775c9}

源码：`src/stdlib/collections/spatial/grid.el:15` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/spatial/grid.el#L15)

邻居列表中的点对，记录两个原位置编号及其欧氏距离的平方。

```el-signature
export @assign(mode: "copy") @readonly(fields: t) class SpatialNeighbor
```

### 示例：记录两点的平方距离

```el
import { SpatialNeighbor } from "el:collections/spatial/"
let pair = SpatialNeighbor(0, 1, 9)
console.stdout.writeLine(pair.squaredDistance)
```

## SpatialGrid3D {#api-effb6b65165c5f4df60a}

源码：`src/stdlib/collections/spatial/grid.el:38` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/spatial/grid.el#L38)

保留静态位置快照，查询结果以原位置编号标识；更新位置后重新建格。

```el-signature
export @assign(mode: "shared") class SpatialGrid3D
```

### 示例：找出沿一条直线间隔为一的相邻点

```el
import { Vec3, SpatialGrid3D } from "el:collections/spatial/"
let positions: Vec3[] = @[Vec3(0, 0, 0), Vec3(1, 0, 0), Vec3(2, 0, 0)]
let grid = SpatialGrid3D(positions, 1)
console.stdout.writeLine(grid.pairs(1).count)
```

## SpatialGrid3D.visitWithin {#api-dceb2342b45a24bd506f}

源码：`src/stdlib/collections/spatial/grid.el:102` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/spatial/grid.el#L102)

闭球查询，按编号和平方距离访问匹配位置。返回顺序不构成合同。

```el-signature
fn visitWithin(center: Vec3, radius: Number, visit: fn(Number, Number): nil_t)
```

### 示例：报告距离恰好为一的点

```el
import { Vec3, SpatialGrid3D } from "el:collections/spatial/"
let grid = SpatialGrid3D(@[Vec3(1, 0, 0), Vec3(2, 0, 0)], 1)
grid.visitWithin(Vec3(0, 0, 0), 1, (index: Number, squared: Number): nil_t => {
	console.stdout.writeLine(index, ": ", squared)
	return nil
})
```

## SpatialGrid3D.visitPairs {#api-b9c04e2ed4206df5df5e}

源码：`src/stdlib/collections/spatial/grid.el:118` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/spatial/grid.el#L118)

每对距离不超过半径的位置只访问一次，首编号小于次编号。

```el-signature
fn visitPairs(radius: Number, visit: fn(SpatialNeighbor): nil_t)
```

### 示例：逐对访问相邻点，不物化列表

```el
import { Vec3, SpatialGrid3D, SpatialNeighbor } from "el:collections/spatial/"
let grid = SpatialGrid3D(@[Vec3(0, 0, 0), Vec3(1, 0, 0)], 1)
grid.visitPairs(1, (pair: SpatialNeighbor): nil_t => {
	console.stdout.writeLine(pair.first, ": ", pair.second)
	return nil
})
```

## neighborList3D {#api-0f3ab804c7d12a23a5d8}

源码：`src/stdlib/collections/spatial/grid.el:145` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/spatial/grid.el#L145)

临时邻居列表；多个查询可改用同一 SpatialGrid3D，避免重复构建。

```el-signature
@bounded(sizes: {m: positions.count}, time: O(m^2), memory: O(m^2))
export fn neighborList3D(borrow positions: Vec3[], radius: Number): SpatialNeighbor[]
```

**返回类型**：[`SpatialNeighbor`](grid.md#api-f74cd22e9a555e7775c9)[]

**复杂度预算（声明值，未验证）**：时间 `O(m^2)`；空间 `O(m^2)`

规模：`m = positions.count`

### 示例：用零半径找重合位置

```el
import { Vec3, neighborList3D } from "el:collections/spatial/"
let origin = Vec3(0, 0, 0)
let pairs = neighborList3D(@[origin, origin, Vec3(1, 0, 0)], 0)
console.stdout.writeLine(pairs.count)
```
