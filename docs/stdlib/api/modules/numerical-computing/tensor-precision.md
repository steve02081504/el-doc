# numerical-computing/tensor-precision.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/numerical-computing.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 张量精度转换 {#api-7f751b93ea9541a8e1d1}

源码：`src/stdlib/numerical-computing/tensor-precision.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/numerical-computing/tensor-precision.el#L1)

在不同 DitFloat 标量精度之间显式转换张量元素并检查舍入与溢出策略。

## castTensor {#api-67ac7037d114b4c858d4}

源码：`src/stdlib/numerical-computing/tensor-precision.el:29` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/numerical-computing/tensor-precision.el#L29)

将 DitFloat 张量的每个元素转换到目标 DitFloat 元素类型，并按 loss 与 overflow 策略检查舍入与溢出。

```el-signature
export fn castTensor(source, element: type, loss: TensorCastLoss = .AllowRounding, overflow: TensorCastOverflow = .Infinity)
```

**参数**：source 源 DitFloat 张量。

**参数**：element 目标 DitFloat 元素类型。

**参数**：loss 舍入策略，默认为允许舍入（.AllowRounding），要求无损时传入 .Exact。

**参数**：overflow 溢出策略，默认为转为无穷（.Infinity），要求拒绝溢出时传入 .Reject。

**返回值**：元素类型为 element、形状与 source 相同的新张量。

### 示例：将单精度张量无损拓宽到双精度

```el
import { DitFloat } from "el:number/index.el"
import { Tensor } from "el:numerical-computing/index.el"
import { castTensor } from "el:neural-networks/index.el"
let Wide = DitFloat<fraction_dits: 52, exponent_dits: 11, exponent_bias: 1023>
let Compute = DitFloat<fraction_dits: 23, exponent_dits: 8, exponent_bias: 127>
let input = Tensor<element: Compute>(@[1, 1], @[Compute(1)])
let widened = castTensor(input, Wide)
```
