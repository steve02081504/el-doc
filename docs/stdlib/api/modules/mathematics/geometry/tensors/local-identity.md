# mathematics/geometry/tensors/local-identity.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../../categories/mathematics.md) · [模块索引](../../../../modules.md) · [符号索引](../../../../symbols.md)

## 局部拉回核与张量恒等限制 {#api-61858bc75abe1e39ea76}

源码：`src/stdlib/mathematics/geometry/tensors/local-identity.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/local-identity.el#L1)

给出有限站点上的指标判等、按站点构造的局部拉回因子核、核矩阵元素刻画，以及局部拉回与自反限制证明。

## TensorListAgree {#api-0e5a1c27d08263d0e5e0}

源码：`src/stdlib/mathematics/geometry/tensors/local-identity.el:36` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/local-identity.el#L36)

两个指标在给定站点列表中的每个站点上都不可区分。

```el-signature
export fn TensorListAgree(S: Type(0), X: Type(0), layout: TensorLayout(S, X), sites: List(S), x: X, y: X): Prop
```

**返回类型**：[`Prop`](../../../language/proofs.md#api-a376131941dc82f3eb3f)

### 示例：构造站点列表上的全体一致命题

```el
import { Type, Prop } from "el:language/proofs.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { TensorListAgree } from "el:mathematics/geometry/tensors/local-identity.el"
fn demo(S: Type(0), X: Type(0), layout: TensorLayout(S, X), sites, x: X, y: X): Prop =>
	TensorListAgree(S, X, layout, sites, x, y)
```

## tensorListAgreeCons {#api-ee56c8ac05b60bde0be0}

源码：`src/stdlib/mathematics/geometry/tensors/local-identity.el:49` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/local-identity.el#L49)

将表头站点与表尾站点列表上的不可区分性合成为整表不可区分性。

```el-signature
export fn tensorListAgreeCons(S: Type(0), X: Type(0), layout: TensorLayout(S, X), head: S, tail: List(S), x: X, y: X,
	atHead: layout.agree(head, x, y), atTail: TensorListAgree(S, X, layout, tail, x, y)):
```

### 示例：合成表头与表尾的站点一致证据

```el
import { Type } from "el:language/proofs.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { TensorListAgree, tensorListAgreeCons } from "el:mathematics/geometry/tensors/local-identity.el"
fn demo(S: Type(0), X: Type(0), layout: TensorLayout(S, X), head: S, tail, x: X, y: X,
	atHead: layout.agree(head, x, y), atTail: TensorListAgree(S, X, layout, tail, x, y)) =>
	tensorListAgreeCons(S, X, layout, head, tail, x, y, atHead, atTail)
```

## tensorListAgreeDecision {#api-12ed69176b0c09c21846}

源码：`src/stdlib/mathematics/geometry/tensors/local-identity.el:68` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/local-identity.el#L68)

已知每个站点的不可区分性可判定时，判定两个指标在站点列表上是否全体一致。

```el-signature
export fn tensorListAgreeDecision(S: Type(0), X: Type(0), layout: TensorLayout(S, X),
	equal: fn(site: S, x: X, y: X): Dec(layout.agree(site, x, y)), sites: List(S), x: X, y: X):
```

### 示例：判定站点列表上两个指标是否全体一致

```el
import { Type } from "el:language/proofs.el"
import { Dec } from "el:mathematics/proof/propositions.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { tensorListAgreeDecision } from "el:mathematics/geometry/tensors/local-identity.el"
fn demo(S: Type(0), X: Type(0), layout: TensorLayout(S, X),
	equal: fn(site: S, x: X, y: X): Dec(layout.agree(site, x, y)), sites, x: X, y: X) =>
	tensorListAgreeDecision(S, X, layout, equal, sites, x, y)
