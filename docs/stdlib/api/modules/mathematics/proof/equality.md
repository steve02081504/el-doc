# mathematics/proof/equality.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/mathematics.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 显式载体等式引理 {#api-c0a4178121245c8b83bd}

源码：`src/stdlib/mathematics/proof/equality.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/equality.el#L1)

提供显式传递载体参数的等式对称、传递、同余与代换入口，统一委托给 Sort 多态的 transport 与 foundations 实现。

## eq_symm {#api-9e67c5d2f21a12f364aa}

源码：`src/stdlib/mathematics/proof/equality.el:17` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/equality.el#L17)

等式对称性：由 Eq(A, x, y) 得出 Eq(A, y, x)。

```el-signature
export fn eq_symm(A: Sort(u), x: A, y: A, xy: Eq(A, x, y)): Eq(A, y, x)
```

**返回类型**：[`Eq`](../../language/proofs.md#api-d323fe4b5742a94294fc)(`A`, `y`, `x`)

未解析：`A`、`y`、`x`

### 示例：翻转等式两端

```el
import { eq_symm } from "el:mathematics/proof/equality.el"
import { Type, Eq } from "el:language/proofs.el"
fn demo(A: Type(0), x: A, y: A, xy: Eq(A, x, y)): Eq(A, y, x) => eq_symm(A, x, y, xy)
```

## eq_trans {#api-1980cbe5c6d498310d70}

源码：`src/stdlib/mathematics/proof/equality.el:27` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/equality.el#L27)

等式传递性：由 Eq(A, x, y) 与 Eq(A, y, z) 得出 Eq(A, x, z)。

```el-signature
export fn eq_trans(A: Sort(u), x: A, y: A, z: A, xy: Eq(A, x, y), yz: Eq(A, y, z)): Eq(A, x, z)
```

**返回类型**：[`Eq`](../../language/proofs.md#api-d323fe4b5742a94294fc)(`A`, `x`, `z`)

未解析：`A`、`x`、`z`

### 示例：拼接两段相邻等式

```el
import { eq_trans } from "el:mathematics/proof/equality.el"
import { Type, Eq } from "el:language/proofs.el"
fn demo(A: Type(0), x: A, y: A, z: A, xy: Eq(A, x, y), yz: Eq(A, y, z)): Eq(A, x, z) => eq_trans(A, x, y, z, xy, yz)
```

## allEqualOfCommonValue {#api-29af4fd6703ad3e42421}

源码：`src/stdlib/mathematics/proof/equality.el:39` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/equality.el#L39)

若载体中所有元素都等于由样本确定的同一个公共值，则任意两元素彼此相等。

```el-signature
export fn allEqualOfCommonValue(A: Sort(u), commonValue: fn(sample: A): A, equalToCommon: fn(value: A, sample: A): Eq(A, value, commonValue(sample))): forall(left: A, right: A)
```

**返回类型**：`forall`(left: `A`, right: `A`)

未解析：`forall`、`A`

### 示例：由共同目标值导出任意两元素相等

```el
import { allEqualOfCommonValue } from "el:mathematics/proof/equality.el"
import { Type, Eq } from "el:language/proofs.el"
fn demo(A: Type(0), commonValue: fn(sample: A): A, equalToCommon: fn(value: A, sample: A): Eq(A, value, commonValue(sample)), left: A, right: A): Eq(A, left, right) =>
	allEqualOfCommonValue(A, commonValue, equalToCommon)(left, right)
```

## congr_arg {#api-53e21d9a26ad5595ac4a}

源码：`src/stdlib/mathematics/proof/equality.el:51` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/equality.el#L51)

一元同余：相等输入经同一函数映射后结果相等。

```el-signature
export fn congr_arg(A: Sort(u), B: Sort(v), function: fn(value: A): B, x: A, y: A, xy: Eq(A, x, y)): Eq(B, function(x), function(y))
```

**返回类型**：[`Eq`](../../language/proofs.md#api-d323fe4b5742a94294fc)(`B`, `function`(`x`), `function`(`y`))

未解析：`B`、`function`、`x`、`y`

### 示例：对等式两端应用同一函数

```el
import { congr_arg } from "el:mathematics/proof/equality.el"
import { Type, Eq } from "el:language/proofs.el"
fn demo(A: Type(0), B: Type(0), function: fn(value: A): B, x: A, y: A, xy: Eq(A, x, y)): Eq(B, function(x), function(y)) =>
	congr_arg(A, B, function, x, y, xy)
```

## congrArg2 {#api-d3e549257012dce832ab}

源码：`src/stdlib/mathematics/proof/equality.el:62` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/equality.el#L62)

二元同余：两个参数分别相等时，二元函数的两次调用结果相等。

```el-signature
export fn congrArg2(A: Sort(u), B: Sort(v), C: Sort(w), function: fn(left: A, right: B): C,
	x1: A, y1: A, x2: B, y2: B, first: Eq(A, x1, y1), second: Eq(B, x2, y2)
): Eq(C, function(x1, x2), function(y1, y2))
```

**返回类型**：[`Eq`](../../language/proofs.md#api-d323fe4b5742a94294fc)(`C`, `function`(`x1`, `x2`), `function`(`y1`, `y2`))

未解析：`C`、`function`、`x1`、`x2`、`y1`、`y2`

### 示例：对两组相等参数应用同一二元函数

```el
import { congrArg2 } from "el:mathematics/proof/equality.el"
import { Type, Eq } from "el:language/proofs.el"
fn demo(A: Type(0), B: Type(0), C: Type(0), function: fn(left: A, right: B): C, x1: A, y1: A, x2: B, y2: B, first: Eq(A, x1, y1), second: Eq(B, x2, y2)): Eq(C, function(x1, x2), function(y1, y2)) =>
	congrArg2(A, B, C, function, x1, y1, x2, y2, first, second)
```

## eq_subst {#api-2c5af729fb1584e68c6a}

源码：`src/stdlib/mathematics/proof/equality.el:77` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/equality.el#L77)

沿等式将任意层级族 predicate 在 x 处的证据或值搬运到 y 处。

```el-signature
export fn eq_subst(A: Sort(u), predicate: fn(value: A): Sort(v), x: A, y: A, xy: Eq(A, x, y), px: predicate(x)): predicate(y)
```

**返回类型**：`predicate`(`y`)

未解析：`predicate`、`y`

### 示例：沿等式搬运谓词证据

```el
import { eq_subst } from "el:mathematics/proof/equality.el"
import { Prop, Type, Eq } from "el:language/proofs.el"
fn demo(A: Type(0), predicate: fn(value: A): Prop, x: A, y: A, xy: Eq(A, x, y), px: predicate(x)): predicate(y) =>
	eq_subst(A, predicate, x, y, xy, px)
```
