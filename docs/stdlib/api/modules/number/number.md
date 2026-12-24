# number/number.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/number.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 精确数值 {#api-d1da3697db06619147d9}

源码：`src/stdlib/number/number.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/number/number.el#L1)

普通数值的逻辑分支、载荷、算术与有理求界。

<span id="api-c6e654c3ea9412c954c8"></span>

## Number~type {#api-3cc24d3ef702e8652fb4}

源码：`src/stdlib/number/number.el:134` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/number/number.el#L134)

覆盖可判定的精确数、模拟实数表达式及非有限值。

```el-signature
@assign(mode: "copy")
@numericRepresentation(format: @{kind: "unbounded"})
export class Number
```

### 示例：精确计算三分之一

```el
let third = Digital(1) / 3
console.stdout.writeLine(third * 3 == 1)
```

```text
t
```

## Digital {#api-93327261a4bbd3d43fa0}

源码：`src/stdlib/number/number.el:255` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/number/number.el#L255)

使用整数或有理数表示精确数值。需要保留分数结果时，可以从整数构造后再做除法。

```el-signature
@assign(mode: "copy")
@closedEquality
export class Digital extends Number
```

### 示例：精确表示三分之一

```el
let third = Digital(1) / 3
console.stdout.writeLine(third * 3 == 1)
```
