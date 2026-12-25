# mathematics/proof/termination.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/mathematics.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 良基关系与测度递归 {#api-de4fac9b161527cc746b}

源码：`src/stdlib/mathematics/proof/termination.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/termination.el#L1)

定义良基性 WellFounded、子关系可达性限制，以及沿测度映射拉回的良基递归组合子。

## WellFounded {#api-48cf260e94f2c3d7d9b0}

源码：`src/stdlib/mathematics/proof/termination.el:17` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/termination.el#L17)

断言载体 A 上的二元关系良基，即每个元素都满足可达性 Acc。

```el-signature
export fn WellFounded<A: Sort(u)>(relation: fn(smaller: A, larger: A): Prop): Prop
```

### 示例：从良基性取出某元素的可达性证据

```el
import { WellFounded } from "el:mathematics/proof/termination.el"
import { Acc } from "el:mathematics/proof/foundations.el"
import { Prop, Type } from "el:language/proofs.el"
fn access(A: Type(0), rel: fn(x: A, y: A): Prop, wf: WellFounded<A: A>(rel), a: A): Acc(A, rel, a) => wf(a)
```

## restrictAccessibility {#api-6049d7af1e05f5164729}

源码：`src/stdlib/mathematics/proof/termination.el:30` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/termination.el#L30)

若 subrelation 包含于 relation，则 relation 下的可达性自动保持为 subrelation 下的可达性。

```el-signature
export fn restrictAccessibility<A: Sort(u), relation: fn(smaller: A, larger: A): Prop, subrelation: fn(smaller: A, larger: A): Prop, value: A>(
	included: fn(smaller: A, larger: A, related: subrelation(smaller, larger)): relation(smaller, larger),
	accessible: Acc(A, relation, value)
): Acc(A, subrelation, value)
```

### 示例：将可达性证据限制到子关系

```el
import { restrictAccessibility } from "el:mathematics/proof/termination.el"
import { Acc } from "el:mathematics/proof/foundations.el"
import { Prop, Type } from "el:language/proofs.el"
fn demo(A: Type(0), rel: fn(x: A, y: A): Prop, sub: fn(x: A, y: A): Prop, inc: fn(x: A, y: A, h: sub(x, y)): rel(x, y), a: A, acc: Acc(A, rel, a)): Acc(A, sub, a) =>
	restrictAccessibility<A: A, relation: rel, subrelation: sub, value: a>(inc, acc)
```

## inverseImageRelation {#api-a1fae4840399f356cc07}

源码：`src/stdlib/mathematics/proof/termination.el:47` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/termination.el#L47)

沿测度函数 measure 将目标载体上的二元关系拉回至源载体。

```el-signature
export fn inverseImageRelation<A: Sort(u), B: Sort(v), relation: fn(smaller: B, larger: B): Prop, measure: fn(value: A): B>(smaller: A, larger: A): Prop
```

### 示例：沿测度函数拉回目标上的二元关系

```el
import { inverseImageRelation } from "el:mathematics/proof/termination.el"
import { Prop, Type } from "el:language/proofs.el"
fn pulled(A: Type(0), B: Type(0), rel: fn(x: B, y: B): Prop, m: fn(a: A): B, x: A, y: A): Prop =>
	inverseImageRelation<A: A, B: B, relation: rel, measure: m>(x, y)
```

## inverseImageAccessibility {#api-5fe756f1b5a9330826ce}

源码：`src/stdlib/mathematics/proof/termination.el:60` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/termination.el#L60)

由目标载体中 index 的可达性导出任意满足 measure(value) = index 的前像在拉回关系下的可达性。

```el-signature
export fn inverseImageAccessibility<A: Sort(u), B: Sort(v), relation: fn(smaller: B, larger: B): Prop, measure: fn(value: A): B, index: B>(
	accessible: Acc(B, relation, index), value: A, at: Eq(B, measure(value), index)
): Acc(A, inverseImageRelation<A: A, B: B, relation: relation, measure: measure>, value)
```

### 示例：由目标元素的可达性导出前像在拉回关系下的可达性

```el
import { inverseImageAccessibility, inverseImageRelation } from "el:mathematics/proof/termination.el"
import { Acc } from "el:mathematics/proof/foundations.el"
import { Eq, Prop, Type } from "el:language/proofs.el"
fn demo(A: Type(0), B: Type(0), rel: fn(x: B, y: B): Prop, m: fn(a: A): B, b: B, acc: Acc(B, rel, b), a: A, at: Eq(B, m(a), b)): Acc(A, inverseImageRelation<A: A, B: B, relation: rel, measure: m>, a) =>
	inverseImageAccessibility<A: A, B: B, relation: rel, measure: m, index: b>(acc, a, at)
```

## wellFoundedInverseImage {#api-ab6a1ff5f165e7a5deb0}

源码：`src/stdlib/mathematics/proof/termination.el:81` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/termination.el#L81)

良基关系沿任意测度函数拉回后仍为良基关系。

```el-signature
export fn wellFoundedInverseImage<A: Sort(u), B: Sort(v), relation: fn(smaller: B, larger: B): Prop, measure: fn(value: A): B>(
	wellFounded: WellFounded<A: B>(relation)
): WellFounded<A: A>(inverseImageRelation<A: A, B: B, relation: relation, measure: measure>)
```

### 示例：将良基性沿测度函数拉回至源载体

```el
import { WellFounded, inverseImageRelation, wellFoundedInverseImage } from "el:mathematics/proof/termination.el"
import { Prop, Type } from "el:language/proofs.el"
fn demo(A: Type(0), B: Type(0), rel: fn(x: B, y: B): Prop, m: fn(a: A): B, wf: WellFounded<A: B>(rel)): WellFounded<A: A>(inverseImageRelation<A: A, B: B, relation: rel, measure: m>) =>
	wellFoundedInverseImage<A: A, B: B, relation: rel, measure: m>(wf)
```

## wfByMeasure {#api-2b2d0bbaeedc77f14038}

源码：`src/stdlib/mathematics/proof/termination.el:95` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/termination.el#L95)

依据目标载体上的良基关系与测度函数执行良基递归。

```el-signature
export fn wfByMeasure<A: Sort(u), B: Sort(v), relation: fn(smaller: B, larger: B): Prop, measure: fn(value: A): B, family: fn(value: A): Sort(w)>(
	wellFounded: WellFounded<A: B>(relation),
	step: fn(value: A, smaller: fn(child: A, related: relation(measure(child), measure(value))): family(child)): family(value),
	value: A
): family(value)
```

### 示例：按测度函数执行良基递归

```el
import { WellFounded, wfByMeasure } from "el:mathematics/proof/termination.el"
import { Prop, Type } from "el:language/proofs.el"
fn demo(A: Type(0), B: Type(0), rel: fn(x: B, y: B): Prop, m: fn(a: A): B, F: fn(a: A): Type(0), wf: WellFounded<A: B>(rel), step: fn(a: A, rec: fn(c: A, h: rel(m(c), m(a))): F(c)): F(a), a: A): F(a) =>
	wfByMeasure<A: A, B: B, relation: rel, measure: m, family: F>(wf, step, a)
```