```

## tensorLayoutDecEq {#api-aa73c4320aefce4b9a5e}

源码：`src/stdlib/mathematics/geometry/tensors/local-identity.el:93` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/local-identity.el#L93)

当站点集合有限且逐站点不可区分性可判定时，判定整个张量指标的相等性。

```el-signature
export fn tensorLayoutDecEq(S: Type(0), X: Type(0), layout: TensorLayout(S, X), sites: FiniteIndex(S),
	equal: fn(site: S, x: X, y: X): Dec(layout.agree(site, x, y)), x: X, y: X): Dec(Eq(X, x, y))
```

**返回类型**：[`Dec`](../../proof/propositions.md#api-64fd59d2836e9b22fe40)([`Eq`](../../../language/proofs.md#api-d323fe4b5742a94294fc)(`X`, `x`, `y`))

未解析：`X`、`x`、`y`

### 示例：由有限站点逐点判等构造指标可判定相等

```el
import { Type, Eq } from "el:language/proofs.el"
import { Dec } from "el:mathematics/proof/propositions.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { tensorLayoutDecEq } from "el:mathematics/geometry/tensors/local-identity.el"
fn demo(S: Type(0), X: Type(0), layout: TensorLayout(S, X), sites,
	equal: fn(site: S, x: X, y: X): Dec(layout.agree(site, x, y)), x: X, y: X): Dec(Eq(X, x, y)) =>
	tensorLayoutDecEq(S, X, layout, sites, equal, x, y)
```

## tensorSiteEquality {#api-3e59237b2bfbe9b95f9f}

源码：`src/stdlib/mathematics/geometry/tensors/local-identity.el:113` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/local-identity.el#L113)

在单个站点上比较两个指标的不可区分性，一致取半环一，否则取零。

```el-signature
export fn tensorSiteEquality(S: Type(0), X: Type(0), K: Type(0), scalar: Semiring(K), source: TensorLayout(S, X),
	equal: fn(site: S, x: X, y: X): Dec(source.agree(site, x, y)), site: S, first: X, second: X): K
```

**返回类型**：`K`

未解析：`K`

### 示例：计算单站点不可区分指示系数

```el
import { Type } from "el:language/proofs.el"
import { Dec } from "el:mathematics/proof/propositions.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { tensorSiteEquality } from "el:mathematics/geometry/tensors/local-identity.el"
fn demo(S: Type(0), X: Type(0), K: Type(0), scalar, source: TensorLayout(S, X),
	equal: fn(site: S, x: X, y: X): Dec(source.agree(site, x, y)), site: S, first: X, second: X): K =>
	tensorSiteEquality(S, X, K, scalar, source, equal, site, first, second)
```

## tensorSiteEqualityLocal {#api-998dfac4a8854cd5a2b1}

源码：`src/stdlib/mathematics/geometry/tensors/local-identity.el:137` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/local-identity.el#L137)

局部映射下的单站点相等指示函数只依赖该站点的输入输出观测。

```el-signature
export fn tensorSiteEqualityLocal(S: Type(0), X: Type(0), Y: Type(0), K: Type(0), scalar: Semiring(K),
	source: TensorLayout(S, X), target: TensorLayout(S, Y), equal: fn(site: S, x: X, y: X): Dec(source.agree(site, x, y)),
	pull: Y -> X, local: TensorLocal(S, Y, X, target, source, pull), site: S):
```

### 示例：证明单站点相等指示函数具有单站点依赖性

```el
import { Type } from "el:language/proofs.el"
import { Dec } from "el:mathematics/proof/propositions.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { TensorLocal } from "el:mathematics/geometry/tensors/locality.el"
import { tensorSiteEqualityLocal } from "el:mathematics/geometry/tensors/local-identity.el"
fn demo(S: Type(0), X: Type(0), Y: Type(0), K: Type(0), scalar,
	source: TensorLayout(S, X), target: TensorLayout(S, Y),
	equal: fn(site: S, x: X, y: X): Dec(source.agree(site, x, y)),
	pull: Y -> X, local: TensorLocal(S, Y, X, target, source, pull), site: S) =>
	tensorSiteEqualityLocal(S, X, Y, K, scalar, source, target, equal, pull, local, site)
