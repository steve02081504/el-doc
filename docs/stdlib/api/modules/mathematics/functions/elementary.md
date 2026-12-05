# mathematics/functions/elementary.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/mathematics.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 数学初等函数 {#api-7d8af95145ca6c477bdb}

源码：`src/stdlib/mathematics/functions/elementary.el:21` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/elementary.el#L21)

提供常用初等函数与圆周率近似，精度遵循输入 Number 类型的数值合同。

## sqrt {#api-fb173a899ba66d1e403d}

源码：`src/stdlib/mathematics/functions/elementary.el:36` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/elementary.el#L36)

计算非负输入的平方根近似值。

```el-signature
@pure
export fn sqrt(value, epsilon = nil)
```

**参数**：value 非负数值。

**参数**：epsilon 可选的有限非负最大绝对误差；零仅接受精确结果，省略时使用目标类型合同或 DitFloat 布局。

**返回值**：DitFloat 保留输入类型；显式精度的普通数值返回带该精度的 Number。

**失败与异常**：DomainError 当输入不在平方根定义域时抛出。

**失败与异常**：PrecisionError 当精度无效或固定布局无法满足显式精度时抛出。

### 示例：计算平方根

```el
let root = sqrt(9, 0.001)
```
示例展示接口用法；未运行验证。

## exp {#api-0eb3fa03c258f8a9125a}

源码：`src/stdlib/mathematics/functions/elementary.el:77` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/elementary.el#L77)

计算自然指数函数的近似值。

```el-signature
@pure
export fn exp(value)
```

**参数**：value 指数输入。

**返回值**：e 的 value 次幂近似值。

### 示例：计算自然指数

```el
let growth = exp(1)
```

## log {#api-1c0e614a110e84422686}

源码：`src/stdlib/mathematics/functions/elementary.el:92` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/elementary.el#L92)

计算自然对数近似值。

```el-signature
@pure
export fn log(value)
```

**参数**：value 正数输入。

**返回值**：value 的自然对数近似值。

**失败与异常**：DomainError 当输入不为正数时抛出。

### 示例：计算自然对数

```el
let logarithm = log(2)
```

## sin {#api-b86d1300e2b18347e166}

源码：`src/stdlib/mathematics/functions/elementary.el:159` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/elementary.el#L159)

计算以弧度表示的正弦近似值。

```el-signature
@pure
@optimize(data: @{ operation: "sin" })
export fn sin(value)
```

**参数**：value 有限弧度输入。

**返回值**：正弦函数近似值。

### 示例：计算单位圆上的正弦值

```el
import { sin } from "el:mathematics/"
let sample = sin(1.5707963267948966)
```
示例展示接口用法；未运行验证。

<span id="api-ef44ff89f90725f1110c"></span>

## pi~type {#api-db5eafc741d4b25c54c3}

源码：`src/stdlib/mathematics/functions/elementary.el:267` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/elementary.el#L267)

按指定数值类型的精度合同构造圆周率近似值。DitFloat 直接舍入已证明的区间，Number 使用其正误差界。

```el-signature
@pure
@optimize(data: @{ operation: "pi" })
export fn pi(Result: type): Result
```

**返回类型**：[`Result`](../../../types.md#api-63b6ec98d87cf422a548)

**参数**：Result 有正误差界的 Number 类型或固定布局的 DitFloat 类型。

**返回值**：Result 类型中的圆周率近似值。

**失败与异常**：PrecisionError 当输出类型要求不受支持的精度时抛出。

### 示例：请求指定精度的圆周率

```el
let Scalar = Number<min: unbounded, max: unbounded, epsilon: 0.001>
let circle = pi(Scalar)
```

## pi~tolerance {#api-62d37bbd0504bd7c32aa}

源码：`src/stdlib/mathematics/functions/elementary.el:283` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/elementary.el#L283)

计算与圆周率相差至多 epsilon 的具体有理近似值。

```el-signature
@pure
export fn pi(epsilon: Number): Number
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)

**参数**：epsilon 有限正最大绝对误差。

**返回值**：带所请求误差界的 Number。

**失败与异常**：PrecisionError 当 epsilon 不为有限正数时抛出。

### 示例：请求误差至多 10^-30 的圆周率

```el
let circle = pi(1e-30)
```

## pow {#api-fa68c880d86864b1595c}

源码：`src/stdlib/mathematics/functions/elementary.el:307` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/elementary.el#L307)

计算底数的实数幂；省略 exponent 时计算平方。

```el-signature
export fn pow(base, exponent = Number(2))
```

**参数**：base 底数。

**参数**：exponent 指数，默认 2。

**返回值**：幂运算的近似结果。

### 示例：计算三次方

```el
import { pow } from "el:mathematics/functions/elementary.el"
let cube = pow(2, 3)
```
