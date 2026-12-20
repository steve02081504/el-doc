# mathematics/arithmetic/natural.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/mathematics.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 自然数与归纳算术 {#api-35b6ca167bc5f3669d62}

源码：`src/stdlib/mathematics/arithmetic/natural.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/arithmetic/natural.el#L1)

复用公开统一自然数类型 Natural（与 UnsignedInteger 同源），定义零、后继递归算术及相关等式证明。

## nat_one {#api-ced70b0586538468598a}

源码：`src/stdlib/mathematics/arithmetic/natural.el:21` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/arithmetic/natural.el#L21)

返回自然数一。启用 `naturalNotation` 时，注解里的 `1` 展开为此调用。

```el-signature
export fn nat_one(): Natural
```

**返回类型**：[`Natural`](../../number/integer-types.md#api-463502a3ebd53d95a880)

### 示例：使用 nat_one

```el
import { nat_one } from "el:mathematics/arithmetic/natural.el"
let unit = nat_one()
```

## nat_two {#api-b50cada626ff004ef812}

源码：`src/stdlib/mathematics/arithmetic/natural.el:30` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/arithmetic/natural.el#L30)

返回自然数二，等价于 `Natural.succ(nat_one())`。

```el-signature
export fn nat_two(): Natural
```

**返回类型**：[`Natural`](../../number/integer-types.md#api-463502a3ebd53d95a880)

### 示例：使用 nat_two

```el
import { nat_two } from "el:mathematics/arithmetic/natural.el"
let two = nat_two()
```

## add {#api-214ecee2ae229fe3d934}

源码：`src/stdlib/mathematics/arithmetic/natural.el:39` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/arithmetic/natural.el#L39)

按左端的构造子递归求两个自然数的和。

```el-signature
export fn add(left: Natural, right: Natural): Natural
```

**返回类型**：[`Natural`](../../number/integer-types.md#api-463502a3ebd53d95a880)

### 示例：使用 add

```el
import { Natural, add } from "el:mathematics/arithmetic/natural.el"
let sum = add(Natural.zero(), Natural.succ(Natural.zero()))
```
