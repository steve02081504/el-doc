# mathematics/geometry/tensors/comparison.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../../categories/mathematics.md) · [模块索引](../../../../modules.md) · [符号索引](../../../../symbols.md)

## 张量的双误差分解与单次模比较 {#api-8ed2e61d0bd09e666fe2}

源码：`src/stdlib/mathematics/geometry/tensors/comparison.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/comparison.el#L1)

给定一组具体的局部映射，检查幂次、副本、映射高度与每个坐标的残差。

## TensorErrorReport {#api-30de968cae20fae77c94}

源码：`src/stdlib/mathematics/geometry/tensors/comparison.el:24` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/comparison.el#L24)

逐项分解 target − approximation，返回高低两部分、最大低位误差及其首个位置、低位平方和。

```el-signature
export @assign(mode: "copy") class TensorErrorReport
```

### 示例：找出近似误差最大的坐标

```el
import { Tensor } from "el:numerical-computing/tensor.el"
import { TensorErrorReport } from "el:mathematics/geometry/tensors/comparison.el"
let target = Tensor<element: Number>(@[2], @[1, 2])
let estimate = Tensor<element: Number>(@[2], @[1, Number(15) / 8])
let report = TensorErrorReport(target, estimate, 3)
let index = report.worstIndex
```

## verifyTensorErrors {#api-2211529cc5aea5d5a604}

源码：`src/stdlib/mathematics/geometry/tensors/comparison.el:67` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/comparison.el#L67)

从外部的高低误差张量复核等式及两个约束。无需信任原报告缓存的范数。

```el-signature
export fn verifyTensorErrors(borrow target: Tensor<element: Number>, borrow approximation: Tensor<element: Number>,
	borrow high: Tensor<element: Number>, borrow low: Tensor<element: Number>, precision: Number): Bool
```

**返回类型**：[`Bool`](../../../language/values.md#api-3f0af31783849ef30c6e)

### 示例：复核误差报告中的两部分

```el
import { Tensor } from "el:numerical-computing/tensor.el"
import { TensorErrorReport, verifyTensorErrors } from "el:mathematics/geometry/tensors/comparison.el"
let target = Tensor<element: Number>(@[2], @[1, 2])
let estimate = Tensor<element: Number>(@[2], @[1, Number(15) / 8])
let report = TensorErrorReport(target, estimate, 3)
let valid = verifyTensorErrors(target, estimate, report.high, report.low, 3)
```

## TensorRestrictionLift {#api-d94baba61c35ca0969b9}

源码：`src/stdlib/mathematics/geometry/tensors/comparison.el:132` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/comparison.el#L132)

从一份精确有理限制生成给定幂次的单副本见证。输入和限制的输出都须是二进有理张量。
先取每个局部矩阵的精确张量幂，再一次性取整，避免逐层取整使分母预算随幂次二次增长。

```el-signature
export @assign(mode: "copy") class TensorRestrictionLift
```

### 示例：提升两个站点上的单位映射

```el
import { Tensor } from "el:numerical-computing/tensor.el"
import { TensorRestrictionLift } from "el:mathematics/geometry/tensors/comparison.el"
let one = Tensor<element: Number>(@[1, 1], @[1])
let lift = TensorRestrictionLift(one, @[one, one], 1, 3)
```

## TensorComparison {#api-3597bf215bb9e2ad5c41}

源码：`src/stdlib/mathematics/geometry/tensors/comparison.el:173` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/comparison.el#L173)

检查 X^n 能否由给出的局部映射从 copies 份 Y^n 得到，容许精度 c n 的两类误差。
先核对每个映射的形状和两个资源预算。预算失败时保留原因，省去稠密幂和误差张量。

```el-signature
export @assign(mode: "copy") class TensorComparison
```

### 示例：检查单副本的恒等比较

```el
import { Tensor } from "el:numerical-computing/tensor.el"
import { TensorComparison } from "el:mathematics/geometry/tensors/comparison.el"
let one = Tensor<element: Number>(@[1, 1], @[1])
let comparison = TensorComparison(one, one, @[one, one], 1, 1, Number(1) / 8, 3, 4)
let accepted = comparison.accepted()
```
