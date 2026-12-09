# game/deformable-bounds.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/game.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 成员总览

- [DeformableBoundsHierarchy.candidates](#api-071d22bebef06187258c)

## 可变形表面的 CPU 包围盒索引 {#api-c6fc53096603e994ced4}

源码：`src/stdlib/game/deformable-bounds.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/deformable-bounds.el#L1)

用三角面当前和上一时刻的位置建立接触候选范围。

## SurfaceBounds {#api-3a3ab55fba6dd056be26}

源码：`src/stdlib/game/deformable-bounds.el:26` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/deformable-bounds.el#L26)

用各轴最小坐标和最大坐标表示轴对齐包围盒。调用方应确保每轴的最小值不大于最大值。

```el-signature
export @assign(mode: "copy") class SurfaceBounds
```

### 示例：给单位立方体建立包围盒

```el
import { SurfaceBounds } from "el:game/deformable-bounds.el"
import { Vec3 } from "el:game/geometry-3d.el"
let bounds = SurfaceBounds(Vec3(0, 0, 0), Vec3(1, 1, 1))
```

## deformableFaceBounds {#api-f53d51330592d4309cbf}

源码：`src/stdlib/game/deformable-bounds.el:80` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/deformable-bounds.el#L80)

覆盖三个顶点分别在两个端点间线性变化时的整个三角面。

```el-signature
export fn deformableFaceBounds(first: Vec3, second: Vec3, third: Vec3, previousFirst: Vec3, previousSecond: Vec3, previousThird: Vec3): SurfaceBounds
```

**返回类型**：[`SurfaceBounds`](deformable-bounds.md#api-3a3ab55fba6dd056be26)

### 示例：计算平移三角面的扫掠边界

```el
import { Vec3 } from "el:game/geometry-3d.el"
import { deformableFaceBounds } from "el:game/deformable-bounds.el"
let bounds = deformableFaceBounds(Vec3(0, 0, 1), Vec3(1, 0, 1), Vec3(0, 1, 1), Vec3(0, 0, 0), Vec3(1, 0, 0), Vec3(0, 1, 0))
```

## deformablePointBounds {#api-b3ccdaa400b5c14d4d4e}

源码：`src/stdlib/game/deformable-bounds.el:96` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/deformable-bounds.el#L96)

按接触厚度扩张点在线性运动两端的包围盒。

```el-signature
export fn deformablePointBounds(point: Vec3, previousPoint: Vec3, thickness: Number): SurfaceBounds
```

**返回类型**：[`SurfaceBounds`](deformable-bounds.md#api-3a3ab55fba6dd056be26)

### 示例：给移动点加上接触厚度

```el
import { Vec3 } from "el:game/geometry-3d.el"
import { deformablePointBounds } from "el:game/deformable-bounds.el"
let bounds = deformablePointBounds(Vec3(1, 0, 0), Vec3(0, 0, 0), 1 / 10)
```

## DeformableBoundsHierarchy {#api-f64dd1950884bec9d1df}

源码：`src/stdlib/game/deformable-bounds.el:176` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/deformable-bounds.el#L176)

输入包围盒的快照，用于重复查询同一批面。

```el-signature
export @assign(mode: "shared") class DeformableBoundsHierarchy
```

### 示例：为一个边界建立索引

```el
import { Vec3 } from "el:game/geometry-3d.el"
import { SurfaceBounds, DeformableBoundsHierarchy } from "el:game/deformable-bounds.el"
let bounds = SurfaceBounds(Vec3(0, 0, 0), Vec3(1, 1, 1))
let hierarchy = DeformableBoundsHierarchy(@[bounds])
```

## DeformableBoundsHierarchy.candidates {#api-071d22bebef06187258c}

源码：`src/stdlib/game/deformable-bounds.el:204` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/deformable-bounds.el#L204)

返回重叠叶子的输入下标，按确定的树遍历顺序排列。

```el-signature
fn candidates(query: SurfaceBounds): Number[]
```

**返回类型**：[`Number`](../number/number.md#api-3cc24d3ef702e8652fb4)[]

### 示例：找出与给定边界重叠的叶

```el
import { Vec3 } from "el:game/geometry-3d.el"
import { SurfaceBounds, DeformableBoundsHierarchy } from "el:game/deformable-bounds.el"
let bounds = SurfaceBounds(Vec3(0, 0, 0), Vec3(1, 1, 1))
let hierarchy = DeformableBoundsHierarchy(@[bounds])
let matches = hierarchy.candidates(bounds)
```
