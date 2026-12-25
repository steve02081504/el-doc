# mathematics/proof/refine.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/mathematics.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 细化类型与外延性 {#api-d1bcd998a504214beff0}

源码：`src/stdlib/mathematics/proof/refine.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/refine.el#L1)

定义携带擦除命题证据的数据细化类型 Refine，以及基于证明无关性的外延性与相等判定提升。

## Refine {#api-62cf725b2550b00314a2}

源码：`src/stdlib/mathematics/proof/refine.el:18` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/refine.el#L18)

携带命题不变量证据的细化数据类型；底层值保留到运行期，证据在检查后擦除。

```el-signature
export data Refine<A: Type(u), predicate: fn(value: A): Prop>: Type(u)
```

**返回类型**：[`Prop`](../../language/proofs.md#api-a376131941dc82f3eb3f)>: [`Type`](../../language/proofs.md#api-2c69e2f6858e85964893)(`u`)

未解析：`u`

### 示例：构造并读取 Refine 细化值

```el
import { Refine } from "el:mathematics/proof/refine.el"
import { Prop, Type } from "el:language/proofs.el"
fn pack(A: Type(0), P: fn(x: A): Prop, x: A, ev: P(x)): Refine(A, P) => Refine.mk(A, P, x, ev)
```

## refineExt {#api-7d411234385d85c43c9c}

源码：`src/stdlib/mathematics/proof/refine.el:48` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/refine.el#L48)

细化类型外延性：底层值相等即可推出两个 Refine 值相等，证据字段由证明无关性自动一致。

```el-signature
export fn refineExt<A: Type(u), predicate: fn(value: A): Prop>(
	left: Refine(A, predicate), right: Refine(A, predicate), same: Eq(A, left.value, right.value)
): Eq(Refine(A, predicate), left, right)
```

### 示例：由底层值相等推出两个 Refine 值相等

```el
import { Refine, refineExt } from "el:mathematics/proof/refine.el"
import { Eq, Prop, Type } from "el:language/proofs.el"
fn demo(A: Type(0), P: fn(x: A): Prop, x: Refine(A, P), y: Refine(A, P), same: Eq(A, x.value, y.value)): Eq(Refine(A, P), x, y) =>
	refineExt<A: A, predicate: P>(x, y, same)
```

## decEqRefine {#api-b92b6f002b11532677b4}

源码：`src/stdlib/mathematics/proof/refine.el:62` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/refine.el#L62)

由底层载体的可判定相等提升出细化类型 Refine(A, predicate) 上的可判定相等。

```el-signature
export fn decEqRefine<A: Type(u), predicate: fn(value: A): Prop>(
	decEq: fn(left: A, right: A): Dec(Eq(A, left, right)),
	left: Refine(A, predicate), right: Refine(A, predicate)
): Dec(Eq(Refine(A, predicate), left, right))
```

### 示例：将底层相等判定提升至 Refine 类型

```el
import { Refine, decEqRefine } from "el:mathematics/proof/refine.el"
import { Dec } from "el:mathematics/proof/propositions.el"
import { Eq, Prop, Type } from "el:language/proofs.el"
fn demo(A: Type(0), P: fn(x: A): Prop, decEq: fn(x: A, y: A): Dec(Eq(A, x, y)), x: Refine(A, P), y: Refine(A, P)): Dec(Eq(Refine(A, P), x, y)) =>
	decEqRefine<A: A, predicate: P>(decEq, x, y)
```
