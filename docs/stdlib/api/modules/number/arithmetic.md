# number/arithmetic.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/number.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 精确数值算术 {#api-d125166f5c4027134eeb}

源码：`src/stdlib/number/arithmetic.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/number/arithmetic.el#L1)

提供精确整数与有理数的底层算术。

## NumericInt {#api-185a41c160696f925b31}

源码：`src/stdlib/number/arithmetic.el:113` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/number/arithmetic.el#L113)

表示以目标基本数码为基数存储的任意精度有符号整数。

```el-signature
export class NumericInt
```

### 示例：用任意精度整数参与算术

```el
import { NumericInt, add } from "el:number/arithmetic.el"
let sum = add(NumericInt(2), NumericInt(3))
console.stdout.writeLine(sum)
```

<span id="api-8607b4bec9d7e055ed59"></span>

## add~integer {#api-2722253a063082140483}

源码：`src/stdlib/number/arithmetic.el:363` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/number/arithmetic.el#L363)

计算两个精确整数的和。

```el-signature
@bounded(time: O((left.limbs.count + right.limbs.count)^2), memory: O(left.limbs.count + right.limbs.count))
export fn add(left: NumericInt, right: NumericInt): NumericInt
```

**返回类型**：[`NumericInt`](arithmetic.md#api-185a41c160696f925b31)

**复杂度预算（声明值，未验证）**：时间 `O((left.limbs.count + right.limbs.count)^2)`；空间 `O(left.limbs.count + right.limbs.count)`

### 示例：用法

```el
let sum = add(NumericInt(2), NumericInt(3))
```

## pow {#api-0b03a198b48f8e46a3fc}

源码：`src/stdlib/number/arithmetic.el:832` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/number/arithmetic.el#L832)

对精确整数或有理数执行整数指数幂；负指数只适用于非零有理数。

```el-signature
@bounded(time: O((n * exponent)^3 * log(exponent)), memory: O(n * exponent))
export fn pow(base: NumericInt, exponent: Integer): NumericInt
```

**返回类型**：[`NumericInt`](arithmetic.md#api-185a41c160696f925b31)

**复杂度预算（声明值，未验证）**：时间 `O((n * exponent)^3 * log(exponent))`；空间 `O(n * exponent)`

**参数**：base 整数或有理数底数。

**参数**：exponent 整数指数。

**返回值**：精确幂值；有理数底数的负指数返回其倒数幂。

### 示例：计算整数的三次幂

```el
let cube = pow(NumericInt(2), 3)
```

## compare_magnitude_to_power {#api-f075b3427bfa19d31840}

源码：`src/stdlib/number/arithmetic.el:866` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/number/arithmetic.el#L866)

比较 |value| 与 |base|^exponent；超过 |value| 后停止，不物化更大的幂。

```el-signature
@bounded(sizes: {p: exponent.limbs.count}, time: O(p * n^3), memory: O(n))
export fn compare_magnitude_to_power(value: NumericInt, base: NumericInt, exponent: NumericInt): Integer
```

**返回类型**：[`Integer`](../platform/machine/integer.md#api-45690472287900730a5f)

**复杂度预算（声明值，未验证）**：时间 `O(p * n^3)`；空间 `O(n)`

规模：`p = exponent.limbs.count`

**返回值**：小于、等于或大于时分别返回 -1、0 或 1。

### 示例：比较 1000 与 2 的十次方

```el
import { NumericInt, compare_magnitude_to_power } from "el:number/arithmetic.el"
let order = compare_magnitude_to_power(NumericInt(1000), NumericInt(2), NumericInt(10))
console.stdout.writeLine(order)
```

## NumericRatio {#api-5d824c7b2238be4ee74d}

源码：`src/stdlib/number/arithmetic.el:1044` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/number/arithmetic.el#L1044)

表示规范化的任意精度有理数，分母不得为零。

```el-signature
export class NumericRatio
```

**失败与异常**：分母为零时报告数值错误。

### 示例：构造并相加两个有理数

```el
import { NumericRatio, add } from "el:number/arithmetic.el"
let sum = add(NumericRatio(1, 2), NumericRatio(1, 3))
console.stdout.writeLine(sum)
```

## add~ratio {#api-4e965155c389d4df4882}

源码：`src/stdlib/number/arithmetic.el:1150` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/number/arithmetic.el#L1150)

计算两个精确有理数的和。

```el-signature
@bounded(time: O(n^4), memory: O(n))
export fn add(left: NumericRatio, right: NumericRatio): NumericRatio
```

**返回类型**：[`NumericRatio`](arithmetic.md#api-5d824c7b2238be4ee74d)

**复杂度预算（声明值，未验证）**：时间 `O(n^4)`；空间 `O(n)`

### 示例：用法

```el
let sum = add(NumericRatio(1, 2), NumericRatio(1, 3))
```
