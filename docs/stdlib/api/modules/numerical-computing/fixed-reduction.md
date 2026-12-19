# numerical-computing/fixed-reduction.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/numerical-computing.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 固定顺序归约 {#api-2ffcfdbcbc1a718d5831}

源码：`src/stdlib/numerical-computing/fixed-reduction.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/numerical-computing/fixed-reduction.el#L1)

提供可复现归约顺序与缺失值计数。

## fixedTensorSum {#api-c44aa2e1678437693a7d}

源码：`src/stdlib/numerical-computing/fixed-reduction.el:100` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/numerical-computing/fixed-reduction.el#L100)

按列主序展平张量，用固定的中点二叉树求和。被排除的元素保留在树中的原位置。

```el-signature
@bounded(sizes: {m: input.count}, time: O(m), memory: O(m))
export fn fixedTensorSum(borrow input: WorkingTensor, profile: FixedReductionProfile = FixedReductionProfile(), borrow present: Bool[] | nil_t = nil): FixedReductionResult
```

**返回类型**：[`FixedReductionResult`](../../types.md#api-246bc1d7d6dbf3c1ea13)

**复杂度预算（声明值，未验证）**：时间 `O(m)`；空间 `O(m)`

规模：`m = input.count`

### 示例：对四个工作浮点数求和

```el
import { WorkingFloat } from "el:number/working-float.el"
import { Tensor } from "el:numerical-computing/tensor.el"
import { fixedTensorSum } from "el:numerical-computing/fixed-reduction.el"
let TensorValue: type = Tensor<element: WorkingFloat>
let sample = TensorValue(@[4], @[WorkingFloat(1), WorkingFloat(2), WorkingFloat(3), WorkingFloat(4)])
let total = fixedTensorSum(sample)
```
