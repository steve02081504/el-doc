# mathematics/proof/sort-product.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/mathematics.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 跨层级积类型 {#api-a56579b9aa6fc208042e}

源码：`src/stdlib/mathematics/proof/sort-product.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/sort-product.el#L1)

将非依赖二元积 Prod 定义为常纤维的 Sigma，并提供构造、投影、η 展开与二元同余定理。

## Prod {#api-3f50cc8e3bd1d29c3362}

源码：`src/stdlib/mathematics/proof/sort-product.el:16` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/sort-product.el#L16)

任意层级 Sort(u) 与 Sort(v) 之间的二元积类型。

```el-signature
export fn Prod(A: Sort(u), B: Sort(v)): Sort(max(1, max(u, v)))
```

**返回类型**：[`Sort`](../../language/proofs.md#api-de9304750b330a6a92cf)(`max`(1, `max`(`u`, `v`)))

未解析：`max`、`u`、`v`

### 示例：声明二元积类型上的函数

```el
import { Prod } from "el:mathematics/proof/sort-product.el"
import { Type } from "el:language/proofs.el"
fn keep(A: Type(0), B: Type(0), pair: Prod(A, B)): Prod(A, B) => pair
```

## prodMake {#api-f7ba1a058c254d19127c}

源码：`src/stdlib/mathematics/proof/sort-product.el:26` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/sort-product.el#L26)

由两个分量构造 Prod(A, B) 的有序对。

```el-signature
export fn prodMake<A: Sort(u), B: Sort(v)>(first: A, second: B): Prod(A, B)
```

### 示例：构造 Prod 有序对

```el
import { Prod, prodMake } from "el:mathematics/proof/sort-product.el"
import { Type } from "el:language/proofs.el"
fn demo(A: Type(0), B: Type(0), a: A, b: B): Prod(A, B) => prodMake<A: A, B: B>(a, b)
```

## prodFst {#api-eb8e8b87446403b0f943}

源码：`src/stdlib/mathematics/proof/sort-product.el:36` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/sort-product.el#L36)

取出二元积的第一分量。

```el-signature
export fn prodFst<A: Sort(u), B: Sort(v)>(pair: Prod(A, B)): A
```

### 示例：读取二元积第一分量

```el
import { Prod, prodFst } from "el:mathematics/proof/sort-product.el"
import { Type } from "el:language/proofs.el"
fn demo(A: Type(0), B: Type(0), pair: Prod(A, B)): A => prodFst<A: A, B: B>(pair)
```

## prodSnd {#api-7ccf5f3193e6980197c5}

源码：`src/stdlib/mathematics/proof/sort-product.el:45` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/sort-product.el#L45)

取出二元积的第二分量。

```el-signature
export fn prodSnd<A: Sort(u), B: Sort(v)>(pair: Prod(A, B)): B
```

### 示例：读取二元积第二分量

```el
import { Prod, prodSnd } from "el:mathematics/proof/sort-product.el"
import { Type } from "el:language/proofs.el"
fn demo(A: Type(0), B: Type(0), pair: Prod(A, B)): B => prodSnd<A: A, B: B>(pair)
```

## prodEta {#api-4e78469d521a13b3ddd2}

源码：`src/stdlib/mathematics/proof/sort-product.el:55` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/sort-product.el#L55)

二元积的 η 展开定理：由两投影重新装配的对等于原对。

```el-signature
export fn prodEta<A: Sort(u), B: Sort(v)>(pair: Prod(A, B)): Eq(prodMake<A: A, B: B>(prodFst<A: A, B: B>(pair), prodSnd<A: A, B: B>(pair)), pair)
```

### 示例：使用二元积 η 展开等式

```el
import { Prod, prodEta, prodFst, prodMake, prodSnd } from "el:mathematics/proof/sort-product.el"
import { Eq, Type } from "el:language/proofs.el"
fn demo(A: Type(0), B: Type(0), pair: Prod(A, B)): Eq(Prod(A, B), prodMake<A: A, B: B>(prodFst<A: A, B: B>(pair), prodSnd<A: A, B: B>(pair)), pair) =>
	prodEta<A: A, B: B>(pair)
```

## prodCongr {#api-5303b19beb9ee0ee357c}

源码：`src/stdlib/mathematics/proof/sort-product.el:67` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/sort-product.el#L67)

二元积构造的同余性：两分量分别相等则构造出的对相等。

```el-signature
export fn prodCongr<A: Sort(u), B: Sort(v)>(first: A, firstOther: A, second: B, secondOther: B, firstPath: Eq(first, firstOther), secondPath: Eq(second, secondOther)): Eq(prodMake<A: A, B: B>(first, second), prodMake<A: A, B: B>(firstOther, secondOther))
```

### 示例：由两分量相等推出有序对相等

```el
import { Prod, prodCongr, prodMake } from "el:mathematics/proof/sort-product.el"
import { Eq, Type } from "el:language/proofs.el"
fn demo(A: Type(0), B: Type(0), a1: A, a2: A, b1: B, b2: B, eqA: Eq(A, a1, a2), eqB: Eq(B, b1, b2)): Eq(Prod(A, B), prodMake<A: A, B: B>(a1, b1), prodMake<A: A, B: B>(a2, b2)) =>
	prodCongr<A: A, B: B>(a1, a2, b1, b2, eqA, eqB)
```