```

## tensorLocalPullbackFactors {#api-cde4b44742ebde0e56f7}

源码：`src/stdlib/mathematics/geometry/tensors/local-identity.el:174` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/local-identity.el#L174)

沿指定站点列表构造局部拉回核，空列表对应常值一核。

```el-signature
export fn tensorLocalPullbackFactors(S: Type(0), X: Type(0), Y: Type(0), K: Type(0), scalar: Semiring(K),
	source: TensorLayout(S, X), target: TensorLayout(S, Y), equal: fn(site: S, x: X, y: X): Dec(source.agree(site, x, y)),
	pull: Y -> X, local: TensorLocal(S, Y, X, target, source, pull), sites: List(S)):
```

### 示例：按站点列表构造局部拉回因子核

```el
import { Type } from "el:language/proofs.el"
import { Dec } from "el:mathematics/proof/propositions.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { TensorLocal } from "el:mathematics/geometry/tensors/locality.el"
import { tensorLocalPullbackFactors } from "el:mathematics/geometry/tensors/local-identity.el"
fn demo(S: Type(0), X: Type(0), Y: Type(0), K: Type(0), scalar,
	source: TensorLayout(S, X), target: TensorLayout(S, Y),
	equal: fn(site: S, x: X, y: X): Dec(source.agree(site, x, y)),
	pull: Y -> X, local: TensorLocal(S, Y, X, target, source, pull), sites) =>
	tensorLocalPullbackFactors(S, X, Y, K, scalar, source, target, equal, pull, local, sites)
```

## tensorLocalPullbackKernel {#api-23e431e8c3c5fb06b867}

源码：`src/stdlib/mathematics/geometry/tensors/local-identity.el:203` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/local-identity.el#L203)

用有限站点枚举构造局部拉回核。

```el-signature
export fn tensorLocalPullbackKernel(S: Type(0), X: Type(0), Y: Type(0), K: Type(0), scalar: Semiring(K),
	source: TensorLayout(S, X), target: TensorLayout(S, Y), equal: fn(site: S, x: X, y: X): Dec(source.agree(site, x, y)),
	pull: Y -> X, local: TensorLocal(S, Y, X, target, source, pull), sites: FiniteIndex(S)): TensorKernel(S, X, Y, K, source, target)
```

**返回类型**：`TensorKernel`(`S`, `X`, `Y`, `K`, `source`, `target`)

未解析：`TensorKernel`、`S`、`X`、`Y`、`K`、`source`、`target`

### 示例：用有限站点枚举构造局部拉回核

```el
import { Type } from "el:language/proofs.el"
import { Dec } from "el:mathematics/proof/propositions.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { TensorLocal } from "el:mathematics/geometry/tensors/locality.el"
import { tensorLocalPullbackKernel } from "el:mathematics/geometry/tensors/local-identity.el"
fn demo(S: Type(0), X: Type(0), Y: Type(0), K: Type(0), scalar,
	source: TensorLayout(S, X), target: TensorLayout(S, Y),
	equal: fn(site: S, x: X, y: X): Dec(source.agree(site, x, y)),
	pull: Y -> X, local: TensorLocal(S, Y, X, target, source, pull), sites) =>
	tensorLocalPullbackKernel(S, X, Y, K, scalar, source, target, equal, pull, local, sites)
```

## tensorPullbackFactorsOne {#api-0403d4278fd155bf3264}

源码：`src/stdlib/mathematics/geometry/tensors/local-identity.el:223` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/local-identity.el#L223)

若输入指标与拉回像在列表中全部站点一致，则局部拉回核对应矩阵元为一。

```el-signature
export fn tensorPullbackFactorsOne(S: Type(0), X: Type(0), Y: Type(0), K: Type(0), scalar: Semiring(K),
	source: TensorLayout(S, X), target: TensorLayout(S, Y), equal: fn(site: S, x: X, y: X): Dec(source.agree(site, x, y)),
	pull: Y -> X, local: TensorLocal(S, Y, X, target, source, pull), sites: List(S), x: X, y: Y,
	all: TensorListAgree(S, X, source, sites, x, pull(y))):
