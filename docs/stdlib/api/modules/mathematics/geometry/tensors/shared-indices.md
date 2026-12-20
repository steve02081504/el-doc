# mathematics/geometry/tensors/shared-indices.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../../categories/mathematics.md) · [模块索引](../../../../modules.md) · [符号索引](../../../../symbols.md)

## 成员总览

- [SharedIndexProduct.nonzeroPoint](#api-00412efbb57f47cd67c3)

## 共享指标乘积与切割 {#api-60ee83220a46fe24aa47}

源码：`src/stdlib/mathematics/geometry/tensors/shared-indices.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/shared-indices.el#L1)

每个共享指标只存站点集合和标签数。查询一个系数、切割秩或非零项数均不需要展开张量。

## SharedIndex {#api-4d79ad1b34eac309b13e}

源码：`src/stdlib/mathematics/geometry/tensors/shared-indices.el:28` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/shared-indices.el#L28)

一个标签同时出现在给定的非空站点集合上。与其他标签的独立性由 SharedIndexProduct 表示。

```el-signature
export @assign(mode: "copy") class SharedIndex
```

### 示例：让首尾两个站点共享三个标签

```el
import { SharedIndex } from "el:mathematics/geometry/tensors/shared-indices.el"
let edge = SharedIndex(@[0, 2], 3)
```

## SharedIndexCut {#api-087e8cf3eb56e4f55cbd}

源码：`src/stdlib/mathematics/geometry/tensors/shared-indices.el:47` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/shared-indices.el#L47)

去掉重复指标互相矛盾的零行与零列后，剩下 rowBlocks × columnBlocks 个相同的单位阵。

```el-signature
export @assign(mode: "copy") class SharedIndexCut
```

### 示例：计算未被非零块覆盖的行数

```el
import { SharedIndexCut } from "el:mathematics/geometry/tensors/shared-indices.el"
let cut = SharedIndexCut(2, 1, 1, 3, 2)
let unusedRows = cut.zeroRows
```

## SharedIndexProduct {#api-f9f4e2fe9a1bd9606928}

源码：`src/stdlib/mathematics/geometry/tensors/shared-indices.el:72` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/shared-indices.el#L72)

在至少两个站点上按给定顺序组合独立共享标签。空积的每条轴长度为一。

```el-signature
export @assign(mode: "copy") class SharedIndexProduct
```

### 示例：构造两站点对角张量

```el
import { SharedIndexProduct, SharedIndex } from "el:mathematics/geometry/tensors/shared-indices.el"
let network = SharedIndexProduct(2, @[SharedIndex(@[0, 1], 2)])
let dense = network.materialize()
```

## SharedIndexProduct.nonzeroPoint {#api-00412efbb57f47cd67c3}

源码：`src/stdlib/mathematics/geometry/tensors/shared-indices.el:117` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/shared-indices.el#L117)

将非零项序号解码为各站点的坐标。首个共享标签变化最快，序号从零起。

```el-signature
fn nonzeroPoint(entry: Number): Number[]
```

**返回类型**：[`Number`](../../../number/number.md#api-3cc24d3ef702e8652fb4)[]

### 示例：读取第二个非零坐标

```el
import { SharedIndexProduct, SharedIndex } from "el:mathematics/geometry/tensors/shared-indices.el"
let network = SharedIndexProduct(2, @[SharedIndex(@[0, 1], 2)])
let point = network.nonzeroPoint(1)
```

## sharedIndexTensor {#api-6017acf129716f6c99d9}

源码：`src/stdlib/mathematics/geometry/tensors/shared-indices.el:221` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/shared-indices.el#L221)

生成 D_S(q)。站点从零编号，S 以外的轴长为一，零标签只用于全体站点上的零张量。

```el-signature
export fn sharedIndexTensor(pointCount: Number, sites: Number[], labelCount: Number): Tensor<element: Number>
```

**返回类型**：[`Tensor`](../../../numerical-computing/tensor.md#api-7c7e7cebd20d307966e1)<element: [`Number`](../../../number/number.md#api-3cc24d3ef702e8652fb4)>

### 示例：生成三站点的共享标签张量

```el
import { sharedIndexTensor } from "el:mathematics/geometry/tensors/shared-indices.el"
let diagonal = sharedIndexTensor(3, @[0, 1, 2], 2)
```
