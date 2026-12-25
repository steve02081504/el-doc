# mathematics/proof/subtype-ext.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/mathematics.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 子类型外延性 {#api-2d7ec786b188bbc7b274}

源码：`src/stdlib/mathematics/proof/subtype-ext.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/subtype-ext.el#L1)

利用 Prop 证明无关性，由底层值相等推出命题纤维 Sigma 依赖对相等。

## subtypeExt {#api-2f489ea3d4415b1a3acf}

源码：`src/stdlib/mathematics/proof/subtype-ext.el:19` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/subtype-ext.el#L19)

子类型外延性：对于命题条件构成的子类型 Sigma(A, condition)，第一分量相等即推出整个对相等。

```el-signature
export fn subtypeExt<A: Sort(u), condition: fn(value: A): Prop>(left: Sigma(A, condition), right: Sigma(A, condition)): fn(path: Eq(A, left.first, right.first)): Eq(Sigma(A, condition), left, right)
```

### 示例：由第一分量相等推出子类型 Sigma 对相等

```el
import { subtypeExt } from "el:mathematics/proof/subtype-ext.el"
import { Sigma } from "el:mathematics/proof/foundations.el"
import { Eq, Prop, Type } from "el:language/proofs.el"
fn demo(A: Type(0), P: fn(x: A): Prop, l: Sigma(A, P), r: Sigma(A, P), same: Eq(A, l.first, r.first)): Eq(Sigma(A, P), l, r) =>
	subtypeExt<A: A, condition: P>(l, r)(same)
```