```

### 示例：证明站点全一致处拉回核矩阵元为一

```el
import { Type } from "el:language/proofs.el"
import { Dec } from "el:mathematics/proof/propositions.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { TensorLocal } from "el:mathematics/geometry/tensors/locality.el"
import { TensorListAgree, tensorPullbackFactorsOne } from "el:mathematics/geometry/tensors/local-identity.el"
fn demo(S: Type(0), X: Type(0), Y: Type(0), K: Type(0), scalar,
	source: TensorLayout(S, X), target: TensorLayout(S, Y),
	equal: fn(site: S, x: X, y: X): Dec(source.agree(site, x, y)),
	pull: Y -> X, local: TensorLocal(S, Y, X, target, source, pull),
	sites, x: X, y: Y, all: TensorListAgree(S, X, source, sites, x, pull(y))) =>
	tensorPullbackFactorsOne(S, X, Y, K, scalar, source, target, equal, pull, local, sites, x, y, all)
```

## tensorPullbackFactorsZero {#api-5c8578583ce53f35ef4c}

源码：`src/stdlib/mathematics/geometry/tensors/local-identity.el:257` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/local-identity.el#L257)

若输入指标与拉回像在列表站点上并非全体一致，则局部拉回核对应矩阵元为零。

```el-signature
export fn tensorPullbackFactorsZero(S: Type(0), X: Type(0), Y: Type(0), K: Type(0), scalar: Semiring(K),
	source: TensorLayout(S, X), target: TensorLayout(S, Y), equal: fn(site: S, x: X, y: X): Dec(source.agree(site, x, y)),
	pull: Y -> X, local: TensorLocal(S, Y, X, target, source, pull), sites: List(S), x: X, y: Y,
	absent: Not(TensorListAgree(S, X, source, sites, x, pull(y)))):
```

### 示例：证明站点不一致处拉回核矩阵元为零

```el
import { Type } from "el:language/proofs.el"
import { Dec, Not } from "el:mathematics/proof/propositions.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { TensorLocal } from "el:mathematics/geometry/tensors/locality.el"
import { TensorListAgree, tensorPullbackFactorsZero } from "el:mathematics/geometry/tensors/local-identity.el"
fn demo(S: Type(0), X: Type(0), Y: Type(0), K: Type(0), scalar,
	source: TensorLayout(S, X), target: TensorLayout(S, Y),
	equal: fn(site: S, x: X, y: X): Dec(source.agree(site, x, y)),
	pull: Y -> X, local: TensorLocal(S, Y, X, target, source, pull),
	sites, x: X, y: Y, absent: Not(TensorListAgree(S, X, source, sites, x, pull(y)))) =>
	tensorPullbackFactorsZero(S, X, Y, K, scalar, source, target, equal, pull, local, sites, x, y, absent)
```

## tensorLocalPullbackEntryAt {#api-0e53e8d1b34b86291ee8}

源码：`src/stdlib/mathematics/geometry/tensors/local-identity.el:297` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/local-identity.el#L297)

局部拉回核在匹配对 (y, pull(y)) 处的矩阵元恒为半环一。

```el-signature
export fn tensorLocalPullbackEntryAt(S: Type(0), X: Type(0), Y: Type(0), K: Type(0), scalar: Semiring(K),
	source: TensorLayout(S, X), target: TensorLayout(S, Y), equal: fn(site: S, x: X, y: X): Dec(source.agree(site, x, y)),
	pull: Y -> X, local: TensorLocal(S, Y, X, target, source, pull), sites: FiniteIndex(S), y: Y):
