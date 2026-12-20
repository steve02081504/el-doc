# mathematics/geometry/tensors/operations.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../../categories/mathematics.md) · [模块索引](../../../../modules.md) · [符号索引](../../../../symbols.md)

## 放置张量的精确运算与切割 {#api-1b336de8e44b4ff286b7}

源码：`src/stdlib/mathematics/geometry/tensors/operations.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/operations.el#L1)



## pointwiseKronecker {#api-598c59bbda94c583d340}

源码：`src/stdlib/mathematics/geometry/tensors/operations.el:27` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/operations.el#L27)

各站点独立配对，左指标变化最快。

```el-signature
export fn pointwiseKronecker(borrow left: Tensor<element: Number>, borrow right: Tensor<element: Number>): Tensor<element: Number>
```

**返回类型**：[`Tensor`](../../../numerical-computing/tensor.md#api-7c7e7cebd20d307966e1)<element: [`Number`](../../../number/number.md#api-3cc24d3ef702e8652fb4)>

### 示例：对两个二阶单位矩阵逐站点取积

```el
import { Tensor } from "el:numerical-computing/tensor.el"
import { pointwiseKronecker } from "el:mathematics/geometry/tensors/operations.el"
let identity = Tensor<element: Number>(@[2, 2], @[1, 0, 0, 1])
let product = pointwiseKronecker(identity, identity)
```

## pointwiseDirectSum {#api-e4eef3cf09d1d96be046}

源码：`src/stdlib/mathematics/geometry/tensors/operations.el:57` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/operations.el#L57)

直和的两项在每个站点占据不相交区块，混合区块为零。

```el-signature
export fn pointwiseDirectSum(borrow left: Tensor<element: Number>, borrow right: Tensor<element: Number>): Tensor<element: Number>
```

**返回类型**：[`Tensor`](../../../numerical-computing/tensor.md#api-7c7e7cebd20d307966e1)<element: [`Number`](../../../number/number.md#api-3cc24d3ef702e8652fb4)>

### 示例：拼接两个独立的对角块

```el
import { Tensor } from "el:numerical-computing/tensor.el"
import { pointwiseDirectSum } from "el:mathematics/geometry/tensors/operations.el"
let identity = Tensor<element: Number>(@[2, 2], @[1, 0, 0, 1])
let blocks = pointwiseDirectSum(identity, identity)
```

## tensorRestriction {#api-0835ea86ba8b65b0033f}

源码：`src/stdlib/mathematics/geometry/tensors/operations.el:117` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/operations.el#L117)

局部矩阵以输出为行、输入为列。输入为 copies 份直和时，逐块收缩并求和，省去直和的混合零块。

```el-signature
export fn tensorRestriction(borrow source: Tensor<element: Number>, borrow maps: Tensor<element: Number>[], copies: Number = 1): Tensor<element: Number>
```

**返回类型**：[`Tensor`](../../../numerical-computing/tensor.md#api-7c7e7cebd20d307966e1)<element: [`Number`](../../../number/number.md#api-3cc24d3ef702e8652fb4)>

### 示例：对两个站点分别施加单位映射

```el
import { Tensor } from "el:numerical-computing/tensor.el"
import { tensorRestriction } from "el:mathematics/geometry/tensors/operations.el"
let identity = Tensor<element: Number>(@[2, 2], @[1, 0, 0, 1])
let result = tensorRestriction(identity, @[identity, identity])
```

## tensorComposeMaps {#api-c6d1f6454afaa8cca5ee}

源码：`src/stdlib/mathematics/geometry/tensors/operations.el:150` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/operations.el#L150)

按实际应用次序合成两组局部映射，返回各站点的 second × first。

```el-signature
export fn tensorComposeMaps(borrow first: Tensor<element: Number>[], borrow second: Tensor<element: Number>[]): Tensor<element: Number>[]
```

**返回类型**：[`Tensor`](../../../numerical-computing/tensor.md#api-7c7e7cebd20d307966e1)<element: [`Number`](../../../number/number.md#api-3cc24d3ef702e8652fb4)>[]

### 示例：逐站点复合两组局部映射

```el
import { Tensor } from "el:numerical-computing/tensor.el"
import { tensorComposeMaps } from "el:mathematics/geometry/tensors/operations.el"
let identity = Tensor<element: Number>(@[2, 2], @[1, 0, 0, 1])
let maps = @[identity, identity]
let composed = tensorComposeMaps(maps, maps)
```

## tensorProductMaps {#api-51e86c3ec67e6fb79f82}

源码：`src/stdlib/mathematics/geometry/tensors/operations.el:170` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/operations.el#L170)

在逐点张量积上同时执行左右两组局部映射。

```el-signature
export fn tensorProductMaps(borrow left: Tensor<element: Number>[], borrow right: Tensor<element: Number>[]): Tensor<element: Number>[]
```

**返回类型**：[`Tensor`](../../../numerical-computing/tensor.md#api-7c7e7cebd20d307966e1)<element: [`Number`](../../../number/number.md#api-3cc24d3ef702e8652fb4)>[]

### 示例：构造乘积空间上的映射

```el
import { Tensor } from "el:numerical-computing/tensor.el"
import { tensorProductMaps } from "el:mathematics/geometry/tensors/operations.el"
let identity = Tensor<element: Number>(@[2, 2], @[1, 0, 0, 1])
let maps = @[identity, identity]
let product = tensorProductMaps(maps, maps)
```

## tensorDirectSumMaps {#api-8b287371b7dcf701324f}

源码：`src/stdlib/mathematics/geometry/tensors/operations.el:187` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/operations.el#L187)

在逐点直和上分别执行两组局部映射，混合块保持为零。

```el-signature
export fn tensorDirectSumMaps(borrow left: Tensor<element: Number>[], borrow right: Tensor<element: Number>[]): Tensor<element: Number>[]
```

**返回类型**：[`Tensor`](../../../numerical-computing/tensor.md#api-7c7e7cebd20d307966e1)<element: [`Number`](../../../number/number.md#api-3cc24d3ef702e8652fb4)>[]

### 示例：将两组映射合成分块映射

```el
import { Tensor } from "el:numerical-computing/tensor.el"
import { tensorDirectSumMaps } from "el:mathematics/geometry/tensors/operations.el"
let identity = Tensor<element: Number>(@[2, 2], @[1, 0, 0, 1])
let maps = @[identity, identity]
let blocks = tensorDirectSumMaps(maps, maps)
```

## tensorFlattening {#api-7607a78e22ad1d73b5ab}

源码：`src/stdlib/mathematics/geometry/tensors/operations.el:203` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/operations.el#L203)

行轴按调用方的站点次序组合，列轴按其余站点的升序组合。

```el-signature
export fn tensorFlattening(borrow source: Tensor<element: Number>, leftSites: Number[]): Tensor<element: Number>
```

**返回类型**：[`Tensor`](../../../numerical-computing/tensor.md#api-7c7e7cebd20d307966e1)<element: [`Number`](../../../number/number.md#api-3cc24d3ef702e8652fb4)>

### 示例：选第二个站点作为行指标

```el
import { Tensor } from "el:numerical-computing/tensor.el"
import { tensorFlattening } from "el:mathematics/geometry/tensors/operations.el"
let matrix = Tensor<element: Number>(@[2, 2], @[1, 2, 2, 4])
let transposed = tensorFlattening(matrix, @[1])
```

## exactMatrixRank {#api-b8b3f54c28cb8782798b}

源码：`src/stdlib/mathematics/geometry/tensors/operations.el:228` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/operations.el#L228)

在精确有理数域上消元，遇到零主元才换行。

```el-signature
export fn exactMatrixRank(borrow matrix: Tensor<element: Number>): Number
```

**返回类型**：[`Number`](../../../number/number.md#api-3cc24d3ef702e8652fb4)

### 示例：求两行成比例的矩阵的秩

```el
import { Tensor } from "el:numerical-computing/tensor.el"
import { exactMatrixRank } from "el:mathematics/geometry/tensors/operations.el"
let matrix = Tensor<element: Number>(@[2, 2], @[1, 2, 2, 4])
let rank = exactMatrixRank(matrix)
```

## tensorFlatteningRank {#api-dd1391f8e3a25f2c5d48}

源码：`src/stdlib/mathematics/geometry/tensors/operations.el:263` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/operations.el#L263)

给出指定切割上的矩阵秩，也是逐点秩一分解所需项数的下界。

```el-signature
export fn tensorFlatteningRank(borrow source: Tensor<element: Number> | SharedIndexProduct, leftSites: Number[]): Number
```

**返回类型**：[`Number`](../../../number/number.md#api-3cc24d3ef702e8652fb4)

### 示例：直接查询共享指标的切割秩

```el
import { SharedIndexProduct, SharedIndex } from "el:mathematics/geometry/tensors/shared-indices.el"
import { tensorFlatteningRank } from "el:mathematics/geometry/tensors/operations.el"
let network = SharedIndexProduct(2, @[SharedIndex(@[0, 1], 2)])
let rank = tensorFlatteningRank(network, @[0])
```

## tensorCutCopyBound {#api-3f301c1e67d3b6e0fa12}

源码：`src/stdlib/mathematics/geometry/tensors/operations.el:283` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/operations.el#L283)

由单个切割给出从 source 的幂精确限制到 target 的幂所需副本数的下界。nil 表示任何有限份数都不够。
秩在直和时相加，在逐点积时相乘，因而无需展开张量幂。下界达到也不保证存在局部映射。

```el-signature
export fn tensorCutCopyBound(borrow target: Tensor<element: Number> | SharedIndexProduct,
	borrow source: Tensor<element: Number> | SharedIndexProduct, leftSites: Number[], power: Number = 1): Number | nil_t
