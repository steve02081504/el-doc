# mathematics/proof/quotients/induction.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../../categories/mathematics.md) · [模块索引](../../../../modules.md) · [符号索引](../../../../symbols.md)

## 多元商归纳 {#api-bfc2b45ddffff4630c01}

源码：`src/stdlib/mathematics/proof/quotients/induction.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/quotients/induction.el#L1)

提供两个不同商或同一商的二元与三元命题归纳原理。

## quotIndPair {#api-b8e7ef82b8356f41ec00}

源码：`src/stdlib/mathematics/proof/quotients/induction.el:15` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/quotients/induction.el#L15)

对两个可能不同的商类型同时应用商归纳。

```el-signature
export fn quotIndPair<A: Sort(u), leftRelation: fn(left: A, right: A): Prop, B: Sort(v), rightRelation: fn(left: B, right: B): Prop>(
	predicate: fn(left: Quot(A, leftRelation), right: Quot(B, rightRelation)): Prop,
	base: fn(left: A, right: B): predicate(quotMk(A, leftRelation, left), quotMk(B, rightRelation, right)),
	left: Quot(A, leftRelation), right: Quot(B, rightRelation)
): predicate(left, right)
```

### 示例：对两个不同商类型执行成对归纳

```el
import { quotIndPair } from "el:mathematics/proof/quotients/induction.el"
import { Prop, Quot, Type, quotMk } from "el:language/proofs.el"
fn demo(A: Type(0), rA: fn(x: A, y: A): Prop, B: Type(0), rB: fn(x: B, y: B): Prop, P: fn(x: Quot(A, rA), y: Quot(B, rB)): Prop, base: fn(x: A, y: B): P(quotMk(A, rA, x), quotMk(B, rB, y)), x: Quot(A, rA), y: Quot(B, rB)): P(x, y) =>
	quotIndPair<A: A, leftRelation: rA, B: B, rightRelation: rB>(P, base, x, y)
```

## quotIndBinary {#api-a584a69e919dc4b8ea6c}

源码：`src/stdlib/mathematics/proof/quotients/induction.el:36` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/quotients/induction.el#L36)

对同一商类型的两个参数同时应用商归纳。

```el-signature
export fn quotIndBinary<A: Sort(u), relation: fn(left: A, right: A): Prop>(
	predicate: fn(left: Quot(A, relation), right: Quot(A, relation)): Prop,
	base: fn(left: A, right: A): predicate(quotMk(A, relation, left), quotMk(A, relation, right)),
	left: Quot(A, relation), right: Quot(A, relation)
): predicate(left, right)
```

### 示例：对同一商类型的两个参数执行二元归纳

```el
import { quotIndBinary } from "el:mathematics/proof/quotients/induction.el"
import { Prop, Quot, Type, quotMk } from "el:language/proofs.el"
fn demo(A: Type(0), rel: fn(x: A, y: A): Prop, P: fn(x: Quot(A, rel), y: Quot(A, rel)): Prop, base: fn(x: A, y: A): P(quotMk(A, rel, x), quotMk(A, rel, y)), x: Quot(A, rel), y: Quot(A, rel)): P(x, y) =>
	quotIndBinary<A: A, relation: rel>(P, base, x, y)
```

## quotIndTernary {#api-66cb35f9c743e767b477}

源码：`src/stdlib/mathematics/proof/quotients/induction.el:51` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/quotients/induction.el#L51)

对同一商类型的三个参数同时应用商归纳。

```el-signature
export fn quotIndTernary<A: Sort(u), relation: fn(left: A, right: A): Prop>(
	predicate: fn(first: Quot(A, relation), second: Quot(A, relation), third: Quot(A, relation)): Prop,
	base: fn(first: A, second: A, third: A): predicate(quotMk(A, relation, first), quotMk(A, relation, second), quotMk(A, relation, third)),
	first: Quot(A, relation), second: Quot(A, relation), third: Quot(A, relation)
): predicate(first, second, third)
```

### 示例：对同一商类型的三个参数执行三元归纳

```el
import { quotIndTernary } from "el:mathematics/proof/quotients/induction.el"
import { Prop, Quot, Type, quotMk } from "el:language/proofs.el"
fn demo(A: Type(0), rel: fn(x: A, y: A): Prop, P: fn(x: Quot(A, rel), y: Quot(A, rel), z: Quot(A, rel)): Prop, base: fn(x: A, y: A, z: A): P(quotMk(A, rel, x), quotMk(A, rel, y), quotMk(A, rel, z)), x: Quot(A, rel), y: Quot(A, rel), z: Quot(A, rel)): P(x, y, z) =>
	quotIndTernary<A: A, relation: rel>(P, base, x, y, z)
```