```

### 示例：证明有限站点拉回核在匹配对处为一

```el
import { Type } from "el:language/proofs.el"
import { Dec } from "el:mathematics/proof/propositions.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { TensorLocal } from "el:mathematics/geometry/tensors/locality.el"
import { tensorLocalPullbackEntryAt } from "el:mathematics/geometry/tensors/local-identity.el"
fn demo(S: Type(0), X: Type(0), Y: Type(0), K: Type(0), scalar,
	source: TensorLayout(S, X), target: TensorLayout(S, Y),
	equal: fn(site: S, x: X, y: X): Dec(source.agree(site, x, y)),
	pull: Y -> X, local: TensorLocal(S, Y, X, target, source, pull), sites, y: Y) =>
	tensorLocalPullbackEntryAt(S, X, Y, K, scalar, source, target, equal, pull, local, sites, y)
```

## tensorLocalPullbackEntryAway {#api-e664f240c128c11e2793}

源码：`src/stdlib/mathematics/geometry/tensors/local-identity.el:319` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/local-identity.el#L319)

局部拉回核在非匹配对 (y, x)（x ≠ pull(y)）处的矩阵元恒为半环零。

```el-signature
export fn tensorLocalPullbackEntryAway(S: Type(0), X: Type(0), Y: Type(0), K: Type(0), scalar: Semiring(K),
	source: TensorLayout(S, X), target: TensorLayout(S, Y), equal: fn(site: S, x: X, y: X): Dec(source.agree(site, x, y)),
	pull: Y -> X, local: TensorLocal(S, Y, X, target, source, pull), sites: FiniteIndex(S), x: X, y: Y, different: Not(Eq(X, x, pull(y)))):
```

### 示例：证明有限站点拉回核在非匹配对处为零

```el
import { Type, Eq } from "el:language/proofs.el"
import { Dec, Not } from "el:mathematics/proof/propositions.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { TensorLocal } from "el:mathematics/geometry/tensors/locality.el"
import { tensorLocalPullbackEntryAway } from "el:mathematics/geometry/tensors/local-identity.el"
fn demo(S: Type(0), X: Type(0), Y: Type(0), K: Type(0), scalar,
	source: TensorLayout(S, X), target: TensorLayout(S, Y),
	equal: fn(site: S, x: X, y: X): Dec(source.agree(site, x, y)),
	pull: Y -> X, local: TensorLocal(S, Y, X, target, source, pull),
	sites, x: X, y: Y, different: Not(Eq(X, x, pull(y)))) =>
	tensorLocalPullbackEntryAway(S, X, Y, K, scalar, source, target, equal, pull, local, sites, x, y, different)
```

## tensorPullbackSeparatedApply {#api-02eff65d73e74c1c7c50}

源码：`src/stdlib/mathematics/geometry/tensors/local-identity.el:343` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/local-identity.el#L343)

当给定站点列表足以分离输入指标时，局部拉回核作用在张量上逐点等于沿 pull 拉回。

```el-signature
export fn tensorPullbackSeparatedApply(S: Type(0), X: Type(0), Y: Type(0), K: Type(0), scalar: Semiring(K),
	source: TensorLayout(S, X), target: TensorLayout(S, Y), equal: fn(site: S, x: X, y: X): Dec(source.agree(site, x, y)),
	pull: Y -> X, local: TensorLocal(S, Y, X, target, source, pull), sites: List(S),
	separate: fn(x: X, z: X, all: TensorListAgree(S, X, source, sites, x, z)): Eq(X, x, z),
	decide: fn(x: X, z: X): Dec(Eq(X, x, z)), inputs: FiniteIndex(X), tensor: X -> K, y: Y):
