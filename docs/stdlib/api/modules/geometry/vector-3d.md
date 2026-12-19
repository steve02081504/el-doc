# geometry/vector-3d.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/geometry.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 三维有限向量 {#api-65b3929af25feebbfcdd}

源码：`src/stdlib/geometry/vector-3d.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/geometry/vector-3d.el#L1)



## Axis3D {#api-d26768e031ddbdeb3996}

源码：`src/stdlib/geometry/vector-3d.el:22` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/geometry/vector-3d.el#L22)

三维笛卡尔坐标轴枚举。

```el-signature
export enum Axis3D
```

### 示例：按坐标轴读取三维向量分量

```el
import { Axis3D, Vec3 } from "el:geometry/vector-3d.el"
let v = Vec3(3, 4, 5)
let y = v.component(Axis3D.Y)
```

## Vec3 {#api-eeac39eabda6a59469ff}

源码：`src/stdlib/geometry/vector-3d.el:33` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/geometry/vector-3d.el#L33)

三维有限坐标向量，支持向量运算。

```el-signature
export @assign(mode: "copy") class Vec3
```

**失败与异常**：坐标不是有限值时抛出错误。

### 示例：使用示例

```el
import { Vec3 } from "el:geometry/"
let vector = Vec3(1, 2, 3)
let squaredLength = vector.dot(vector)
```
