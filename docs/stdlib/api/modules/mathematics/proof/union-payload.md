# mathematics/proof/union-payload.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/mathematics.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 联合载荷与分支索引 {#api-808957e9f49b64a0e778}

源码：`src/stdlib/mathematics/proof/union-payload.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/union-payload.el#L1)

将 Sum 拆分为独立分支索引 UnionBranch 与依值纤维载荷 UnionPayload，并给出往返 η 定律。

## UnionBranch {#api-f5e4416a482cb8d9f5e1}

源码：`src/stdlib/mathematics/proof/union-payload.el:18` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/union-payload.el#L18)

区分二元不交和左右来源的独立分支标签。

```el-signature
export data UnionBranch: Type(0)
```

### 示例：翻转二元分支标签

```el
import { UnionBranch } from "el:mathematics/proof/union-payload.el"
fn flip(branch: UnionBranch): UnionBranch => match branch {
	UnionBranch.left => UnionBranch.right
	UnionBranch.right => UnionBranch.left
}
```

## UnionPayload {#api-68c3d963af185a17888c}

源码：`src/stdlib/mathematics/proof/union-payload.el:27` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/union-payload.el#L27)

按分支标签选出对应载体类型的依值纤维。

```el-signature
export fn UnionPayload<A: Type(0), B: Type(0)>(branch: UnionBranch): Type(0)
```

### 示例：按分支标签选出载荷类型

```el
import { UnionBranch, UnionPayload } from "el:mathematics/proof/union-payload.el"
import { Type } from "el:language/proofs.el"
fn keep(A: Type(0), B: Type(0), branch: UnionBranch, payload: UnionPayload<A: A, B: B>(branch)): UnionPayload<A: A, B: B>(branch) => payload
```

## sumBranch {#api-008422ba9d4264839c47}

源码：`src/stdlib/mathematics/proof/union-payload.el:40` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/union-payload.el#L40)

提取 Sum 值的分支标签。

```el-signature
export fn sumBranch<A: Type(0), B: Type(0)>(value: Sum(A, B)): UnionBranch
```

### 示例：提取不交和值的分支标签

```el
import { UnionBranch, sumBranch } from "el:mathematics/proof/union-payload.el"
import { Sum } from "el:mathematics/proof/sort-sum.el"
import { Type } from "el:language/proofs.el"
fn demo(A: Type(0), B: Type(0), s: Sum(A, B)): UnionBranch => sumBranch<A: A, B: B>(s)
```

## sumPayload {#api-f8ba62ff14489ed87761}

源码：`src/stdlib/mathematics/proof/union-payload.el:54` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/union-payload.el#L54)

提取 Sum 值在对应分支纤维下的载荷。

```el-signature
export fn sumPayload<A: Type(0), B: Type(0)>(value: Sum(A, B)): UnionPayload<A: A, B: B>(sumBranch<A: A, B: B>(value))
```

### 示例：提取不交和值的依值载荷

```el
import { UnionPayload, sumBranch, sumPayload } from "el:mathematics/proof/union-payload.el"
import { Sum } from "el:mathematics/proof/sort-sum.el"
import { Type } from "el:language/proofs.el"
fn demo(A: Type(0), B: Type(0), s: Sum(A, B)): UnionPayload<A: A, B: B>(sumBranch<A: A, B: B>(s)) =>
	sumPayload<A: A, B: B>(s)
```

## sumFromPayload {#api-edaff56ef00f9d7f1de8}

源码：`src/stdlib/mathematics/proof/union-payload.el:68` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/union-payload.el#L68)

由分支标签与匹配纤维载荷重新构造 Sum 值。

```el-signature
export fn sumFromPayload<A: Type(0), B: Type(0)>(branch: UnionBranch, payload: UnionPayload<A: A, B: B>(branch)): Sum(A, B)
```

### 示例：由分支标签和载荷重构不交和值

```el
import { UnionBranch, UnionPayload, sumFromPayload } from "el:mathematics/proof/union-payload.el"
import { Sum } from "el:mathematics/proof/sort-sum.el"
import { Type } from "el:language/proofs.el"
fn demo(A: Type(0), B: Type(0), branch: UnionBranch, payload: UnionPayload<A: A, B: B>(branch)): Sum(A, B) =>
	sumFromPayload<A: A, B: B>(branch, payload)
```

## sumPayloadLeft {#api-94645a57c5a7c887e996}

源码：`src/stdlib/mathematics/proof/union-payload.el:82` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/union-payload.el#L82)

左注入载荷提取的 β 归约等式。

```el-signature
export fn sumPayloadLeft<A: Type(0), B: Type(0)>(left: A): Eq(A, sumPayload<A: A, B: B>(Sum.inl(A, B, left)), left)
```

### 示例：归约左注入上的载荷提取

```el
import { sumPayload, sumPayloadLeft } from "el:mathematics/proof/union-payload.el"
import { Sum } from "el:mathematics/proof/sort-sum.el"
import { Eq, Type } from "el:language/proofs.el"
fn demo(A: Type(0), B: Type(0), a: A): Eq(A, sumPayload<A: A, B: B>(Sum.inl(A, B, a)), a) =>
	sumPayloadLeft<A: A, B: B>(a)
```

## sumPayloadRight {#api-319b86a2783064d26a41}

源码：`src/stdlib/mathematics/proof/union-payload.el:93` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/union-payload.el#L93)

右注入载荷提取的 β 归约等式。

```el-signature
export fn sumPayloadRight<A: Type(0), B: Type(0)>(right: B): Eq(B, sumPayload<A: A, B: B>(Sum.inr(A, B, right)), right)
```

### 示例：归约右注入上的载荷提取

```el
import { sumPayload, sumPayloadRight } from "el:mathematics/proof/union-payload.el"
import { Sum } from "el:mathematics/proof/sort-sum.el"
import { Eq, Type } from "el:language/proofs.el"
fn demo(A: Type(0), B: Type(0), b: B): Eq(B, sumPayload<A: A, B: B>(Sum.inr(A, B, b)), b) =>
	sumPayloadRight<A: A, B: B>(b)
```

## sumPayloadEta {#api-34db938857cd1f220d43}

源码：`src/stdlib/mathematics/proof/union-payload.el:104` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/union-payload.el#L104)

分支与载荷分解再装配的 η 往返等式。

```el-signature
export fn sumPayloadEta<A: Type(0), B: Type(0)>(value: Sum(A, B)): Eq(Sum(A, B),
	sumFromPayload<A: A, B: B>(sumBranch<A: A, B: B>(value), sumPayload<A: A, B: B>(value)), value)
```

### 示例：使用分支与载荷分解的 η 往返等式

```el
import { sumBranch, sumFromPayload, sumPayload, sumPayloadEta } from "el:mathematics/proof/union-payload.el"
import { Sum } from "el:mathematics/proof/sort-sum.el"
import { Eq, Type } from "el:language/proofs.el"
fn demo(A: Type(0), B: Type(0), s: Sum(A, B)): Eq(Sum(A, B), sumFromPayload<A: A, B: B>(sumBranch<A: A, B: B>(s), sumPayload<A: A, B: B>(s)), s) =>
	sumPayloadEta<A: A, B: B>(s)
```