```

### 示例：在可分离站点列表上证明拉回核收缩逐点等于拉回

```el
import { Type, Eq } from "el:language/proofs.el"
import { Dec } from "el:mathematics/proof/propositions.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { TensorLocal } from "el:mathematics/geometry/tensors/locality.el"
import { TensorListAgree, tensorPullbackSeparatedApply } from "el:mathematics/geometry/tensors/local-identity.el"
fn demo(S: Type(0), X: Type(0), Y: Type(0), K: Type(0), scalar,
	source: TensorLayout(S, X), target: TensorLayout(S, Y),
	equal: fn(site: S, x: X, y: X): Dec(source.agree(site, x, y)),
	pull: Y -> X, local: TensorLocal(S, Y, X, target, source, pull), sites,
	separate: fn(x: X, z: X, all: TensorListAgree(S, X, source, sites, x, z)): Eq(X, x, z),
	decide: fn(x: X, z: X): Dec(Eq(X, x, z)), inputs, tensor: X -> K, y: Y) =>
	tensorPullbackSeparatedApply(S, X, Y, K, scalar, source, target, equal, pull, local, sites, separate, decide, inputs, tensor, y)
```

## tensorLocalPullbackApply {#api-6097a2b6b43ac9fc9b55}

源码：`src/stdlib/mathematics/geometry/tensors/local-identity.el:383` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/local-identity.el#L383)

有限站点枚举下，局部拉回核作用在张量上逐点等于沿 pull 拉回。

```el-signature
export fn tensorLocalPullbackApply(S: Type(0), X: Type(0), Y: Type(0), K: Type(0), scalar: Semiring(K),
	source: TensorLayout(S, X), target: TensorLayout(S, Y), equal: fn(site: S, x: X, y: X): Dec(source.agree(site, x, y)),
	pull: Y -> X, local: TensorLocal(S, Y, X, target, source, pull), sites: FiniteIndex(S), inputs: FiniteIndex(X), tensor: X -> K, y: Y):
```

### 示例：在有限站点枚举下证明拉回核收缩等于逐点拉回

```el
import { Type } from "el:language/proofs.el"
import { Dec } from "el:mathematics/proof/propositions.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { TensorLocal } from "el:mathematics/geometry/tensors/locality.el"
import { tensorLocalPullbackApply } from "el:mathematics/geometry/tensors/local-identity.el"
fn demo(S: Type(0), X: Type(0), Y: Type(0), K: Type(0), scalar,
	source: TensorLayout(S, X), target: TensorLayout(S, Y),
	equal: fn(site: S, x: X, y: X): Dec(source.agree(site, x, y)),
	pull: Y -> X, local: TensorLocal(S, Y, X, target, source, pull),
	sites, inputs, tensor: X -> K, y: Y) =>
	tensorLocalPullbackApply(S, X, Y, K, scalar, source, target, equal, pull, local, sites, inputs, tensor, y)
```

## tensorLocalPullbackRestriction {#api-be86762fb204ffa93388}

源码：`src/stdlib/mathematics/geometry/tensors/local-identity.el:409` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/local-identity.el#L409)

有限站点与逐站点可判定相等下，任意局部指标映射导出的拉回都是张量限制。

```el-signature
export fn tensorLocalPullbackRestriction(S: Type(0), X: Type(0), Y: Type(0), K: Type(0), scalar: Semiring(K),
	source: TensorLayout(S, X), target: TensorLayout(S, Y), equal: fn(site: S, x: X, y: X): Dec(source.agree(site, x, y)),
	pull: Y -> X, local: TensorLocal(S, Y, X, target, source, pull), sites: FiniteIndex(S), inputs: FiniteIndex(X), tensor: X -> K):
```

### 示例：证明有限站点上的局部拉回构成张量限制

```el
import { Type } from "el:language/proofs.el"
import { Dec } from "el:mathematics/proof/propositions.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { TensorLocal } from "el:mathematics/geometry/tensors/locality.el"
import { tensorLocalPullbackRestriction } from "el:mathematics/geometry/tensors/local-identity.el"
fn demo(S: Type(0), X: Type(0), Y: Type(0), K: Type(0), scalar,
	source: TensorLayout(S, X), target: TensorLayout(S, Y),
	equal: fn(site: S, x: X, y: X): Dec(source.agree(site, x, y)),
	pull: Y -> X, local: TensorLocal(S, Y, X, target, source, pull),
	sites, inputs, tensor: X -> K) =>
	tensorLocalPullbackRestriction(S, X, Y, K, scalar, source, target, equal, pull, local, sites, inputs, tensor)
