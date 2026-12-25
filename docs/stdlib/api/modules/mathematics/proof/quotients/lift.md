# mathematics/proof/quotients/lift.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../../categories/mathematics.md) · [模块索引](../../../../modules.md) · [符号索引](../../../../symbols.md)

## 二元商映射提升 {#api-7028f604a829e5af7397}

源码：`src/stdlib/mathematics/proof/quotients/lift.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/quotients/lift.el#L1)

将分别尊重左右等价关系的二元函数提升到商类型，并给出代表元上的计算规则。

## quotLiftBinary {#api-19f206b493599a2c3787}

源码：`src/stdlib/mathematics/proof/quotients/lift.el:16` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/quotients/lift.el#L16)

将分别尊重左右关系的二元函数提升为两个商类型上的函数。

```el-signature
export fn quotLiftBinary<A: Sort(u), leftRelation: fn(left: A, right: A): Prop, B: Sort(v), rightRelation: fn(left: B, right: B): Prop, C: Sort(w)>(
	function: fn(left: A, right: B): C,
	respectsLeft: fn(first: A, second: A, right: B, related: leftRelation(first, second)): Eq(C, function(first, right), function(second, right)),
	respectsRight: fn(left: A, first: B, second: B, related: rightRelation(first, second)): Eq(C, function(left, first), function(left, second)),
	left: Quot(A, leftRelation), right: Quot(B, rightRelation)
): C
```

### 示例：将尊重左右关系的二元函数提升至商类型

```el
import { quotLiftBinary } from "el:mathematics/proof/quotients/lift.el"
import { Eq, Prop, Quot, Type } from "el:language/proofs.el"
fn demo(A: Type(0), rA: fn(x: A, y: A): Prop, B: Type(0), rB: fn(x: B, y: B): Prop, C: Type(0), f: fn(a: A, b: B): C, respL: fn(x: A, y: A, b: B, h: rA(x, y)): Eq(C, f(x, b), f(y, b)), respR: fn(a: A, x: B, y: B, h: rB(x, y)): Eq(C, f(a, x), f(a, y)), x: Quot(A, rA), y: Quot(B, rB)): C =>
	quotLiftBinary<A: A, leftRelation: rA, B: B, rightRelation: rB, C: C>(f, respL, respR, x, y)
```

## quotLiftBinaryMk {#api-80e6a97997e6905f1d87}

源码：`src/stdlib/mathematics/proof/quotients/lift.el:44` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/quotients/lift.el#L44)

二元商提升在代表元对上的定义性计算等式。

```el-signature
export fn quotLiftBinaryMk<A: Sort(u), leftRelation: fn(left: A, right: A): Prop, B: Sort(v), rightRelation: fn(left: B, right: B): Prop, C: Sort(w)>(
	function: fn(left: A, right: B): C,
	respectsLeft: fn(first: A, second: A, right: B, related: leftRelation(first, second)): Eq(C, function(first, right), function(second, right)),
	respectsRight: fn(left: A, first: B, second: B, related: rightRelation(first, second)): Eq(C, function(left, first), function(left, second)),
	left: A, right: B
): Eq(C, quotLiftBinary<A: A, leftRelation: leftRelation, B: B, rightRelation: rightRelation, C: C>(function, respectsLeft, respectsRight, quotMk(A, leftRelation, left), quotMk(B, rightRelation, right)), function(left, right))
```

### 示例：归约代表元对上的二元商提升

```el
import { quotLiftBinary, quotLiftBinaryMk } from "el:mathematics/proof/quotients/lift.el"
import { Eq, Prop, Type, quotMk } from "el:language/proofs.el"
fn demo(A: Type(0), rA: fn(x: A, y: A): Prop, B: Type(0), rB: fn(x: B, y: B): Prop, C: Type(0), f: fn(a: A, b: B): C, respL: fn(x: A, y: A, b: B, h: rA(x, y)): Eq(C, f(x, b), f(y, b)), respR: fn(a: A, x: B, y: B, h: rB(x, y)): Eq(C, f(a, x), f(a, y)), a: A, b: B): Eq(C, quotLiftBinary<A: A, leftRelation: rA, B: B, rightRelation: rB, C: C>(f, respL, respR, quotMk(A, rA, a), quotMk(B, rB, b)), f(a, b)) =>
	quotLiftBinaryMk<A: A, leftRelation: rA, B: B, rightRelation: rB, C: C>(f, respL, respR, a, b)
```
