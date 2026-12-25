# mathematics/geometry/tensors/wires.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../../categories/mathematics.md) · [模块索引](../../../../modules.md) · [符号索引](../../../../symbols.md)

## 共享指标的局部限制 {#api-db7e23a9ae555949ddd5}

源码：`src/stdlib/mathematics/geometry/tensors/wires.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/wires.el#L1)

返回按站点排列的矩阵，可直接交给 tensorRestriction 重放投影和拼接。

## tensorIdentityMap {#api-1c36fff90eb592dd2696}

源码：`src/stdlib/mathematics/geometry/tensors/wires.el:15` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/wires.el#L15)

构造 labels × labels 的精确单位矩阵。

```el-signature
export fn tensorIdentityMap(labels: Number): Tensor<element: Number>
```

**返回类型**：[`Tensor`](../../../numerical-computing/tensor.md#api-7c7e7cebd20d307966e1)<element: [`Number`](../../../number/number.md#api-3cc24d3ef702e8652fb4)>

### 示例：构造二阶精确单位矩阵

```el
import { tensorIdentityMap } from "el:mathematics/geometry/tensors/wires.el"
let identity = tensorIdentityMap(2)
```

## sharedIndexProjection {#api-7488a281dcb3f1806bb0}

源码：`src/stdlib/mathematics/geometry/tensors/wires.el:28` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/wires.el#L28)

从 D_source(q) 提取 D_target(q)。保留的站点使用恒等映射，删除的站点对标签求和。

```el-signature
export fn sharedIndexProjection(pointCount: Number, source: Number[], target: Number[], labels: Number): Tensor<element: Number>[]
```

**返回类型**：[`Tensor`](../../../numerical-computing/tensor.md#api-7c7e7cebd20d307966e1)<element: [`Number`](../../../number/number.md#api-3cc24d3ef702e8652fb4)>[]

### 示例：将三站点标签投影到两个端点

```el
import { sharedIndexProjection } from "el:mathematics/geometry/tensors/wires.el"
let maps = sharedIndexProjection(3, @[0, 1, 2], @[0, 2], 2)
```

## sharedIndexJoin {#api-f3d5259859e88fee31fd}

源码：`src/stdlib/mathematics/geometry/tensors/wires.el:49` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/wires.el#L49)

将有公共站点的 D_A(q) 和 D_B(q) 的逐点积限制为 D_{A∪B}(q)。
公共站点把 e_i ⊗ e_i 送到 e_i，并消去所有 i ≠ j 的项。

```el-signature
export fn sharedIndexJoin(pointCount: Number, left: Number[], right: Number[], labels: Number): Tensor<element: Number>[]
```

**返回类型**：[`Tensor`](../../../numerical-computing/tensor.md#api-7c7e7cebd20d307966e1)<element: [`Number`](../../../number/number.md#api-3cc24d3ef702e8652fb4)>[]

### 示例：在公共站点合并两条连线

```el
import { sharedIndexJoin } from "el:mathematics/geometry/tensors/wires.el"
let maps = sharedIndexJoin(3, @[0, 1], @[1, 2], 2)
```
