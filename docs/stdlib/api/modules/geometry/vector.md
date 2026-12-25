# geometry/vector.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/geometry.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 固定维度有限空间向量 {#api-fea71038365770e96987}

源码：`src/stdlib/geometry/vector.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/geometry/vector.el#L1)



## Axis3D {#api-16e8b113e70f36134082}

源码：`src/stdlib/geometry/vector.el:21` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/geometry/vector.el#L21)

三维笛卡尔坐标轴枚举。

```el-signature
export enum Axis3D
```

### 示例：按坐标轴读取三维向量分量

```el
import { Axis3D, Vec3 } from "el:geometry/vector.el"
let v = Vec3(3, 4, 5)
let y = v.component(Axis3D.Y)
```

## Vec {#api-1c8bad553693120a74a1}

源码：`src/stdlib/geometry/vector.el:52` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/geometry/vector.el#L52)

固定维度的有限空间向量类型工厂，支持自定义元素类型、任意非负整数维度及向量运算。

```el-signature
export fn Vec<element: type = Number, dimensions: Digital = 2>: type
```

**返回类型**：[`type`](../../../../reference/language/types.md)

**失败与异常**：维度无效或数值坐标不是有限值时抛出错误。

### 示例：使用示例

```el
import { Vec, Vec3 } from "el:geometry/"
let vector = Vec3(1, 2, 3)
let squaredLength = vector.dot(vector)
```

## Vec2 {#api-ebb869ad3c8ed19949dd}

源码：`src/stdlib/geometry/vector.el:245` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/geometry/vector.el#L245)

二维有限坐标向量。

```el-signature
export let Vec2: type
```

**类型**：[`type`](../../../../reference/language/types.md)

### 示例：创建沿第一轴的单位向量

```el
import { Vec2 } from "el:geometry/"
let direction = Vec2(1, 0)
```

## Vec3 {#api-756b4edad6c182608a9a}

源码：`src/stdlib/geometry/vector.el:253` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/geometry/vector.el#L253)

三维有限坐标向量。

```el-signature
export let Vec3: type
```

**类型**：[`type`](../../../../reference/language/types.md)

### 示例：创建沿第一轴的单位向量

```el
import { Vec3 } from "el:geometry/"
let direction = Vec3(1, 0, 0)
```

## Vec4 {#api-f1b19a24c88a6eba5edf}

源码：`src/stdlib/geometry/vector.el:261` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/geometry/vector.el#L261)

四维有限坐标向量。

```el-signature
export let Vec4: type
```

**类型**：[`type`](../../../../reference/language/types.md)

### 示例：创建沿第一轴的单位向量

```el
import { Vec4 } from "el:geometry/"
let direction = Vec4(1, 0, 0, 0)
```
