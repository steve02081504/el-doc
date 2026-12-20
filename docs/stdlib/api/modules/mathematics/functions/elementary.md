# mathematics/functions/elementary.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/mathematics.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 数学初等函数 {#api-7d8af95145ca6c477bdb}

源码：`src/stdlib/mathematics/functions/elementary.el:2` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/elementary.el#L2)



## sqrt {#api-fb173a899ba66d1e403d}

源码：`src/stdlib/mathematics/functions/elementary.el:30` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/elementary.el#L30)

计算平方根。普通 Number 使用精确运算，数位浮点输入走浮点路径。

```el-signature
@pure
export fn sqrt(value)
```

### 示例：求平方根

```el
import { sqrt } from "el:mathematics/functions/elementary.el"
let result = sqrt(9)
```

## sqrt~interval {#api-3c96c599ef1afbbdc25a}

源码：`src/stdlib/mathematics/functions/elementary.el:51` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/elementary.el#L51)

用正的有限有理数 epsilon 指定精度，求普通 Number 输入的平方根包围区间。

```el-signature
@pure
export fn sqrt(value, epsilon)
```

### 示例：求平方根的上下界

```el
import { sqrt } from "el:mathematics/functions/elementary.el"
let bounds = sqrt(2, epsilon: 1e-8)
let width = bounds.upper - bounds.lower
```

## invsqrt {#api-4e1a959a7cda2737d9b7}

源码：`src/stdlib/mathematics/functions/elementary.el:69` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/elementary.el#L69)

计算平方根的倒数。普通 Number 使用精确运算，数位浮点输入走浮点路径。

```el-signature
@pure
export fn invsqrt(value)
```

### 示例：求平方根的倒数

```el
import { invsqrt } from "el:mathematics/functions/elementary.el"
let result = invsqrt(4)
```

## invsqrt~interval {#api-16c53583ac27f70fe2c1}

源码：`src/stdlib/mathematics/functions/elementary.el:90` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/elementary.el#L90)

用正的有限有理数 epsilon 指定精度，求普通 Number 输入的平方根的倒数包围区间。

```el-signature
@pure
export fn invsqrt(value, epsilon)
```

### 示例：求平方根的倒数的上下界

```el
import { invsqrt } from "el:mathematics/functions/elementary.el"
let bounds = invsqrt(2, epsilon: 1e-8)
let width = bounds.upper - bounds.lower
```

## exp {#api-0eb3fa03c258f8a9125a}

源码：`src/stdlib/mathematics/functions/elementary.el:133` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/elementary.el#L133)

用正的有限有理数 epsilon 指定精度，求普通 Number 输入的自然指数包围区间。省略 epsilon 时需要能提供精度的输入类型，普通 Number 会触发 PrecisionError。

```el-signature
@pure
export fn exp(value, epsilon): Interval
```

**返回类型**：[`Interval`](../../../types.md#api-885ddd4df060d6fa20e9)

### 示例：求自然指数的上下界

```el
import { exp } from "el:mathematics/functions/elementary.el"
let bounds = exp(1, epsilon: 1e-8)
let width = bounds.upper - bounds.lower
```

## log {#api-1c0e614a110e84422686}

源码：`src/stdlib/mathematics/functions/elementary.el:151` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/elementary.el#L151)

用正的有限有理数 epsilon 指定精度，求普通 Number 输入的自然对数包围区间。省略 epsilon 时需要能提供精度的输入类型，普通 Number 会触发 PrecisionError。输入必须为正。

```el-signature
@pure
export fn log(value, epsilon): Interval
```

**返回类型**：[`Interval`](../../../types.md#api-885ddd4df060d6fa20e9)

### 示例：求自然对数的上下界

```el
import { log } from "el:mathematics/functions/elementary.el"
let bounds = log(2, epsilon: 1e-8)
let width = bounds.upper - bounds.lower
```

## sin {#api-b86d1300e2b18347e166}

源码：`src/stdlib/mathematics/functions/elementary.el:173` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/elementary.el#L173)

用正的有限有理数 epsilon 指定精度，求普通 Number 输入的正弦包围区间。角度以弧度计。省略 epsilon 时需要能提供精度的输入类型，普通 Number 会触发 PrecisionError。

```el-signature
@pure
export fn sin(value, epsilon): Interval
```

**返回类型**：[`Interval`](../../../types.md#api-885ddd4df060d6fa20e9)

### 示例：求正弦的上下界

```el
import { sin } from "el:mathematics/functions/elementary.el"
let bounds = sin(1, epsilon: 1e-8)
let width = bounds.upper - bounds.lower
```

## cos {#api-61cb04a09dc011b9daea}

源码：`src/stdlib/mathematics/functions/elementary.el:191` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/elementary.el#L191)

用正的有限有理数 epsilon 指定精度，求普通 Number 输入的余弦包围区间。角度以弧度计。省略 epsilon 时需要能提供精度的输入类型，普通 Number 会触发 PrecisionError。

```el-signature
@pure
export fn cos(value, epsilon): Interval
```

**返回类型**：[`Interval`](../../../types.md#api-885ddd4df060d6fa20e9)

### 示例：求余弦的上下界

```el
import { cos } from "el:mathematics/functions/elementary.el"
let bounds = cos(1, epsilon: 1e-8)
let width = bounds.upper - bounds.lower
```

## pow {#api-fa68c880d86864b1595c}

源码：`src/stdlib/mathematics/functions/elementary.el:360` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/elementary.el#L360)

计算幂。普通 Number 使用精确运算，数位浮点输入走浮点路径。

```el-signature
@pure
export fn pow(base, exponent = Number(2))
```

### 示例：求幂

```el
import { pow } from "el:mathematics/functions/elementary.el"
let result = pow(2, 3)
```

## pow~interval {#api-93dd39d5a849e90f0931}

源码：`src/stdlib/mathematics/functions/elementary.el:376` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/elementary.el#L376)

用正的有限有理数 epsilon 指定精度，求普通 Number 输入的幂包围区间。

```el-signature
@pure
export fn pow(base, exponent, epsilon): Interval
```

**返回类型**：[`Interval`](../../../types.md#api-885ddd4df060d6fa20e9)

### 示例：求幂的上下界

```el
import { pow } from "el:mathematics/functions/elementary.el"
let bounds = pow(2, Number(1) / 3, epsilon: 1e-8)
let width = bounds.upper - bounds.lower
```
