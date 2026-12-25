# mathematics/proof/quotients/representative.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../../categories/mathematics.md) · [模块索引](../../../../modules.md) · [符号索引](../../../../symbols.md)

## 商代表元选取 {#api-819d22372ba2d0b2bd05}

源码：`src/stdlib/mathematics/proof/quotients/representative.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/quotients/representative.el#L1)

由商归纳建立代表元纤维非空性，再通过显式选择公理构造商的截面及其单射性证明。

## QuotRepresentative {#api-a3e79158725620a17477}

源码：`src/stdlib/mathematics/proof/quotients/representative.el:20` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/quotients/representative.el#L20)

某个商类的代表元依赖对类型：包含原载体元素及其映回该商类的等式证据。

```el-signature
export fn QuotRepresentative<A: Sort(u), relation: fn(left: A, right: A): Prop>(value: Quot(A, relation)): Sort(max(1, u))
```

### 示例：为商类构造代表元依赖对

```el
import { QuotRepresentative } from "el:mathematics/proof/quotients/representative.el"
import { Sigma } from "el:mathematics/proof/foundations.el"
import { Eq, Prop, Quot, Type, quotMk, refl } from "el:language/proofs.el"
fn demo(A: Type(0), rel: fn(x: A, y: A): Prop, a: A): QuotRepresentative<A: A, relation: rel>(quotMk(A, rel, a)) =>
	Sigma.pair(A, fn(x: A): Prop => Eq(Quot(A, rel), quotMk(A, rel, x), quotMk(A, rel, a)), a, refl(Quot(A, rel), quotMk(A, rel, a)))
```

## quotRepresentativeNonempty {#api-6bcac5f287522aef4bea}

源码：`src/stdlib/mathematics/proof/quotients/representative.el:32` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/quotients/representative.el#L32)

构造性证明任意商类的代表元纤维非空。

```el-signature
export fn quotRepresentativeNonempty<A: Sort(u), relation: fn(left: A, right: A): Prop>(value: Quot(A, relation)): Nonempty(QuotRepresentative<A: A, relation: relation>(value))
```

### 示例：证明任意商类存在代表元

```el
import { QuotRepresentative, quotRepresentativeNonempty } from "el:mathematics/proof/quotients/representative.el"
import { Nonempty } from "el:mathematics/proof/classical.el"
import { Prop, Quot, Type } from "el:language/proofs.el"
fn demo(A: Type(0), rel: fn(x: A, y: A): Prop, q: Quot(A, rel)): Nonempty(QuotRepresentative<A: A, relation: rel>(q)) =>
	quotRepresentativeNonempty<A: A, relation: rel>(q)
```

## quotRepresentativePair {#api-7aa17911a1820590e9f3}

源码：`src/stdlib/mathematics/proof/quotients/representative.el:50` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/quotients/representative.el#L50)

由选择公理为商类选出代表元及其可靠等式对。

```el-signature
export fn quotRepresentativePair<A: Sort(u), relation: fn(left: A, right: A): Prop>(value: Quot(A, relation)): QuotRepresentative<A: A, relation: relation>(value)
```

### 示例：为商类选出代表元及等式证据对

```el
import { QuotRepresentative, quotRepresentativePair } from "el:mathematics/proof/quotients/representative.el"
import { Prop, Quot, Type } from "el:language/proofs.el"
fn demo(A: Type(0), rel: fn(x: A, y: A): Prop, q: Quot(A, rel)): QuotRepresentative<A: A, relation: rel>(q) =>
	quotRepresentativePair<A: A, relation: rel>(q)
```

## quotRepresentative {#api-d605fbaa412687a559b0}

源码：`src/stdlib/mathematics/proof/quotients/representative.el:61` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/quotients/representative.el#L61)

为商类选出一个代表元；显式依赖选择公理。

```el-signature
export fn quotRepresentative<A: Sort(u), relation: fn(left: A, right: A): Prop>(value: Quot(A, relation)): A
```

### 示例：为商类选取一个代表元

```el
import { quotRepresentative } from "el:mathematics/proof/quotients/representative.el"
import { Prop, Quot, Type } from "el:language/proofs.el"
fn demo(A: Type(0), rel: fn(x: A, y: A): Prop, q: Quot(A, rel)): A =>
	quotRepresentative<A: A, relation: rel>(q)
```

## quotRepresentativeSound {#api-85be70d423a3108d5ec8}

源码：`src/stdlib/mathematics/proof/quotients/representative.el:72` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/quotients/representative.el#L72)

证明选出的代表元经 quotMk 映回原商类。

```el-signature
export fn quotRepresentativeSound<A: Sort(u), relation: fn(left: A, right: A): Prop>(value: Quot(A, relation)):
```

### 示例：获取选中代表元映回原商类的等式

```el
import { quotRepresentative, quotRepresentativeSound } from "el:mathematics/proof/quotients/representative.el"
import { Eq, Prop, Quot, Type, quotMk } from "el:language/proofs.el"
fn demo(A: Type(0), rel: fn(x: A, y: A): Prop, q: Quot(A, rel)): Eq(Quot(A, rel), quotMk(A, rel, quotRepresentative<A: A, relation: rel>(q)), q) =>
	quotRepresentativeSound<A: A, relation: rel>(q)
```

## quotRepresentativeInjective {#api-b9f6ad971a392a65e607}

源码：`src/stdlib/mathematics/proof/quotients/representative.el:84` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/quotients/representative.el#L84)

若两个商类选出相同的代表元，则两个商类相等。

```el-signature
export fn quotRepresentativeInjective<A: Sort(u), relation: fn(left: A, right: A): Prop>(
	left: Quot(A, relation), right: Quot(A, relation),
	same: Eq(A, quotRepresentative<A: A, relation: relation>(left), quotRepresentative<A: A, relation: relation>(right))
): Eq(Quot(A, relation), left, right)
```

### 示例：由选中代表元相等推出两商类相等

```el
import { quotRepresentative, quotRepresentativeInjective } from "el:mathematics/proof/quotients/representative.el"
import { Eq, Prop, Quot, Type } from "el:language/proofs.el"
fn demo(A: Type(0), rel: fn(x: A, y: A): Prop, x: Quot(A, rel), y: Quot(A, rel), same: Eq(A, quotRepresentative<A: A, relation: rel>(x), quotRepresentative<A: A, relation: rel>(y))): Eq(Quot(A, rel), x, y) =>
	quotRepresentativeInjective<A: A, relation: rel>(x, y, same)
```
