# mathematics/proof/quotients/exact.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../../categories/mathematics.md) · [模块索引](../../../../modules.md) · [符号索引](../../../../symbols.md)

## 商的正合性 {#api-b2adf0c05c5d7bbc5197}

源码：`src/stdlib/mathematics/proof/quotients/exact.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/quotients/exact.el#L1)

对等价关系上的商，借助命题外延性由商类相等推出代表元满足原关系。

## quotExact {#api-11570c07e624a03256e7}

源码：`src/stdlib/mathematics/proof/quotients/exact.el:19` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/quotients/exact.el#L19)

当关系为等价关系时，若两代表元映入同一商类，则二者满足原关系；显式依赖 propext。

```el-signature
export fn quotExact<A: Sort(u), relation: fn(left: A, right: A): Prop>(
	reflexive: fn(value: A): relation(value, value),
	symmetric: fn(left: A, right: A, related: relation(left, right)): relation(right, left),
	transitive: fn(left: A, middle: A, right: A, first: relation(left, middle), second: relation(middle, right)): relation(left, right),
	left: A, right: A, equality: Eq(Quot(A, relation), quotMk(A, relation, left), quotMk(A, relation, right))
): relation(left, right)
```

### 示例：由商类相等反推代表元满足等价关系

```el
import { quotExact } from "el:mathematics/proof/quotients/exact.el"
import { Eq, Prop, Quot, Type, quotMk } from "el:language/proofs.el"
fn demo(A: Type(0), rel: fn(x: A, y: A): Prop, r: fn(x: A): rel(x, x), s: fn(x: A, y: A, h: rel(x, y)): rel(y, x), t: fn(x: A, y: A, z: A, h1: rel(x, y), h2: rel(y, z)): rel(x, z), a: A, b: A, eq: Eq(Quot(A, rel), quotMk(A, rel, a), quotMk(A, rel, b))): rel(a, b) =>
	quotExact<A: A, relation: rel>(r, s, t, a, b, eq)
```
