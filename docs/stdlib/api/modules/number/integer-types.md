# number/integer-types.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/number.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 整数与自然数基础定义 {#api-e4a34f10dd3665bba89e}

源码：`src/stdlib/number/integer-types.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/number/integer-types.el#L1)

通过透明精化类型别名声明公开数学整数、自然数、正数、正整数与偶数。

<span id="api-9379b280cab4d17da9b8"></span>

## Integer~type {#api-e6464852a41e557da275}

源码：`src/stdlib/number/integer-types.el:13` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/number/integer-types.el#L13)

精确的无界整数透明精化类型，定义为 `Number where { it % 1 == 0 }`，在过程式代码与形式化证明中均可使用。

```el-signature
export let Integer: type = Number where { it % 1 == 0 }
```

**类型**：[`type`](../../../../reference/language/types.md)

### 示例：用法

```el
let value: Integer = Integer(-12)
let positive: PositiveInteger = 3
```

<span id="api-8ac361966b3f4b035f56"></span>

## Natural~type {#api-463502a3ebd53d95a880}

源码：`src/stdlib/number/integer-types.el:21` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/number/integer-types.el#L21)

精确的非负无界整数（自然数）透明精化类型，定义为 `Integer where { it >= 0 }`，与 `UnsignedInteger` 指代同一声明。

```el-signature
export let Natural: type = Integer where { it >= 0 }
```

**类型**：[`type`](../../../../reference/language/types.md)

### 示例：用法

```el
let count: Natural = Natural(12)
```

## Positive {#api-e86e2d2f721c8b8b5c25}

源码：`src/stdlib/number/integer-types.el:29` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/number/integer-types.el#L29)

精确的正数透明精化类型，定义为 `Number where { it > 0 }`。

```el-signature
export let Positive: type = Number where { it > 0 }
```

**类型**：[`type`](../../../../reference/language/types.md)

### 示例：用法

```el
let scale: Positive = 0.5
```

## PositiveInteger {#api-5985f4087d6c9dc406e8}

源码：`src/stdlib/number/integer-types.el:37` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/number/integer-types.el#L37)

精确的正整数透明精化类型，定义为 `Integer where { it > 0 }`。

```el-signature
export let PositiveInteger: type = Integer where { it > 0 }
```

**类型**：[`type`](../../../../reference/language/types.md)

### 示例：用法

```el
let step: PositiveInteger = 1
```

## Even {#api-0e507d179fd3201c0967}

源码：`src/stdlib/number/integer-types.el:45` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/number/integer-types.el#L45)

精确的偶数透明精化类型，定义为 `Integer where { it % 2 == 0 }`。

```el-signature
export let Even: type = Integer where { it % 2 == 0 }
```

**类型**：[`type`](../../../../reference/language/types.md)

### 示例：用法

```el
let stride: Even = 4
```
