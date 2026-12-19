# number/integer-types.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/number.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 整数与自然数基础定义 {#api-e4a34f10dd3665bba89e}

源码：`src/stdlib/number/integer-types.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/number/integer-types.el#L1)

通过 Number 类型工厂的参数预绑定声明公开数学整数与自然数。

## Integer {#api-9379b280cab4d17da9b8}

源码：`src/stdlib/number/integer-types.el:15` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/number/integer-types.el#L15)

精确的无界整数类型，定义为 `Number<integer: t>`，在过程式代码与形式化证明中均可使用，并可继续追加 `<min: ..., max: ..., overflow: ...>` 等约束。

```el-signature
export let Integer: type
```

**类型**：[`type`](../../../../reference/language/types.md)

### 示例：用法

```el
let value = Integer(-12)
let positive: Integer<min: 1> = 3
```

## Natural {#api-8ac361966b3f4b035f56}

源码：`src/stdlib/number/integer-types.el:24` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/number/integer-types.el#L24)

精确的非负无界整数（自然数）类型，定义为 `Integer<min: 0>`，与 `UnsignedInteger` 指代同一声明，在过程式代码与形式化证明中均可互换使用，并可继续追加 `<max: ...>` 等约束。

```el-signature
export let Natural: type
```

**类型**：[`type`](../../../../reference/language/types.md)

### 示例：用法

```el
let count = Natural(12)
let byte: Natural<max: 255> = 42
```
