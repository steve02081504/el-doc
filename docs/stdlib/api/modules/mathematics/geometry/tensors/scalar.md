# mathematics/geometry/tensors/scalar.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../../categories/mathematics.md) · [模块索引](../../../../modules.md) · [符号索引](../../../../symbols.md)

## 张量精确有理标量检查 {#api-188eaf6d69c31257125a}

源码：`src/stdlib/mathematics/geometry/tensors/scalar.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/scalar.el#L1)

提取有限实数的精确有理表示并校验非负整数参数，避免浮点舍入或受限数值域渗入后续精确运算。

## exactCoefficient {#api-1748f256eec5e8e63383}

源码：`src/stdlib/mathematics/geometry/tensors/scalar.el:13` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/scalar.el#L13)

校验标量有限性并返回其精确有理表示。

```el-signature
export fn exactCoefficient(value: Number): Number
```

**返回类型**：[`Number`](../../../number/number.md#api-3cc24d3ef702e8652fb4)

### 示例：提取有限标量的精确有理表示

```el
import { exactCoefficient } from "el:mathematics/geometry/tensors/scalar.el"
let ratio = exactCoefficient(0.5)
```

## nonnegativeInteger {#api-eb9c2b3a637c44f4e699}

源码：`src/stdlib/mathematics/geometry/tensors/scalar.el:24` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/scalar.el#L24)

校验输入为有限非负整数并返回其精确表示。

```el-signature
export fn nonnegativeInteger(value: Number): Number
```

**返回类型**：[`Number`](../../../number/number.md#api-3cc24d3ef702e8652fb4)

### 示例：校验并提取非负整数参数

```el
import { nonnegativeInteger } from "el:mathematics/geometry/tensors/scalar.el"
let count = nonnegativeInteger(3)
```
