# mathematics/proof/sort-sum.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/mathematics.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 跨层级余积类型 {#api-da298972e7e6248dfe48}

源码：`src/stdlib/mathematics/proof/sort-sum.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/sort-sum.el#L1)

定义带显式左右标签的数学不交和 Sum，并提供依赖消去、余配对、函子映射与 β/η 定律。

## Sum {#api-d37f0fbce7835496c303}

源码：`src/stdlib/mathematics/proof/sort-sum.el:15` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/sort-sum.el#L15)

跨层级带标签的不交和（余积）数据类型。

```el-signature
export data Sum<A: Sort(u), B: Sort(v)>: Sort(max(1, max(u, v)))
```

### 示例：构造带标签的不交和值

```el
import { Sum } from "el:mathematics/proof/sort-sum.el"
import { Type } from "el:language/proofs.el"
fn tagLeft(A: Type(0), B: Type(0), a: A): Sum(A, B) => Sum.inl(A, B, a)
```

## sumElim {#api-49b9733dc9a3b0f61cf8}

源码：`src/stdlib/mathematics/proof/sort-sum.el:28` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/sort-sum.el#L28)

余积的依赖消去器。

```el-signature
export fn sumElim<A: Sort(u), B: Sort(v), family: fn(value: Sum(A, B)): Sort(w)>(
	left: fn(value: A): family(Sum.inl(A, B, value)),
	right: fn(value: B): family(Sum.inr(A, B, value)),
	value: Sum(A, B)
): family(value)
```

### 示例：使用依赖消去器处理不交和

```el
import { Sum, sumElim } from "el:mathematics/proof/sort-sum.el"
import { Type } from "el:language/proofs.el"
fn demo(A: Type(0), B: Type(0), F: fn(s: Sum(A, B)): Type(0), l: fn(a: A): F(Sum.inl(A, B, a)), r: fn(b: B): F(Sum.inr(A, B, b)), s: Sum(A, B)): F(s) =>
	sumElim<A: A, B: B, family: F>(l, r, s)
```

## sumCopair {#api-2e32139948441e8223fa}

源码：`src/stdlib/mathematics/proof/sort-sum.el:45` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/sort-sum.el#L45)

余积的非依赖余配对映射。

```el-signature
export fn sumCopair<A: Sort(u), B: Sort(v), C: Sort(w)>(left: fn(value: A): C, right: fn(value: B): C, value: Sum(A, B)): C
```

### 示例：用两个分支函数合并映射不交和

```el
import { Sum, sumCopair } from "el:mathematics/proof/sort-sum.el"
import { Type } from "el:language/proofs.el"
fn demo(A: Type(0), B: Type(0), C: Type(0), l: fn(a: A): C, r: fn(b: B): C, s: Sum(A, B)): C =>
	sumCopair<A: A, B: B, C: C>(l, r, s)
```

## sumMap {#api-4facc536a30ceace92ea}

源码：`src/stdlib/mathematics/proof/sort-sum.el:58` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/sort-sum.el#L58)

余积的函子映射，分别变换左右分支载荷。

```el-signature
export fn sumMap<A: Sort(u), B: Sort(v), C: Sort(w), D: Sort(t)>(left: fn(value: A): C, right: fn(value: B): D, value: Sum(A, B)): Sum(C, D)
```

### 示例：分别映射不交和的左右分支

```el
import { Sum, sumMap } from "el:mathematics/proof/sort-sum.el"
import { Type } from "el:language/proofs.el"
fn demo(A: Type(0), B: Type(0), C: Type(0), D: Type(0), f: fn(a: A): C, g: fn(b: B): D, s: Sum(A, B)): Sum(C, D) =>
	sumMap<A: A, B: B, C: C, D: D>(f, g, s)
```

## sumElimBetaInl {#api-8bf82851a41e3a9a8cb4}

源码：`src/stdlib/mathematics/proof/sort-sum.el:71` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/sort-sum.el#L71)

依赖消去器在左注入上的 β 归约等式。

```el-signature
export fn sumElimBetaInl<A: Sort(u), B: Sort(v), family: fn(value: Sum(A, B)): Sort(w)>(
	left: fn(value: A): family(Sum.inl(A, B, value)),
	right: fn(value: B): family(Sum.inr(A, B, value)),
	value: A
): Eq(family(Sum.inl(A, B, value)), sumElim<A: A, B: B, family: family>(left, right, Sum.inl(A, B, value)), left(value))
```

### 示例：归约左注入上的依赖消去

```el
import { Sum, sumElim, sumElimBetaInl } from "el:mathematics/proof/sort-sum.el"
import { Eq, Type } from "el:language/proofs.el"
fn demo(A: Type(0), B: Type(0), F: fn(s: Sum(A, B)): Type(0), l: fn(a: A): F(Sum.inl(A, B, a)), r: fn(b: B): F(Sum.inr(A, B, b)), a: A): Eq(F(Sum.inl(A, B, a)), sumElim<A: A, B: B, family: F>(l, r, Sum.inl(A, B, a)), l(a)) =>
	sumElimBetaInl<A: A, B: B, family: F>(l, r, a)
