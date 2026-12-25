# mathematics/proof/relation-transport.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/mathematics.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 二元关系等式搬运 {#api-48ffc7c173e71ab59eb3}

源码：`src/stdlib/mathematics/proof/relation-transport.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/relation-transport.el#L1)

沿左右端点的等式同时搬运二元命题关系，并导出对应的逻辑等价。

## relationTransport {#api-9f3f5c70ffc77f4d6d53}

源码：`src/stdlib/mathematics/proof/relation-transport.el:17` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/relation-transport.el#L17)

沿左右端点的等式将二元关系证据从 (left, right) 搬运至 (newLeft, newRight)。

```el-signature
export fn relationTransport(A: Sort(u), relation: fn(left: A, right: A): Prop,
	left: A, right: A, newLeft: A, newRight: A,
	leftEq: Eq(A, left, newLeft), rightEq: Eq(A, right, newRight), evidence: relation(left, right)
): relation(newLeft, newRight)
```

**返回类型**：`relation`(`newLeft`, `newRight`)

未解析：`relation`、`newLeft`、`newRight`

### 示例：沿两端等式搬运二元关系证据

```el
import { relationTransport } from "el:mathematics/proof/relation-transport.el"
import { Eq, Prop, Type } from "el:language/proofs.el"
fn demo(A: Type(0), rel: fn(x: A, y: A): Prop, a: A, b: A, a2: A, b2: A, eqA: Eq(A, a, a2), eqB: Eq(A, b, b2), ev: rel(a, b)): rel(a2, b2) =>
	relationTransport(A, rel, a, b, a2, b2, eqA, eqB, ev)
```

## relationTransportIff {#api-9aa7499ac8e26e8f1483}

源码：`src/stdlib/mathematics/proof/relation-transport.el:33` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/relation-transport.el#L33)

左右端点分别相等时，两端对应的二元关系命题彼此等价。

```el-signature
export fn relationTransportIff(A: Sort(u), relation: fn(left: A, right: A): Prop,
	left: A, right: A, newLeft: A, newRight: A,
	leftEq: Eq(A, left, newLeft), rightEq: Eq(A, right, newRight)
): Iff(relation(left, right), relation(newLeft, newRight))
```

**返回类型**：[`Iff`](logic.md#api-2f2a898ef8f579618587)(`relation`(`left`, `right`), `relation`(`newLeft`, `newRight`))

未解析：`relation`、`left`、`right`、`newLeft`、`newRight`

### 示例：由两端等式导出二元关系命题的逻辑等价

```el
import { relationTransportIff } from "el:mathematics/proof/relation-transport.el"
import { Iff } from "el:mathematics/proof/logic.el"
import { Eq, Prop, Type } from "el:language/proofs.el"
fn demo(A: Type(0), rel: fn(x: A, y: A): Prop, a: A, b: A, a2: A, b2: A, eqA: Eq(A, a, a2), eqB: Eq(A, b, b2)): Iff(rel(a, b), rel(a2, b2)) =>
	relationTransportIff(A, rel, a, b, a2, b2, eqA, eqB)
```
