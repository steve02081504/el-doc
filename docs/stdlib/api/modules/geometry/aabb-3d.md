# geometry/aabb-3d.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/geometry.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 成员总览

- [Aabb3D.fromPoint](#api-9f703af364295f371a84)
- [Aabb3D.center](#api-43253067f2efa7ddeb90)
- [Aabb3D.extent](#api-9098cf49ddb4957039ec)
- [Aabb3D.maxExtent](#api-af3aec73520ac619b27c)
- [Aabb3D.surfaceArea](#api-202f623b33f812beffda)
- [Aabb3D.volume](#api-54b9a21431235805e0e5)
- [Aabb3D.includePoint](#api-a6287dbd88670f90c594)
- [Aabb3D.union](#api-b6ca001f3ea49041883a)
- [Aabb3D.containsPoint](#api-f703247bb01451108c93)
- [Aabb3D.intersects](#api-205151e5f525963badae)
- [Aabb3D.squaredDistanceToPoint](#api-4c95c96c80b78fdc4aa3)
- [Aabb3D.rayHitDistance](#api-8d10769fb2cb6618c923)

## 三维轴对齐包围盒 {#api-623dfc3869785de1b160}

源码：`src/stdlib/geometry/aabb-3d.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/geometry/aabb-3d.el#L1)



## Aabb3D {#api-d56c3eb2cccec12ad88b}

源码：`src/stdlib/geometry/aabb-3d.el:22` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/geometry/aabb-3d.el#L22)

三维轴对齐包围盒，要求每个坐标轴上 `min <= max`。

```el-signature
export @assign(mode: "copy") @readonly(fields: t) class Aabb3D
```

**失败与异常**：任一坐标轴满足 `min > max` 时抛出 `RangeError`。

### 示例：合并两个包围盒并计算体积

```el
import { Vec3, Aabb3D } from "el:geometry/"
let a = Aabb3D(Vec3(0, 0, 0), Vec3(1, 1, 1))
let b = Aabb3D(Vec3(1, 0, 0), Vec3(2, 1, 1))
console.stdout.writeLine(a.union(b).volume())
```

## Aabb3D.fromPoint {#api-9f703af364295f371a84}

源码：`src/stdlib/geometry/aabb-3d.el:42` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/geometry/aabb-3d.el#L42)

构造仅包含单个点的零跨度包围盒。

```el-signature
static fn fromPoint(point: Vec3): Aabb3D
```

**返回类型**：[`Aabb3D`](aabb-3d.md#api-d56c3eb2cccec12ad88b)

### 示例：从单点构造包围盒

```el
import { Aabb3D } from "el:geometry/aabb-3d.el"
import { Vec3 } from "el:geometry/vector-3d.el"
let box = Aabb3D.fromPoint(Vec3(1, 2, 3))
console.stdout.writeLine(box.volume())
```

## Aabb3D.center {#api-43253067f2efa7ddeb90}

源码：`src/stdlib/geometry/aabb-3d.el:59` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/geometry/aabb-3d.el#L59)

返回包围盒的几何中心点。

```el-signature
fn center(): Vec3
```

**返回类型**：[`Vec3`](vector-3d.md#api-eeac39eabda6a59469ff)

### 示例：计算包围盒中心点

```el
import { Aabb3D } from "el:geometry/aabb-3d.el"
import { Vec3 } from "el:geometry/vector-3d.el"
let box = Aabb3D(Vec3(0, 0, 0), Vec3(2, 4, 6))
let mid = box.center()
```

## Aabb3D.extent {#api-9098cf49ddb4957039ec}

源码：`src/stdlib/geometry/aabb-3d.el:72` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/geometry/aabb-3d.el#L72)

返回包围盒沿三个坐标轴的跨度向量。

```el-signature
fn extent(): Vec3
```

**返回类型**：[`Vec3`](vector-3d.md#api-eeac39eabda6a59469ff)

### 示例：计算包围盒三轴跨度

```el
import { Aabb3D } from "el:geometry/aabb-3d.el"
import { Vec3 } from "el:geometry/vector-3d.el"
let box = Aabb3D(Vec3(1, 2, 3), Vec3(4, 6, 9))
let size = box.extent()
```

## Aabb3D.maxExtent {#api-af3aec73520ac619b27c}

源码：`src/stdlib/geometry/aabb-3d.el:85` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/geometry/aabb-3d.el#L85)

返回包围盒在三个坐标轴上的最大跨度。

```el-signature
fn maxExtent(): Number
```

**返回类型**：[`Number`](../number/number.md#api-3cc24d3ef702e8652fb4)

### 示例：获取包围盒最大跨度

```el
import { Aabb3D } from "el:geometry/aabb-3d.el"
import { Vec3 } from "el:geometry/vector-3d.el"
let box = Aabb3D(Vec3(0, 0, 0), Vec3(2, 5, 3))
console.stdout.writeLine(box.maxExtent())
```

## Aabb3D.surfaceArea {#api-202f623b33f812beffda}

源码：`src/stdlib/geometry/aabb-3d.el:100` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/geometry/aabb-3d.el#L100)

返回包围盒的表面积。

```el-signature
fn surfaceArea(): Number
```

**返回类型**：[`Number`](../number/number.md#api-3cc24d3ef702e8652fb4)

### 示例：计算包围盒表面积

```el
import { Aabb3D } from "el:geometry/aabb-3d.el"
import { Vec3 } from "el:geometry/vector-3d.el"
let box = Aabb3D(Vec3(0, 0, 0), Vec3(1, 2, 3))
console.stdout.writeLine(box.surfaceArea())
```

## Aabb3D.volume {#api-54b9a21431235805e0e5}

源码：`src/stdlib/geometry/aabb-3d.el:114` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/geometry/aabb-3d.el#L114)

返回包围盒的体积。

```el-signature
fn volume(): Number
```

**返回类型**：[`Number`](../number/number.md#api-3cc24d3ef702e8652fb4)

### 示例：计算包围盒体积

```el
import { Aabb3D } from "el:geometry/aabb-3d.el"
import { Vec3 } from "el:geometry/vector-3d.el"
let box = Aabb3D(Vec3(0, 0, 0), Vec3(2, 3, 4))
console.stdout.writeLine(box.volume())
```

## Aabb3D.includePoint {#api-a6287dbd88670f90c594}

源码：`src/stdlib/geometry/aabb-3d.el:128` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/geometry/aabb-3d.el#L128)

返回同时包含当前包围盒与 `point` 的最小包围盒。

```el-signature
fn includePoint(point: Vec3): Aabb3D
```

**返回类型**：[`Aabb3D`](aabb-3d.md#api-d56c3eb2cccec12ad88b)

### 示例：扩展包围盒以包含新点

```el
import { Aabb3D } from "el:geometry/aabb-3d.el"
import { Vec3 } from "el:geometry/vector-3d.el"
let box = Aabb3D(Vec3(0, 0, 0), Vec3(1, 1, 1))
let grown = box.includePoint(Vec3(3, 1, 2))
```

## Aabb3D.union {#api-b6ca001f3ea49041883a}

源码：`src/stdlib/geometry/aabb-3d.el:142` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/geometry/aabb-3d.el#L142)

返回同时包含当前包围盒与 `other` 的最小包围盒。

```el-signature
fn union(other: Aabb3D): Aabb3D
```

**返回类型**：[`Aabb3D`](aabb-3d.md#api-d56c3eb2cccec12ad88b)

### 示例：合并两个包围盒

```el
import { Aabb3D } from "el:geometry/aabb-3d.el"
import { Vec3 } from "el:geometry/vector-3d.el"
let left = Aabb3D(Vec3(0, 0, 0), Vec3(1, 1, 1))
let right = Aabb3D(Vec3(1, 0, 0), Vec3(2, 2, 1))
let merged = left.union(right)
```

## Aabb3D.containsPoint {#api-f703247bb01451108c93}

源码：`src/stdlib/geometry/aabb-3d.el:155` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/geometry/aabb-3d.el#L155)

判断点是否位于闭包围盒内（含边界）。

```el-signature
fn containsPoint(point: Vec3): Bool
```

**返回类型**：[`Bool`](../language/values.md#api-3f0af31783849ef30c6e)

### 示例：判断点是否在包围盒内

```el
import { Aabb3D } from "el:geometry/aabb-3d.el"
import { Vec3 } from "el:geometry/vector-3d.el"
let box = Aabb3D(Vec3(0, 0, 0), Vec3(2, 2, 2))
console.stdout.writeLine(box.containsPoint(Vec3(1, 2, 0)))
```

## Aabb3D.intersects {#api-205151e5f525963badae}

源码：`src/stdlib/geometry/aabb-3d.el:171` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/geometry/aabb-3d.el#L171)

判断两个闭包围盒是否相交（含边界接触）。

```el-signature
fn intersects(other: Aabb3D): Bool
```

**返回类型**：[`Bool`](../language/values.md#api-3f0af31783849ef30c6e)

### 示例：判断两个包围盒是否相交

```el
import { Aabb3D } from "el:geometry/aabb-3d.el"
import { Vec3 } from "el:geometry/vector-3d.el"
let a = Aabb3D(Vec3(0, 0, 0), Vec3(2, 2, 2))
let b = Aabb3D(Vec3(1, 1, 1), Vec3(3, 3, 3))
console.stdout.writeLine(a.intersects(b))
```

## Aabb3D.squaredDistanceToPoint {#api-4c95c96c80b78fdc4aa3}

源码：`src/stdlib/geometry/aabb-3d.el:186` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/geometry/aabb-3d.el#L186)

计算点到闭包围盒的最小欧氏距离平方；点在盒内时返回 0。

```el-signature
fn squaredDistanceToPoint(point: Vec3): Number
```

**返回类型**：[`Number`](../number/number.md#api-3cc24d3ef702e8652fb4)

### 示例：计算点到包围盒的平方距离

```el
import { Aabb3D } from "el:geometry/aabb-3d.el"
import { Vec3 } from "el:geometry/vector-3d.el"
let box = Aabb3D(Vec3(0, 0, 0), Vec3(1, 1, 1))
console.stdout.writeLine(box.squaredDistanceToPoint(Vec3(4, 1, 1)))
```

## Aabb3D.rayHitDistance {#api-8d10769fb2cb6618c923}

源码：`src/stdlib/geometry/aabb-3d.el:203` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/geometry/aabb-3d.el#L203)

使用 Slab 方法计算射线与包围盒的最近非负命中参数；未命中返回 `nil`。
`maxDistance` 为 `nil` 时不设距离上限；射线起点位于包围盒内时返回 `0`。

```el-signature
fn rayHitDistance(origin: Vec3, direction: Vec3, maxDistance: Number | nil_t = nil): Number | nil_t
```

**返回类型**：[`Number`](../number/number.md#api-3cc24d3ef702e8652fb4) | [`nil_t`](../language/values.md#api-86357ad50ef0535f6333)

### 示例：计算射线命中包围盒的距离

```el
import { Aabb3D } from "el:geometry/aabb-3d.el"
import { Vec3 } from "el:geometry/vector-3d.el"
let box = Aabb3D(Vec3(2, -1, -1), Vec3(4, 1, 1))
let hit = box.rayHitDistance(Vec3(0, 0, 0), Vec3(1, 0, 0))
```