```

## sumElimBetaInr {#api-7435fd5af722088b392d}

源码：`src/stdlib/mathematics/proof/sort-sum.el:86` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/sort-sum.el#L86)

依赖消去器在右注入上的 β 归约等式。

```el-signature
export fn sumElimBetaInr<A: Sort(u), B: Sort(v), family: fn(value: Sum(A, B)): Sort(w)>(
	left: fn(value: A): family(Sum.inl(A, B, value)),
	right: fn(value: B): family(Sum.inr(A, B, value)),
	value: B
): Eq(family(Sum.inr(A, B, value)), sumElim<A: A, B: B, family: family>(left, right, Sum.inr(A, B, value)), right(value))
```

### 示例：归约右注入上的依赖消去

```el
import { Sum, sumElim, sumElimBetaInr } from "el:mathematics/proof/sort-sum.el"
import { Eq, Type } from "el:language/proofs.el"
fn demo(A: Type(0), B: Type(0), F: fn(s: Sum(A, B)): Type(0), l: fn(a: A): F(Sum.inl(A, B, a)), r: fn(b: B): F(Sum.inr(A, B, b)), b: B): Eq(F(Sum.inr(A, B, b)), sumElim<A: A, B: B, family: F>(l, r, Sum.inr(A, B, b)), r(b)) =>
	sumElimBetaInr<A: A, B: B, family: F>(l, r, b)
```

## sumBetaInl {#api-e9b4decf1e90a58796db}

源码：`src/stdlib/mathematics/proof/sort-sum.el:101` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/sort-sum.el#L101)

余配对在左注入上的 β 归约等式。

```el-signature
export fn sumBetaInl<A: Sort(u), B: Sort(v), C: Sort(w)>(left: fn(value: A): C, right: fn(value: B): C, value: A): Eq(C, sumCopair<A: A, B: B, C: C>(left, right, Sum.inl(A, B, value)), left(value))
```

### 示例：归约左注入上的余配对

```el
import { Sum, sumBetaInl, sumCopair } from "el:mathematics/proof/sort-sum.el"
import { Eq, Type } from "el:language/proofs.el"
fn demo(A: Type(0), B: Type(0), C: Type(0), l: fn(a: A): C, r: fn(b: B): C, a: A): Eq(C, sumCopair<A: A, B: B, C: C>(l, r, Sum.inl(A, B, a)), l(a)) =>
	sumBetaInl<A: A, B: B, C: C>(l, r, a)
```

## sumBetaInr {#api-01e9d82cc1eacff11744}

源码：`src/stdlib/mathematics/proof/sort-sum.el:112` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/sort-sum.el#L112)

余配对在右注入上的 β 归约等式。

```el-signature
export fn sumBetaInr<A: Sort(u), B: Sort(v), C: Sort(w)>(left: fn(value: A): C, right: fn(value: B): C, value: B): Eq(C, sumCopair<A: A, B: B, C: C>(left, right, Sum.inr(A, B, value)), right(value))
```

### 示例：归约右注入上的余配对

```el
import { Sum, sumBetaInr, sumCopair } from "el:mathematics/proof/sort-sum.el"
import { Eq, Type } from "el:language/proofs.el"
fn demo(A: Type(0), B: Type(0), C: Type(0), l: fn(a: A): C, r: fn(b: B): C, b: B): Eq(C, sumCopair<A: A, B: B, C: C>(l, r, Sum.inr(A, B, b)), r(b)) =>
	sumBetaInr<A: A, B: B, C: C>(l, r, b)
```

## sumEta {#api-b362af2f90333e4d9c95}

源码：`src/stdlib/mathematics/proof/sort-sum.el:124` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/sort-sum.el#L124)

余积的 η 展开定理：以左右注入重构余配对得到原值。

```el-signature
export fn sumEta<A: Sort(u), B: Sort(v)>(value: Sum(A, B)): Eq(Sum(A, B),
	sumCopair<A: A, B: B, C: Sum(A, B)>(fn(payload: A): Sum(A, B) => Sum.inl(A, B, payload), fn(payload: B): Sum(A, B) => Sum.inr(A, B, payload), value), value)
```

### 示例：使用余积的 η 展开等式

```el
import { Sum, sumCopair, sumEta } from "el:mathematics/proof/sort-sum.el"
import { Eq, Type } from "el:language/proofs.el"
fn demo(A: Type(0), B: Type(0), s: Sum(A, B)): Eq(Sum(A, B), sumCopair<A: A, B: B, C: Sum(A, B)>(fn(a: A): Sum(A, B) => Sum.inl(A, B, a), fn(b: B): Sum(A, B) => Sum.inr(A, B, b), s), s) =>
	sumEta<A: A, B: B>(s)
```
