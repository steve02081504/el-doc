# mathematics/geometry/tensors/local-maps.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../../categories/mathematics.md) · [模块索引](../../../../modules.md) · [符号索引](../../../../symbols.md)

## 精确张量运算共用的输入检查 {#api-d2e7cd51aec83143e8ef}

源码：`src/stdlib/mathematics/geometry/tensors/local-maps.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/local-maps.el#L1)



## exactTensor {#api-be7826350416995c27e2}

源码：`src/stdlib/mathematics/geometry/tensors/local-maps.el:15` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/local-maps.el#L15)

复制输入张量并将其所有系数与形状投影到精确有理数域。

```el-signature
export fn exactTensor(borrow source: Tensor<element: Number>): Tensor<element: Number>
```

**返回类型**：[`Tensor`](../../../numerical-computing/tensor.md#api-7c7e7cebd20d307966e1)<element: [`Number`](../../../number/number.md#api-3cc24d3ef702e8652fb4)>

### 示例：将数值张量投影到精确有理数域

```el
import { Tensor } from "el:numerical-computing/tensor.el"
import { exactTensor } from "el:mathematics/geometry/tensors/local-maps.el"
fn normalize(borrow source: Tensor<element: Number>): Tensor<element: Number> =>
	exactTensor(source)
```

## exactLocalMaps {#api-77ce67992c2708bf8317}

源码：`src/stdlib/mathematics/geometry/tensors/local-maps.el:32` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/local-maps.el#L32)

校验各站点局部矩阵的秩与列数（含副本数）并转换为精确有理矩阵。

```el-signature
export fn exactLocalMaps(shape: Number[], borrow maps: Tensor<element: Number>[], copies: Number, operation: Text): Tensor<element: Number>[]
```

**返回类型**：[`Tensor`](../../../numerical-computing/tensor.md#api-7c7e7cebd20d307966e1)<element: [`Number`](../../../number/number.md#api-3cc24d3ef702e8652fb4)>[]

### 示例：校验并转换各站点局部矩阵

```el
import { Tensor } from "el:numerical-computing/tensor.el"
import { exactLocalMaps } from "el:mathematics/geometry/tensors/local-maps.el"
fn prepare(shape: Number[], borrow maps: Tensor<element: Number>[]): Tensor<element: Number>[] =>
	exactLocalMaps(shape, maps, 1, "restrict")
```

## tensorOutputShape {#api-34083b3895b9607dfc11}

源码：`src/stdlib/mathematics/geometry/tensors/local-maps.el:51` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/local-maps.el#L51)

提取各站点局部矩阵的行数作为限制输出张量的形状。

```el-signature
export fn tensorOutputShape(borrow maps: Tensor<element: Number>[]): Number[]
```

**返回类型**：[`Number`](../../../number/number.md#api-3cc24d3ef702e8652fb4)[]

### 示例：根据各站点局部矩阵计算输出张量形状

```el
import { Tensor } from "el:numerical-computing/tensor.el"
import { tensorOutputShape } from "el:mathematics/geometry/tensors/local-maps.el"
fn outShape(borrow maps: Tensor<element: Number>[]): Number[] =>
	tensorOutputShape(maps)
```