```

## tensorIdentityKernel {#api-2e1cddddeda0d153aa3f}

源码：`src/stdlib/mathematics/geometry/tensors/local-identity.el:432` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/local-identity.el#L432)

在给定布局和有限站点枚举上构造恒等拉回核。

```el-signature
export fn tensorIdentityKernel(S: Type(0), X: Type(0), K: Type(0), scalar: Semiring(K), layout: TensorLayout(S, X),
	equal: fn(site: S, x: X, y: X): Dec(layout.agree(site, x, y)), sites: FiniteIndex(S)): TensorKernel(S, X, X, K, layout, layout)
```

**返回类型**：`TensorKernel`(`S`, `X`, `X`, `K`, `layout`, `layout`)

未解析：`TensorKernel`、`S`、`X`、`K`、`layout`

### 示例：构造有限站点布局上的恒等拉回核

```el
import { Type } from "el:language/proofs.el"
import { Dec } from "el:mathematics/proof/propositions.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { tensorIdentityKernel } from "el:mathematics/geometry/tensors/local-identity.el"
fn demo(S: Type(0), X: Type(0), K: Type(0), scalar, layout: TensorLayout(S, X),
	equal: fn(site: S, x: X, y: X): Dec(layout.agree(site, x, y)), sites) =>
	tensorIdentityKernel(S, X, K, scalar, layout, equal, sites)
```

## tensorIdentityKernelMatrix {#api-e7d7e8b056d1734c69d8}

源码：`src/stdlib/mathematics/geometry/tensors/local-identity.el:447` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/local-identity.el#L447)

恒等拉回核展开得到的系数矩阵等于由站点判等构造的单位矩阵。

```el-signature
export fn tensorIdentityKernelMatrix(S: Type(0), X: Type(0), K: Type(0), scalar: Semiring(K), layout: TensorLayout(S, X),
	equal: fn(site: S, x: X, y: X): Dec(layout.agree(site, x, y)), sites: FiniteIndex(S)):
```

### 示例：证明恒等拉回核展开为单位矩阵

```el
import { Type } from "el:language/proofs.el"
import { Dec } from "el:mathematics/proof/propositions.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { tensorIdentityKernelMatrix } from "el:mathematics/geometry/tensors/local-identity.el"
fn demo(S: Type(0), X: Type(0), K: Type(0), scalar, layout: TensorLayout(S, X),
	equal: fn(site: S, x: X, y: X): Dec(layout.agree(site, x, y)), sites) =>
	tensorIdentityKernelMatrix(S, X, K, scalar, layout, equal, sites)
```

## tensorRestrictionRefl {#api-28f8c2466f550b53159a}

源码：`src/stdlib/mathematics/geometry/tensors/local-identity.el:487` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/local-identity.el#L487)

有限站点与逐站点可判定相等下，任意张量均可经恒等核限制到自身。

```el-signature
export fn tensorRestrictionRefl(S: Type(0), X: Type(0), K: Type(0), scalar: Semiring(K), layout: TensorLayout(S, X),
	equal: fn(site: S, x: X, y: X): Dec(layout.agree(site, x, y)), sites: FiniteIndex(S), inputs: FiniteIndex(X), tensor: X -> K):
```

### 示例：证明张量限制关系的自反性

```el
import { Type } from "el:language/proofs.el"
import { Dec } from "el:mathematics/proof/propositions.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { tensorRestrictionRefl } from "el:mathematics/geometry/tensors/local-identity.el"
fn demo(S: Type(0), X: Type(0), K: Type(0), scalar, layout: TensorLayout(S, X),
	equal: fn(site: S, x: X, y: X): Dec(layout.agree(site, x, y)), sites, inputs, tensor: X -> K) =>
	tensorRestrictionRefl(S, X, K, scalar, layout, equal, sites, inputs, tensor)
```
