# geometry/point.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/geometry.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 固定维度仿射空间点 {#api-4a6b49945fb27f9a96c7}

源码：`src/stdlib/geometry/point.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/geometry/point.el#L1)

与 `Vec` 严格区分位置与位移：`Point - Point` 得到 `Vec`，`Point ± Vec` 得到 `Point`。

## Point {#api-f3aab37d03130bc4578b}

源码：`src/stdlib/geometry/point.el:13` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/geometry/point.el#L13)

固定维度的有限仿射空间点类型工厂。

```el-signature
export fn Point<element: type = Number, dimensions: Digital = 2>: type
```

**返回类型**：[`type`](../../../../reference/language/types.md)

### 示例：计算两点之间的位移向量

```el
import { Point2 } from "el:geometry/"
let delta = Point2(4, 6) - Point2(1, 2)
```

## Point2 {#api-af7100b87d74466e9235}

源码：`src/stdlib/geometry/point.el:94` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/geometry/point.el#L94)

二维仿射空间点。

```el-signature
export let Point2: type
```

**类型**：[`type`](../../../../reference/language/types.md)

### 示例：构造二维点并求到另一点的距离

```el
import { Point2 } from "el:geometry/point.el"
let a = Point2(0, 0)
let b = Point2(3, 4)
console.stdout.writeLine(a.distanceTo(b))
```

```text
5
```

## Point3 {#api-ff21b967da88ab26dd5b}

源码：`src/stdlib/geometry/point.el:106` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/geometry/point.el#L106)

三维仿射空间点。

```el-signature
export let Point3: type
```

**类型**：[`type`](../../../../reference/language/types.md)

### 示例：构造三维点并求到原点的距离

```el
import { Point3 } from "el:geometry/point.el"
let origin = Point3(0, 0, 0)
let target = Point3(0, 3, 4)
console.stdout.writeLine(origin.distanceTo(target))
```

```text
5
```

## Point4 {#api-9362a027d6b2bb36c7b9}

源码：`src/stdlib/geometry/point.el:118` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/geometry/point.el#L118)

四维仿射空间点。

```el-signature
export let Point4: type
```

**类型**：[`type`](../../../../reference/language/types.md)

### 示例：构造四维点并求距离

```el
import { Point4 } from "el:geometry/point.el"
let start = Point4(0, 0, 0, 0)
let end = Point4(0, 0, 3, 4)
console.stdout.writeLine(start.distanceTo(end))
```

```text
5
```
