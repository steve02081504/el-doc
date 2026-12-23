# mathematics/functions/discrete.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/mathematics.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 离散数学函数 {#api-f2c13b25cd31a256e9f9}

源码：`src/stdlib/mathematics/functions/discrete.el:14` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/discrete.el#L14)

提供整数、取整、数论与插值等常用离散数值操作。

## abs {#api-a1ae2e4abe9a17a52ef6}

源码：`src/stdlib/mathematics/functions/discrete.el:23` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/discrete.el#L23)

取绝对值。默认环境会按实参选择普通数值或精确整数、分数的重载。

```el-signature
export fn abs(value)
```

### 示例：取差的绝对值

```el
let distance = abs(2 - 9)
```

## min {#api-f3ff61e2646083d63650}

源码：`src/stdlib/mathematics/functions/discrete.el:32` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/discrete.el#L32)

返回一个或多个可比较值中的最小值。

```el-signature
export fn min(...values)
```

**失败与异常**：没有输入值时抛出 DomainError。

### 示例：使用示例

```el
let result = min(3, 1, 2)
```

## max {#api-041f3b472602a39a94ee}

源码：`src/stdlib/mathematics/functions/discrete.el:40` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/discrete.el#L40)

返回一个或多个可比较值中的最大值。

```el-signature
export fn max(...values)
```

**失败与异常**：没有输入值时抛出 DomainError。

### 示例：使用示例

```el
let result = max(3, 1, 2)
```

## floor {#api-bd10102e4c50e2f82d0e}

源码：`src/stdlib/mathematics/functions/discrete.el:56` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/discrete.el#L56)

返回不大于输入值的最大整数，并保留输入数值类型。

```el-signature
export fn floor(value)
```

**参数**：value 有限 Number 数值。

**返回值**：向负无穷取整后的值。

### 示例：对负数向下取整

```el
let whole = floor(-1.25)
```

## is_odd {#api-f356bdc35f869e0f6ca1}

源码：`src/stdlib/mathematics/functions/discrete.el:103` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/discrete.el#L103)

判断整数是否为奇数。传入非整数时抛出 DomainError。

```el-signature
export fn is_odd(value): Bool
```

**返回类型**：[`Bool`](../../language/values.md#api-3f0af31783849ef30c6e)

### 示例：判断负整数的奇偶性

```el
let odd = is_odd(-7)
```

## is_even {#api-b1c151da32247d230edd}

源码：`src/stdlib/mathematics/functions/discrete.el:115` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/discrete.el#L115)

判断整数是否为偶数。传入非整数时抛出 DomainError。

```el-signature
export fn is_even(value): Bool
```

**返回类型**：[`Bool`](../../language/values.md#api-3f0af31783849ef30c6e)

### 示例：判断偶数

```el
let even = is_even(8)
```

## divmod {#api-f352d56d4c097d7eb79a}

源码：`src/stdlib/mathematics/functions/discrete.el:125` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/discrete.el#L125)

同时求向零取整的商和余数。结果的第 0 项是商，第 1 项是余数。除数为零时抛出 DomainError。

```el-signature
@pure
@optimize(data: @{ operation: "divmod", division: "truncated", quotient: 0, remainder: 1 })
export fn divmod(left, right)
```

### 示例：分解负数

```el
let parts = divmod(-17, 5)
let quotient = parts[0] // -3
let remainder = parts[1] // -2
```

## mod {#api-454eafdf574902cd4718}

源码：`src/stdlib/mathematics/functions/discrete.el:141` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/discrete.el#L141)

取向零截断除法的余数。非零余数与被除数同号。

```el-signature
export fn mod(left, right)
```

### 示例：求负数的余数

```el
let remainder = mod(-17, 5) // -2
```

## gcd {#api-9f02b3e09b2061064702}

源码：`src/stdlib/mathematics/functions/discrete.el:155` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/discrete.el#L155)

求两个整数的非负最大公约数。两个输入都为零时返回零。

```el-signature
export fn gcd(left, right)
```

### 示例：求最大公约数

```el
let common = gcd(-12, 18) // 6
```