```

**返回类型**：[`Number`](../../../number/number.md#api-3cc24d3ef702e8652fb4) | [`nil_t`](../../../language/values.md#api-86357ad50ef0535f6333)

### 示例：比较同一切割下的副本界

```el
import { Tensor } from "el:numerical-computing/tensor.el"
import { tensorCutCopyBound } from "el:mathematics/geometry/tensors/operations.el"
let identity = Tensor<element: Number>(@[2, 2], @[1, 0, 0, 1])
let bound = tensorCutCopyBound(identity, identity, @[0], 2)
```

## tensorCutAllowsRate {#api-320603ae2713e89af410}

源码：`src/stdlib/mathematics/geometry/tensors/operations.el:305` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/operations.el#L305)

若返回 f，则所有正幂次都无法在给定副本增长率下完成精确限制。通过仅表示切割秩未排除该增长率。

```el-signature
export fn tensorCutAllowsRate(borrow target: Tensor<element: Number> | SharedIndexProduct,
	borrow source: Tensor<element: Number> | SharedIndexProduct, leftSites: Number[], epsilon: Number): Bool
```

**返回类型**：[`Bool`](../../../language/values.md#api-3f0af31783849ef30c6e)

### 示例：检查给定速率能否通过切割条件

```el
import { Tensor } from "el:numerical-computing/tensor.el"
import { tensorCutAllowsRate } from "el:mathematics/geometry/tensors/operations.el"
let identity = Tensor<element: Number>(@[2, 2], @[1, 0, 0, 1])
let allowed = tensorCutAllowsRate(identity, identity, @[0], Number(1) / 2)
```

## tensorRegroup {#api-18a1426034e6b503d74a}

源码：`src/stdlib/mathematics/geometry/tensors/operations.el:320` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/operations.el#L320)

将各个原轴放到目标站点。同一目标内按原轴升序组合，空站点补一维因子。

```el-signature
export fn tensorRegroup(borrow source: Tensor<element: Number>, pointCount: Number, placement: Number[]): Tensor<element: Number>
```

**返回类型**：[`Tensor`](../../../numerical-computing/tensor.md#api-7c7e7cebd20d307966e1)<element: [`Number`](../../../number/number.md#api-3cc24d3ef702e8652fb4)>

### 示例：交换两个站点并保留第三个空站点

```el
import { Tensor } from "el:numerical-computing/tensor.el"
import { tensorRegroup } from "el:mathematics/geometry/tensors/operations.el"
let matrix = Tensor<element: Number>(@[2, 2], @[1, 2, 2, 4])
let regrouped = tensorRegroup(matrix, 3, @[1, 0])
```

## pointwiseTensorPower {#api-591415e056d7de2a18b4}

源码：`src/stdlib/mathematics/geometry/tensors/operations.el:348` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/operations.el#L348)

通过平方计算逐点张量幂，零次幂是在原有站点上的单位张量。

```el-signature
export fn pointwiseTensorPower(borrow source: Tensor<element: Number>, exponent: Number): Tensor<element: Number>
```

**返回类型**：[`Tensor`](../../../numerical-computing/tensor.md#api-7c7e7cebd20d307966e1)<element: [`Number`](../../../number/number.md#api-3cc24d3ef702e8652fb4)>

### 示例：构造逐站点平方

```el
import { Tensor } from "el:numerical-computing/tensor.el"
import { pointwiseTensorPower } from "el:mathematics/geometry/tensors/operations.el"
let matrix = Tensor<element: Number>(@[2, 2], @[1, 2, 2, 4])
let square = pointwiseTensorPower(matrix, 2)
```

## tensorDirectCopies {#api-51f01df6759092f13727}

源码：`src/stdlib/mathematics/geometry/tensors/operations.el:380` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/operations.el#L380)

将副本编号放在各站点的慢变坐标，和逐点直和的块顺序一致。

```el-signature
export fn tensorDirectCopies(borrow source: Tensor<element: Number>, copies: Number): Tensor<element: Number>
```

**返回类型**：[`Tensor`](../../../numerical-computing/tensor.md#api-7c7e7cebd20d307966e1)<element: [`Number`](../../../number/number.md#api-3cc24d3ef702e8652fb4)>

### 示例：构造三个直和副本

```el
import { Tensor } from "el:numerical-computing/tensor.el"
import { tensorDirectCopies } from "el:mathematics/geometry/tensors/operations.el"
let matrix = Tensor<element: Number>(@[2, 2], @[1, 2, 2, 4])
let copies = tensorDirectCopies(matrix, 3)
```
