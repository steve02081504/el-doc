# mathematics/arithmetic/natural-order.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/mathematics.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 归纳自然数的序 {#api-edc154ec5ecf4ad59056}

源码：`src/stdlib/mathematics/arithmetic/natural-order.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/arithmetic/natural-order.el#L1)

定义大小关系、序引理和线性算术证明所用的规则。

## Le {#api-67278193356d441cf5be}

源码：`src/stdlib/mathematics/arithmetic/natural-order.el:27` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/arithmetic/natural-order.el#L27)

表示左端加上某个自然数后等于右端。

```el-signature
export fn Le(left: Natural, right: Natural): Prop
```

**返回类型**：[`Prop`](../../language/proofs.md#api-a376131941dc82f3eb3f)

### 示例：使用 Le

```el
import { Le } from "el:mathematics/arithmetic/natural-order.el"
import { Natural } from "el:mathematics/arithmetic/natural.el"
fn keep(a: Natural, b: Natural, h: Le(a, b)): Le(a, b) => h
```

## nat_arithmetic_refutation_rules {#api-ce27618fbeea48da1be5}

源码：`src/stdlib/mathematics/arithmetic/natural-order.el:345` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/arithmetic/natural-order.el#L345)

提供自然数偏移规则和消去严格自环的定律，用于显式 `arith [nat_arithmetic_refutation_rules()]`。

```el-signature
export fn nat_arithmetic_refutation_rules(): (((cancel_order_shift() & (lift_order_shift() & (weaken_order_bound() & compose_order_bounds()))) & add_unit_offset()) & refute_order_cycle())
```

**返回类型**：(((`cancel_order_shift`() & (`lift_order_shift`() & (`weaken_order_bound`() & `compose_order_bounds`()))) & `add_unit_offset`()) & `refute_order_cycle`())

未解析：`cancel_order_shift`、`lift_order_shift`、`weaken_order_bound`、`compose_order_bounds`、`add_unit_offset`、`refute_order_cycle`

### 示例：从自然数上的严格自环推出矛盾

```el
fn refuteStrictSelfBound(a: Natural, strict: a < a): False => prove {
	arith [nat_arithmetic_refutation_rules()]
}
```

## nat_arithmetic_equality_rules {#api-3123fce2425782ec6940}

源码：`src/stdlib/mathematics/arithmetic/natural-order.el:368` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/arithmetic/natural-order.el#L368)

在自然数偏移定律组中加入反身律和反对称律，供 `arith` 使用等式前提和推出等式目标。

```el-signature
export fn nat_arithmetic_equality_rules(): (((((cancel_order_shift() & (lift_order_shift() & (weaken_order_bound() & compose_order_bounds()))) & add_unit_offset()) & refute_order_cycle()) & reflexive_order_bound()) & antisymmetric_order_bounds())
```

**返回类型**：(((((`cancel_order_shift`() & (`lift_order_shift`() & (`weaken_order_bound`() & `compose_order_bounds`()))) & `add_unit_offset`()) & `refute_order_cycle`()) & `reflexive_order_bound`()) & `antisymmetric_order_bounds`())

未解析：`cancel_order_shift`、`lift_order_shift`、`weaken_order_bound`、`compose_order_bounds`、`add_unit_offset`、`refute_order_cycle`、`reflexive_order_bound`、`antisymmetric_order_bounds`

### 示例：由等式与反向严格顺序推出矛盾

```el
fn refuteOrderCycle((a, b): Natural, equal: Eq(Natural, a, b), strict: b < a): False => prove {
	arith [nat_arithmetic_equality_rules()]
}
```

## nat_affine_rules {#api-3a4c500501599895b948}

源码：`src/stdlib/mathematics/arithmetic/natural-order.el:589` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/arithmetic/natural-order.el#L589)

为 arith 提供偏移、等式、加法正规化、非负性和反向严格界消去定律。

```el-signature
export fn nat_affine_rules(): naturalAffineLaws()
```

**返回类型**：`naturalAffineLaws`()

未解析：`naturalAffineLaws`

### 示例：由和的上界推出首个加数的上界

```el
fn first_bound((x, y, n): Natural, h: Le(add(x, y), n)): Le(x, n) => prove {
	arith [nat_affine_rules()]
}
```

## nat_arithmetic_rules {#api-2448c87e5840d363d406}

源码：`src/stdlib/mathematics/arithmetic/natural-order.el:630` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/arithmetic/natural-order.el#L630)

为裸 `arith` 提供偏移、等式和多变量加法。要同时使用乘法、截断减法和除余，改从 natural-affine.el 导入同名定律组。

```el-signature
export fn nat_arithmetic_rules(): naturalAffineLaws()
```

**返回类型**：`naturalAffineLaws`()

未解析：`naturalAffineLaws`

### 示例：使用 nat_arithmetic_rules

```el
import { nat_arithmetic_rules } from "el:mathematics/arithmetic/natural-order.el"
let rules = nat_arithmetic_rules()
```
