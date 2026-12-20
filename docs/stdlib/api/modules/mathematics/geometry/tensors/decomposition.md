# mathematics/geometry/tensors/decomposition.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../../categories/mathematics.md) · [模块索引](../../../../modules.md) · [符号索引](../../../../symbols.md)

## 共享指标的稀疏收缩与秩一分解 {#api-aa1d55cec2631fd0322f}

源码：`src/stdlib/mathematics/geometry/tensors/decomposition.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/decomposition.el#L1)



## sharedIndexRestriction {#api-8b32ccbdd4cf3320f5a0}

源码：`src/stdlib/mathematics/geometry/tensors/decomposition.el:19` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/decomposition.el#L19)

将局部矩阵作用于紧凑的共享指标乘积。每个非零项只选取每个站点的一列，无需生成输入的零项。

```el-signature
export fn sharedIndexRestriction(borrow product: SharedIndexProduct, borrow maps: Tensor<element: Number>[]): Tensor<element: Number>
```

**返回类型**：[`Tensor`](../../../numerical-computing/tensor.md#api-7c7e7cebd20d307966e1)<element: [`Number`](../../../number/number.md#api-3cc24d3ef702e8652fb4)>

### 示例：用单位映射保留两站点共享标签

```el
import { SharedIndexProduct, SharedIndex } from "el:mathematics/geometry/tensors/shared-indices.el"
import { Tensor } from "el:numerical-computing/tensor.el"
import { sharedIndexRestriction } from "el:mathematics/geometry/tensors/decomposition.el"
let network = SharedIndexProduct(2, @[SharedIndex(@[0, 1], 2)])
let identity = Tensor<element: Number>(@[2, 2], @[1, 0, 0, 1])
let result = sharedIndexRestriction(network, @[identity, identity])
```

## tensorFromRankFactors {#api-8e4c3a93e9a1b0c060b9}

源码：`src/stdlib/mathematics/geometry/tensors/decomposition.el:51` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/decomposition.el#L51)

把各矩阵同号列的张量积求和。列数为零时产生指定形状的零张量。

```el-signature
export fn tensorFromRankFactors(borrow factors: Tensor<element: Number>[]): Tensor<element: Number>
```

**返回类型**：[`Tensor`](../../../numerical-computing/tensor.md#api-7c7e7cebd20d307966e1)<element: [`Number`](../../../number/number.md#api-3cc24d3ef702e8652fb4)>

### 示例：从秩分解重建单位矩阵

```el
import { Tensor } from "el:numerical-computing/tensor.el"
import { tensorRankFactors, tensorFromRankFactors } from "el:mathematics/geometry/tensors/decomposition.el"
let identity = Tensor<element: Number>(@[2, 2], @[1, 0, 0, 1])
let factors = tensorRankFactors(identity)
let restored = tensorFromRankFactors(factors)
```

## tensorRankFactors {#api-73da6b84aa94091fdeb0}

源码：`src/stdlib/mathematics/geometry/tensors/decomposition.el:85` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/decomposition.el#L85)

分解每个矩阵切片并给其他站点补坐标单位向量。返回逐站点的因子矩阵，列数给出秩上界。
二阶时列数等于矩阵秩。高阶时各切片独立分解，不保证项数最少。

```el-signature
export fn tensorRankFactors(borrow source: Tensor<element: Number>): Tensor<element: Number>[]
```

**返回类型**：[`Tensor`](../../../numerical-computing/tensor.md#api-7c7e7cebd20d307966e1)<element: [`Number`](../../../number/number.md#api-3cc24d3ef702e8652fb4)>[]

### 示例：分解行线性相关的矩阵

```el
import { Tensor } from "el:numerical-computing/tensor.el"
import { tensorRankFactors } from "el:mathematics/geometry/tensors/decomposition.el"
let matrix = Tensor<element: Number>(@[2, 2], @[1, 2, 2, 4])
let factors = tensorRankFactors(matrix)
```

## tensorUnitExtraction {#api-b04805e1ba7cc937d4de}

源码：`src/stdlib/mathematics/geometry/tensors/decomposition.el:139` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/decomposition.el#L139)

用首个非零坐标构造到单位张量的局部限制。零张量返回 nil。

```el-signature
export fn tensorUnitExtraction(borrow source: Tensor<element: Number>): Tensor<element: Number>[] | nil_t
```

**返回类型**：[`Tensor`](../../../numerical-computing/tensor.md#api-7c7e7cebd20d307966e1)<element: [`Number`](../../../number/number.md#api-3cc24d3ef702e8652fb4)>[] | [`nil_t`](../../../language/values.md#api-86357ad50ef0535f6333)

### 示例：为非零张量寻找单位提取映射

```el
import { Tensor } from "el:numerical-computing/tensor.el"
import { tensorUnitExtraction } from "el:mathematics/geometry/tensors/decomposition.el"
let matrix = Tensor<element: Number>(@[2, 2], @[1, 2, 2, 4])
let maps = tensorUnitExtraction(matrix)
```
