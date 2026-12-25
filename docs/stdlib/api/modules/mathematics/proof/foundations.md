# mathematics/proof/foundations.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/mathematics.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 证明基础构造 {#api-8b384191d9cf4048ea5c}

源码：`src/stdlib/mathematics/proof/foundations.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/foundations.el#L1)

以普通 EL 源码定义依赖对 Sigma、可达性 Acc、良基递归 wfRec、依赖函数类型、同余与派生的函数外延性 funext。

## Sigma {#api-21d7adfaa9d79da0b64f}

源码：`src/stdlib/mathematics/proof/foundations.el:16` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/foundations.el#L16)

跨层级的依赖对数据类型，第二分量类型依赖于第一分量的值。

```el-signature
export data Sigma<A: Sort(u), B: fn(value: A): Sort(v)>: Sort(max(1, max(u, v)))
```

**返回类型**：[`Sort`](../../language/proofs.md#api-de9304750b330a6a92cf)(`v`)>: [`Sort`](../../language/proofs.md#api-de9304750b330a6a92cf)(`max`(1, `max`(`u`, `v`)))

未解析：`v`、`max`、`u`

### 示例：构造依赖对 Sigma

```el
import { Sigma } from "el:mathematics/proof/foundations.el"
import { Type } from "el:language/proofs.el"
fn demo(A: Type(0), B: fn(value: A): Type(0), first: A, second: B(first)): Sigma(A, B) =>
	Sigma.pair(A, B, first, second)
```

## Acc {#api-392b1fd488486c4037dc}

源码：`src/stdlib/mathematics/proof/foundations.el:28` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/foundations.el#L28)

关系可达性归纳命题：当所有严格前驱皆可达时，当前元素可达。

```el-signature
export data Acc<A: Sort(u), relation: fn(smaller: A, larger: A): Prop>(value: A): Prop
```

**返回类型**：[`Prop`](../../language/proofs.md#api-a376131941dc82f3eb3f)>(value: `A`): [`Prop`](../../language/proofs.md#api-a376131941dc82f3eb3f)

未解析：`A`

### 示例：引入关系可达性证据

```el
import { Acc } from "el:mathematics/proof/foundations.el"
import { Prop, Type } from "el:language/proofs.el"
fn demo(A: Type(0), relation: fn(smaller: A, larger: A): Prop, value: A, below: fn(smaller: A, related: relation(smaller, value)): Acc(A, relation, smaller)): Acc(A, relation, value) =>
	Acc.intro(A, relation, value, below)
```

## wfRec {#api-f672002ed18b5595d991}

源码：`src/stdlib/mathematics/proof/foundations.el:40` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/foundations.el#L40)

沿可达性证据执行良基递归，将递归调用规约为 Acc 的结构消去。

```el-signature
export fn wfRec<A: Sort(u), relation: fn(smaller: A, larger: A): Prop, family: fn(value: A): Sort(v)>(
	step: fn(value: A, smaller: fn(child: A, related: relation(child, value)): family(child)): family(value),
	value: A, accessible: Acc(A, relation, value)
): family(value)
```

### 示例：沿可达性证据执行良基递归

```el
import { Acc, wfRec } from "el:mathematics/proof/foundations.el"
import { Prop, Type } from "el:language/proofs.el"
fn demo(A: Type(0), relation: fn(smaller: A, larger: A): Prop, family: fn(value: A): Type(0), step: fn(value: A, smaller: fn(child: A, related: relation(child, value)): family(child)): family(value), value: A, accessible: Acc(A, relation, value)): family(value) =>
	wfRec<A: A, relation: relation, family: family>(step, value, accessible)
```

## functionType {#api-757c54d6342db3c9b8e8}

源码：`src/stdlib/mathematics/proof/foundations.el:55` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/foundations.el#L55)

构造依赖函数类型 Π(value: A) -> family(value)。

```el-signature
export fn functionType(A: Sort(u), family: fn(value: A): Sort(v)): Sort(imax(u, v))
```

**返回类型**：[`Sort`](../../language/proofs.md#api-de9304750b330a6a92cf)(`imax`(`u`, `v`))

未解析：`imax`、`u`、`v`

### 示例：构造依赖函数类型

```el
import { functionType } from "el:mathematics/proof/foundations.el"
import { Type } from "el:language/proofs.el"
fn demo(A: Type(0), family: fn(value: A): Type(0)): Type(0) => functionType(A, family)
```

## congrArg {#api-3300f5fe43c0744aeeac}

源码：`src/stdlib/mathematics/proof/foundations.el:66` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/foundations.el#L66)

跨层级一元同余：由两参数相等得出函数应用结果相等。

```el-signature
export fn congrArg<A: Sort(u), B: Sort(v)>(function: A -> B, left: A, right: A, equality: Eq(left, right)): Eq(function(left), function(right))
```

### 示例：对相等参数应用同一函数

```el
import { congrArg } from "el:mathematics/proof/foundations.el"
import { Type, Eq } from "el:language/proofs.el"
fn demo(A: Type(0), B: Type(0), function: A -> B, left: A, right: A, equality: Eq(left, right)): Eq(function(left), function(right)) =>
	congrArg<A: A, B: B>(function, left, right, equality)
```

## funext {#api-7eee9b21a0698b95f55f}

源码：`src/stdlib/mathematics/proof/foundations.el:78` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/foundations.el#L78)

依赖函数外延性：逐点相等的两个依赖函数相等；由商规则与函数 η 导出，不依赖额外公理。

```el-signature
export fn funext<A: Sort(u), family: fn(value: A): Sort(v)>(
	left: fn(value: A): family(value), right: fn(value: A): family(value),
	pointwise: fn(value: A): Eq(left(value), right(value))
): Eq(left, right)
```

### 示例：由逐点相等导出依赖函数相等

```el
import { funext } from "el:mathematics/proof/foundations.el"
import { Type, Eq } from "el:language/proofs.el"
fn demo(A: Type(0), family: fn(value: A): Type(0), left: fn(value: A): family(value), right: fn(value: A): family(value), pointwise: fn(value: A): Eq(left(value), right(value))): Eq(left, right) =>
	funext<A: A, family: family>(left, right, pointwise)
```
