# game/geometry-3d.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/game.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 成员总览

- [RotationPath.sample](#api-5620dbc0333c14593393)
- [RotationPath.angularVelocity](#api-2004bf43dc97c05006e7)
- [RotationPath.chordDeviation](#api-8e5c7d4ad8721a43c5a6)

## 三维几何 {#api-130e3be7c8786ad9286c}

源码：`src/stdlib/game/geometry-3d.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/geometry-3d.el#L1)

三维几何相关接口。

## Vec3 {#api-c2b766897515d547b014}

源码：`src/stdlib/game/geometry-3d.el:17` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/geometry-3d.el#L17)

三维有限坐标向量，支持向量运算。

```el-signature
export @assign(mode: "copy") class Vec3
```

**失败与异常**：坐标不是有限值时抛出错误。

### 示例：使用示例

```el
import { Vec3 } from "el:game/geometry-3d.el"
let vector = Vec3(1, 2, 3)
let squaredLength = vector.dot(vector)
```

## Rotation {#api-1aec5f9ef54dd1da4110}

源码：`src/stdlib/game/geometry-3d.el:62` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/geometry-3d.el#L62)

用非零四元数表示三维旋转。

```el-signature
export @assign(mode: "copy") class Rotation
```

**失败与异常**：输入不有限或四元数全为零时抛出错误。

### 示例：使用示例

```el
import { Rotation, Vec3 } from "el:game/geometry-3d.el"
let rotation = Rotation(0, 0, 0, 1)
let point = rotation.rotate(Vec3(1, 2, 3))
```

## RotationPath {#api-4b6360e8321ff5f3f885}

源码：`src/stdlib/game/geometry-3d.el:108` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/geometry-3d.el#L108)

由 Rotation.pathTo 创建。对同向半球的四元数代表作线性插值，采样时将其作为旋转解释。
旋转沿最短弧推进，参数不表示恒定角速度。半周旋转按四元数的首个非零分量确定方向。

```el-signature
export @assign(mode: "copy") class RotationPath
```

### 示例：建立两种朝向之间的旋转路径

```el
import { Rotation } from "el:game/geometry-3d.el"
let arc = Rotation(0, 0, 0, 1).pathTo(Rotation(0, 0, 1, 1))
```

## RotationPath.sample {#api-5620dbc0333c14593393}

源码：`src/stdlib/game/geometry-3d.el:146` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/geometry-3d.el#L146)

返回 t∈[0,1] 处的旋转，含两个精确端点。

```el-signature
fn sample(t: Number): Rotation
```

**返回类型**：[`Rotation`](geometry-3d.md#api-1aec5f9ef54dd1da4110)

### 示例：在路径中点取样

```el
import { Rotation } from "el:game/geometry-3d.el"
let arc = Rotation(0, 0, 0, 1).pathTo(Rotation(0, 0, 1, 1))
let middle = arc.sample(1 / 2)
```

## RotationPath.angularVelocity {#api-2004bf43dc97c05006e7}

源码：`src/stdlib/game/geometry-3d.el:160` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/geometry-3d.el#L160)

返回 t∈[0,1] 处的世界空间角速度，以归一化时间计。

```el-signature
fn angularVelocity(t: Number): Vec3
```

**返回类型**：[`Vec3`](geometry-3d.md#api-c2b766897515d547b014)

### 示例：求中点的世界空间角速度

```el
import { Rotation } from "el:game/geometry-3d.el"
let arc = Rotation(0, 0, 0, 1).pathTo(Rotation(0, 0, 1, 1))
let angular = arc.angularVelocity(1 / 2)
```

## RotationPath.chordDeviation {#api-8e5c7d4ad8721a43c5a6}

源码：`src/stdlib/game/geometry-3d.el:181` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/geometry-3d.el#L181)

对任意长度为 horizon 的子区间，返回半径不超过 radiusBound 的局部点与其端点弦线性插值的最大距离上界。

```el-signature
fn chordDeviation(horizon: Number, radiusBound: Number): Number
```

**返回类型**：[`Number`](../number/number.md#api-3cc24d3ef702e8652fb4)

### 示例：为半段旋转估计半径为 2 的局部点的弦偏差

```el
import { Rotation } from "el:game/geometry-3d.el"
let arc = Rotation(0, 0, 0, 1).pathTo(Rotation(0, 0, 1, 1))
let deviation = arc.chordDeviation(1 / 2, 2)
```

## Pose {#api-eb5bcee154da09e0a13a}

源码：`src/stdlib/game/geometry-3d.el:196` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/geometry-3d.el#L196)

表示位置和方向，可变换局部点。

```el-signature
export @assign(mode: "copy") class Pose
```

### 示例：使用示例

```el
import { Pose, Vec3 } from "el:game/geometry-3d.el"
let pose = Pose(Vec3(1, 0, 0))
let worldPoint = pose.transform(Vec3(2, 0, 0))
```

## Ray {#api-e4b1fff82bc09b6b9e5d}

源码：`src/stdlib/game/geometry-3d.el:219` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/geometry-3d.el#L219)

保存射线的原点和非零方向；方向不自动归一化。

```el-signature
export @assign(mode: "copy") class Ray
```

**失败与异常**：方向为零向量时抛出错误。

### 示例：使用示例

```el
import { Ray, Vec3 } from "el:game/geometry-3d.el"
let ray = Ray(Vec3(0, 0, 0), Vec3(0, 0, 1))
```
