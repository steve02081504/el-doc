# game/deformable-tetra-containment.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/game.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 成员总览

- [DeformableVolumeContainment.complete](#api-24a468c5e99ae6236da7)
- [DeformableVolumeContainment.adjacentConsistent](#api-46bf6e98e120abc4ca80)

## 变形后的四面体体积包含查询 {#api-221fc4950cf51a3f934c}

源码：`src/stdlib/game/deformable-tetra-containment.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/deformable-tetra-containment.el#L1)

为变形网格定位包含给定点的四面体。

## DeformableVolumeContainment {#api-32cb0e6962dd82ef6257}

源码：`src/stdlib/game/deformable-tetra-containment.el:96` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/deformable-tetra-containment.el#L96)

查询保持静止姿态定向的非退化四面体的闭集并集，包含重合的共享面。

```el-signature
export @assign(mode: "shared") class DeformableVolumeContainment
```

### 示例：查询一个静止四面体内的点

```el
import { Vec3 } from "el:game/geometry-3d.el"
import { DeformableVolumeContainment } from "el:game/deformable-tetra-containment.el"
let vertices: Vec3[] = @[Vec3(0, 0, 0), Vec3(1, 0, 0), Vec3(0, 1, 0), Vec3(0, 0, 1)]
let containment = DeformableVolumeContainment(vertices, vertices, @[0, 1, 2, 3])
let inside = containment.contains(Vec3(1 / 4, 1 / 4, 1 / 4))
```

## DeformableVolumeContainment.complete {#api-24a468c5e99ae6236da7}

源码：`src/stdlib/game/deformable-tetra-containment.el:152` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/deformable-tetra-containment.el#L152)

所有输入单元都保留了静止姿态的定向和非零体积时为真。

```el-signature
get complete(): Bool
```

**返回类型**：[`Bool`](../language/values.md#api-3f0af31783849ef30c6e)

### 示例：检查输入四面体是否全部保留

```el
import { Vec3 } from "el:game/geometry-3d.el"
import { DeformableVolumeContainment } from "el:game/deformable-tetra-containment.el"
let vertices: Vec3[] = @[Vec3(0, 0, 0), Vec3(1, 0, 0), Vec3(0, 1, 0), Vec3(0, 0, 1)]
let containment = DeformableVolumeContainment(vertices, vertices, @[0, 1, 2, 3])
let retained = containment.complete
```

## DeformableVolumeContainment.adjacentConsistent {#api-46bf6e98e120abc4ca80}

源码：`src/stdlib/game/deformable-tetra-containment.el:165` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/deformable-tetra-containment.el#L165)

每个索引三角面最多关联两个输入单元。两个相邻单元的对顶点在静止和当前姿态下都必须严格分处面两侧。
此检查只约束共享面的局部几何关系，任意单元之间的重叠和自交需要另行检查。

```el-signature
get adjacentConsistent(): Bool
```

**返回类型**：[`Bool`](../language/values.md#api-3f0af31783849ef30c6e)

### 示例：读取索引的共享面一致性

```el
import { Vec3 } from "el:game/geometry-3d.el"
import { DeformableVolumeContainment } from "el:game/deformable-tetra-containment.el"
let vertices: Vec3[] = @[Vec3(0, 0, 0), Vec3(1, 0, 0), Vec3(0, 1, 0), Vec3(0, 0, 1)]
let containment = DeformableVolumeContainment(vertices, vertices, @[0, 1, 2, 3])
let consistent = containment.adjacentConsistent
```
