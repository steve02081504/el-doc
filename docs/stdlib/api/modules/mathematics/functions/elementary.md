# mathematics/functions/elementary.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/mathematics.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 数学初等函数 {#api-7d8af95145ca6c477bdb}

源码：`src/stdlib/mathematics/functions/elementary.el:2` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/elementary.el#L2)



## sqrt {#api-fb173a899ba66d1e403d}

源码：`src/stdlib/mathematics/functions/elementary.el:53` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/elementary.el#L53)

计算平方根。数字数可精确求值，模拟数保留表达式，数位浮点输入走浮点路径。

```el-signature
@pure
export fn sqrt(value: Digital where { it >= 0 }): Digital
```

**返回类型**：[`Digital`](../../number/number.md#api-93327261a4bbd3d43fa0)

### 示例：求平方根

```el
let result = sqrt(9)
```

## sqrt~interval {#api-3c96c599ef1afbbdc25a}

源码：`src/stdlib/mathematics/functions/elementary.el:66` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/elementary.el#L66)

用正的有限有理数 epsilon 指定精度，求普通 Number 输入的平方根包围区间。

```el-signature
@pure
export fn sqrt(value: DitFloatValue, epsilon)
```

### 示例：求平方根的上下界

```el
let bounds = sqrt(2, epsilon: 1e-8)
let width = bounds.upper - bounds.lower
```

## invsqrt {#api-4e1a959a7cda2737d9b7}

源码：`src/stdlib/mathematics/functions/elementary.el:87` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/elementary.el#L87)

计算平方根的倒数。数字数可精确求值，模拟数保留表达式，数位浮点输入走浮点路径。

```el-signature
@pure
export fn invsqrt(value: PositiveDigital): Digital
```

**返回类型**：[`Digital`](../../number/number.md#api-93327261a4bbd3d43fa0)

### 示例：求平方根的倒数

```el
let result = invsqrt(4)
```

## invsqrt~interval {#api-16c53583ac27f70fe2c1}

源码：`src/stdlib/mathematics/functions/elementary.el:100` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/elementary.el#L100)

用正的有限有理数 epsilon 指定精度，求普通 Number 输入的平方根的倒数包围区间。

```el-signature
@pure
export fn invsqrt(value: DitFloatValue, epsilon)
```

### 示例：求平方根的倒数的上下界

```el
let bounds = invsqrt(2, epsilon: 1e-8)
let width = bounds.upper - bounds.lower
```

## exp {#api-0eb3fa03c258f8a9125a}

源码：`src/stdlib/mathematics/functions/elementary.el:152` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/elementary.el#L152)

用正的有限有理数 epsilon 指定精度，求普通 Number 输入的自然指数包围区间。

```el-signature
@pure
export fn exp(value, epsilon): Interval
```

**返回类型**：[`Interval`](../../../types.md#api-885ddd4df060d6fa20e9)

### 示例：求自然指数的上下界

```el
let bounds = exp(1, epsilon: 1e-8)
let width = bounds.upper - bounds.lower
```

## log {#api-1c0e614a110e84422686}

源码：`src/stdlib/mathematics/functions/elementary.el:171` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/elementary.el#L171)

单参 `log(value)` 计算自然对数，双参 `log(value, base)` 计算以 `base` 为底的对数。
传入正的有限有理数 `epsilon:` 时返回包围区间，省略时保留模拟表达式或静态特殊点的精确结果。

```el-signature
@pure
export fn log(value: One): Digital
```

**返回类型**：[`Digital`](../../number/number.md#api-93327261a4bbd3d43fa0)

### 示例：求自然对数与指定底数对数的上下界

```el
let bounds = log(2, epsilon: 1e-8)
let baseBounds = log(10, 2, epsilon: 1e-8)
```

## sin {#api-b86d1300e2b18347e166}

源码：`src/stdlib/mathematics/functions/elementary.el:242` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/elementary.el#L242)

用正的有限有理数 epsilon 指定精度，求普通 Number 输入的正弦包围区间。角度以弧度计。

```el-signature
@pure
export fn sin(value, epsilon): Interval
```

**返回类型**：[`Interval`](../../../types.md#api-885ddd4df060d6fa20e9)

### 示例：求正弦的上下界

```el
let bounds = sin(1, epsilon: 1e-8)
let width = bounds.upper - bounds.lower
```

## cos {#api-61cb04a09dc011b9daea}

源码：`src/stdlib/mathematics/functions/elementary.el:262` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/elementary.el#L262)

用正的有限有理数 epsilon 指定精度，求普通 Number 输入的余弦包围区间。角度以弧度计。

```el-signature
@pure
export fn cos(value, epsilon): Interval
```

**返回类型**：[`Interval`](../../../types.md#api-885ddd4df060d6fa20e9)

### 示例：求余弦的上下界

```el
let bounds = cos(1, epsilon: 1e-8)
let width = bounds.upper - bounds.lower
```

## sinh {#api-7290ae8248423525a6fa}

源码：`src/stdlib/mathematics/functions/elementary.el:426` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/elementary.el#L426)

用正的有限有理数 epsilon 指定精度，求普通 Number 输入的双曲正弦包围区间。

```el-signature
@pure
export fn sinh(value, epsilon): Interval
```

**返回类型**：[`Interval`](../../../types.md#api-885ddd4df060d6fa20e9)

### 示例：求双曲正弦的上下界

```el
let bounds = sinh(1, epsilon: 1e-8)
let width = bounds.upper - bounds.lower
```

## cosh {#api-3e3437b490b2dd40541b}

源码：`src/stdlib/mathematics/functions/elementary.el:446` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/elementary.el#L446)

用正的有限有理数 epsilon 指定精度，求普通 Number 输入的双曲余弦包围区间。

```el-signature
@pure
export fn cosh(value, epsilon): Interval
```

**返回类型**：[`Interval`](../../../types.md#api-885ddd4df060d6fa20e9)

### 示例：求双曲余弦的上下界

```el
let bounds = cosh(1, epsilon: 1e-8)
let width = bounds.upper - bounds.lower
```

## tanh {#api-0f211b1b09248d9da468}

源码：`src/stdlib/mathematics/functions/elementary.el:470` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/elementary.el#L470)

用正的有限有理数 epsilon 指定精度，求普通 Number 输入的双曲正切包围区间。

```el-signature
@pure
export fn tanh(value, epsilon): Interval
```

**返回类型**：[`Interval`](../../../types.md#api-885ddd4df060d6fa20e9)

### 示例：求双曲正切的上下界

```el
let bounds = tanh(1, epsilon: 1e-8)
let width = bounds.upper - bounds.lower
```

## pow {#api-fa68c880d86864b1595c}

源码：`src/stdlib/mathematics/functions/elementary.el:584` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/elementary.el#L584)

数字数的有理次幂和静态特殊底数精确求值，正底的一般实数幂保留模拟表达式。

```el-signature
@pure
export fn pow(base: Digital, exponent: Rational where { (base != 0 | it >= 0) & (base >= 0 | oddInteger(it.fraction().denominator)) }): Digital
```

**返回类型**：[`Digital`](../../number/number.md#api-93327261a4bbd3d43fa0)

### 示例：求幂

```el
let result = pow(2, 3)
```

## pow~interval {#api-93dd39d5a849e90f0931}

源码：`src/stdlib/mathematics/functions/elementary.el:634` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/elementary.el#L634)

用正的有限有理数 epsilon 指定精度，求普通 Number 输入的幂包围区间。

```el-signature
@pure
export fn pow(base: Number, exponent: Number where {
	(base is Digital & it is Digital) | base > 0 | (base == 0 & it > 0) |
	(it is Rational & (base != 0 | it >= 0) & (base >= 0 | oddInteger(it.fraction().denominator)))
}, epsilon): Interval
```

**返回类型**：[`Interval`](../../../types.md#api-885ddd4df060d6fa20e9)

### 示例：求幂的上下界

```el
let bounds = pow(2, Number(1) / 3, epsilon: 1e-8)
let width = bounds.upper - bounds.lower
```
