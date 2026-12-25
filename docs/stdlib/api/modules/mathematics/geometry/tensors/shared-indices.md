# mathematics/geometry/tensors/shared-indices.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../../categories/mathematics.md) · [模块索引](../../../../modules.md) · [符号索引](../../../../symbols.md)

## 成员总览

- [SharedIndexProduct.pointCount](#api-8073782ef6efdb0e8306)
- [SharedIndexProduct.shape](#api-94c37c18f2a30227ee50)
- [SharedIndexProduct.nonzeroCount](#api-7b3de53715cf10b5d208)
- [SharedIndexProduct.nonzeroPoint](#api-00412efbb57f47cd67c3)
- [SharedIndexProduct.coefficient](#api-d00f34671cb1610309e6)
- [SharedIndexProduct.cut](#api-e4352b665c5bc70287ce)
- [SharedIndexProduct.materialize](#api-92391b5e823d71335cde)

## 共享指标乘积与切割 {#api-60ee83220a46fe24aa47}

源码：`src/stdlib/mathematics/geometry/tensors/shared-indices.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/shared-indices.el#L1)

每个共享指标只存站点集合和标签数。查询一个系数、切割秩或非零项数均不需要展开张量。

## tensorSiteMask {#api-381735978d836901c526}

源码：`src/stdlib/mathematics/geometry/tensors/shared-indices.el:15` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/shared-indices.el#L15)

校验站点编号集合并返回长度为 pointCount 的选中掩码；requireCut 为真时要求构成真非空切割。

```el-signature
export fn tensorSiteMask(pointCount: Number, sites: Number[], requireCut: Bool): Bool[]
```

**返回类型**：[`Bool`](../../../language/values.md#api-3f0af31783849ef30c6e)[]

### 示例：生成三站点中的双站点切割掩码

```el
import { tensorSiteMask } from "el:mathematics/geometry/tensors/shared-indices.el"
let mask = tensorSiteMask(3, @[0, 2], t)
```

## SharedIndex {#api-4d79ad1b34eac309b13e}

源码：`src/stdlib/mathematics/geometry/tensors/shared-indices.el:33` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/shared-indices.el#L33)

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

源码：`src/stdlib/mathematics/geometry/tensors/shared-indices.el:51` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/shared-indices.el#L51)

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

源码：`src/stdlib/mathematics/geometry/tensors/shared-indices.el:75` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/shared-indices.el#L75)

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

## SharedIndexProduct.pointCount {#api-8073782ef6efdb0e8306}

源码：`src/stdlib/mathematics/geometry/tensors/shared-indices.el:113` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/shared-indices.el#L113)

返回该共享指标乘积包含的站点总数。

```el-signature
fn pointCount(): Number
```

**返回类型**：[`Number`](../../../number/number.md#api-3cc24d3ef702e8652fb4)

### 示例：读取共享指标乘积的站点总数

```el
import { SharedIndexProduct, SharedIndex } from "el:mathematics/geometry/tensors/shared-indices.el"
let network = SharedIndexProduct(3, @[SharedIndex(@[0, 1], 2)])
let count = network.pointCount()
```

## SharedIndexProduct.shape {#api-94c37c18f2a30227ee50}

源码：`src/stdlib/mathematics/geometry/tensors/shared-indices.el:122` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/shared-indices.el#L122)

返回各站点的轴长副本。

```el-signature
fn shape(): Number[]
```

**返回类型**：[`Number`](../../../number/number.md#api-3cc24d3ef702e8652fb4)[]

### 示例：获取共享指标乘积的各站点轴长

```el
import { SharedIndexProduct, SharedIndex } from "el:mathematics/geometry/tensors/shared-indices.el"
let network = SharedIndexProduct(3, @[SharedIndex(@[0, 1], 2)])
let extents = network.shape()
```

## SharedIndexProduct.nonzeroCount {#api-7b3de53715cf10b5d208}

源码：`src/stdlib/mathematics/geometry/tensors/shared-indices.el:135` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/shared-indices.el#L135)

返回值为一的非零坐标总数。

```el-signature
fn nonzeroCount(): Number
```

**返回类型**：[`Number`](../../../number/number.md#api-3cc24d3ef702e8652fb4)

### 示例：查询共享指标乘积的非零项总数

```el
import { SharedIndexProduct, SharedIndex } from "el:mathematics/geometry/tensors/shared-indices.el"
let network = SharedIndexProduct(2, @[SharedIndex(@[0, 1], 3)])
let total = network.nonzeroCount()
```

## SharedIndexProduct.nonzeroPoint {#api-00412efbb57f47cd67c3}

源码：`src/stdlib/mathematics/geometry/tensors/shared-indices.el:144` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/shared-indices.el#L144)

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

## SharedIndexProduct.coefficient {#api-d00f34671cb1610309e6}

源码：`src/stdlib/mathematics/geometry/tensors/shared-indices.el:172` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/shared-indices.el#L172)

查询指定站点坐标处的张量系数（匹配返回一，否则返回零），不展开稠密张量。

```el-signature
fn coefficient(point: Number[]): Number
```

**返回类型**：[`Number`](../../../number/number.md#api-3cc24d3ef702e8652fb4)

### 示例：查询单个坐标处的张量系数

```el
import { SharedIndexProduct, SharedIndex } from "el:mathematics/geometry/tensors/shared-indices.el"
let network = SharedIndexProduct(2, @[SharedIndex(@[0, 1], 2)])
let value = network.coefficient(@[1, 1])
```

## SharedIndexProduct.cut {#api-e4352b665c5bc70287ce}

源码：`src/stdlib/mathematics/geometry/tensors/shared-indices.el:197` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/shared-indices.el#L197)

计算将 leftSites 作为行侧、其余站点作为列侧时的切割秩与零行列统计。

```el-signature
fn cut(leftSites: Number[]): SharedIndexCut
```

**返回类型**：[`SharedIndexCut`](shared-indices.md#api-087e8cf3eb56e4f55cbd)

### 示例：计算按首站点切割时的秩与块数

```el
import { SharedIndexProduct, SharedIndex } from "el:mathematics/geometry/tensors/shared-indices.el"
let network = SharedIndexProduct(2, @[SharedIndex(@[0, 1], 2)])
let cut = network.cut(@[0])
```

## SharedIndexProduct.materialize {#api-92391b5e823d71335cde}

源码：`src/stdlib/mathematics/geometry/tensors/shared-indices.el:230` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/shared-indices.el#L230)

展开为稠密张量，仅写入所有非零坐标位置。

```el-signature
fn materialize(): Tensor<element: Number>
```

**返回类型**：[`Tensor`](../../../numerical-computing/tensor.md#api-7c7e7cebd20d307966e1)<element: [`Number`](../../../number/number.md#api-3cc24d3ef702e8652fb4)>

### 示例：将共享指标乘积展开为稠密张量

```el
import { SharedIndexProduct, SharedIndex } from "el:mathematics/geometry/tensors/shared-indices.el"
let network = SharedIndexProduct(2, @[SharedIndex(@[0, 1], 2)])
let dense = network.materialize()
```

## sharedIndexTensor {#api-6017acf129716f6c99d9}

源码：`src/stdlib/mathematics/geometry/tensors/shared-indices.el:268` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/shared-indices.el#L268)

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
