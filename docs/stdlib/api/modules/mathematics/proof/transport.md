# mathematics/proof/transport.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/mathematics.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 等式路径与纤维搬运 {#api-4c74ae036f78eaf90173}

源码：`src/stdlib/mathematics/proof/transport.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/transport.el#L1)

提供 Sort 多态的等式逆、路径复合及其群胚定律，以及依赖纤维搬运 transport 与 Sigma 路径构造。

## pathInverse {#api-0e8311efaead89c2474b}

源码：`src/stdlib/mathematics/proof/transport.el:15` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/transport.el#L15)

等式路径求逆（对称性）。

```el-signature
export fn pathInverse<A: Sort(u)>(left: A, right: A, path: Eq(A, left, right)): Eq(A, right, left)
```

### 示例：对等式路径求逆

```el
import { pathInverse } from "el:mathematics/proof/transport.el"
import { Eq, Type } from "el:language/proofs.el"
fn demo(A: Type(0), a: A, b: A, p: Eq(A, a, b)): Eq(A, b, a) => pathInverse<A: A>(a, b, p)
```

## pathCompose {#api-d09f5d7b0f5b792fd74d}

源码：`src/stdlib/mathematics/proof/transport.el:26` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/transport.el#L26)

等式路径复合（传递性）。

```el-signature
export fn pathCompose<A: Sort(u)>(left: A, middle: A, right: A, first: Eq(A, left, middle), second: Eq(A, middle, right)): Eq(A, left, right)
```

### 示例：复合两条相邻的等式路径

```el
import { pathCompose } from "el:mathematics/proof/transport.el"
import { Eq, Type } from "el:language/proofs.el"
fn demo(A: Type(0), a: A, b: A, c: A, p: Eq(A, a, b), q: Eq(A, b, c)): Eq(A, a, c) =>
	pathCompose<A: A>(a, b, c, p, q)
```

## pathComposeUnitLeft {#api-4ab41a3ed7fca09bd449}

源码：`src/stdlib/mathematics/proof/transport.el:37` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/transport.el#L37)

路径复合左单位律：与左侧反身路径复合等于原路径。

```el-signature
export fn pathComposeUnitLeft<A: Sort(u)>(left: A, right: A, path: Eq(A, left, right)): Eq(Eq(A, left, right), pathCompose(left, left, right, refl(A, left), path), path)
```

### 示例：消去路径复合左侧的反身路径

```el
import { pathCompose, pathComposeUnitLeft } from "el:mathematics/proof/transport.el"
import { Eq, Type, refl } from "el:language/proofs.el"
fn demo(A: Type(0), a: A, b: A, p: Eq(A, a, b)): Eq(Eq(A, a, b), pathCompose<A: A>(a, a, b, refl(A, a), p), p) =>
	pathComposeUnitLeft<A: A>(a, b, p)
```

## pathComposeUnitRight {#api-0dde4d860973292b4bc4}

源码：`src/stdlib/mathematics/proof/transport.el:50` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/transport.el#L50)

路径复合右单位律：与右侧反身路径复合定义等价于原路径。

```el-signature
export fn pathComposeUnitRight<A: Sort(u)>(left: A, right: A, path: Eq(A, left, right)): Eq(Eq(A, left, right), pathCompose(left, right, right, path, refl(A, right)), path)
```

### 示例：消去路径复合右侧的反身路径

```el
import { pathCompose, pathComposeUnitRight } from "el:mathematics/proof/transport.el"
import { Eq, Type, refl } from "el:language/proofs.el"
fn demo(A: Type(0), a: A, b: A, p: Eq(A, a, b)): Eq(Eq(A, a, b), pathCompose<A: A>(a, b, b, p, refl(A, b)), p) =>
	pathComposeUnitRight<A: A>(a, b, p)
```

## pathComposeAssociative {#api-463eb83f32b81ade1ae2}

源码：`src/stdlib/mathematics/proof/transport.el:61` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/transport.el#L61)

路径复合结合律。

```el-signature
export fn pathComposeAssociative<A: Sort(u)>(
	first: A, second: A, third: A, fourth: A, firstPath: Eq(A, first, second), secondPath: Eq(A, second, third), thirdPath: Eq(A, third, fourth)
): Eq(Eq(A, first, fourth),
	pathCompose(first, third, fourth, pathCompose(first, second, third, firstPath, secondPath), thirdPath),
	pathCompose(first, second, fourth, firstPath, pathCompose(second, third, fourth, secondPath, thirdPath)))
```

### 示例：重组三条等式路径的复合括号

```el
import { pathCompose, pathComposeAssociative } from "el:mathematics/proof/transport.el"
import { Eq, Type } from "el:language/proofs.el"
fn demo(A: Type(0), a: A, b: A, c: A, d: A, p: Eq(A, a, b), q: Eq(A, b, c), r: Eq(A, c, d)): Eq(Eq(A, a, d), pathCompose<A: A>(a, c, d, pathCompose<A: A>(a, b, c, p, q), r), pathCompose<A: A>(a, b, d, p, pathCompose<A: A>(b, c, d, q, r))) =>
	pathComposeAssociative<A: A>(a, b, c, d, p, q, r)
```

## pathInverseLeft {#api-07c95c50367ed3849daa}

源码：`src/stdlib/mathematics/proof/transport.el:79` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/transport.el#L79)

路径与其逆路径复合得到左端点反身路径。

```el-signature
export fn pathInverseLeft<A: Sort(u)>(left: A, right: A, path: Eq(A, left, right)): Eq(Eq(A, left, left), pathCompose(left, right, left, path, pathInverse(left, right, path)), refl(A, left))
```

### 示例：化简路径与其逆路径的复合

```el
import { pathCompose, pathInverse, pathInverseLeft } from "el:mathematics/proof/transport.el"
import { Eq, Type, refl } from "el:language/proofs.el"
fn demo(A: Type(0), a: A, b: A, p: Eq(A, a, b)): Eq(Eq(A, a, a), pathCompose<A: A>(a, b, a, p, pathInverse<A: A>(a, b, p)), refl(A, a)) =>
	pathInverseLeft<A: A>(a, b, p)
```

## pathInverseRight {#api-83b3a518e047caaf6655}

源码：`src/stdlib/mathematics/proof/transport.el:92` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/transport.el#L92)

逆路径与原路径复合得到右端点反身路径。

```el-signature
export fn pathInverseRight<A: Sort(u)>(left: A, right: A, path: Eq(A, left, right)): Eq(Eq(A, right, right), pathCompose(right, left, right, pathInverse(left, right, path), path), refl(A, right))
```

### 示例：化简逆路径与原路径的复合

```el
import { pathCompose, pathInverse, pathInverseRight } from "el:mathematics/proof/transport.el"
import { Eq, Type, refl } from "el:language/proofs.el"
fn demo(A: Type(0), a: A, b: A, p: Eq(A, a, b)): Eq(Eq(A, b, b), pathCompose<A: A>(b, a, b, pathInverse<A: A>(a, b, p), p), refl(A, b)) =>
	pathInverseRight<A: A>(a, b, p)
```

## transport {#api-8d1c3aeca1df63890fe7}

源码：`src/stdlib/mathematics/proof/transport.el:106` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/transport.el#L106)

沿等式路径将依赖族在左端点处的元素搬运至右端点。

```el-signature
export fn transport<A: Sort(u), family: fn(value: A): Sort(v)>(left: A, right: A, path: Eq(A, left, right), value: family(left)): family(right)
```

### 示例：沿等式路径搬运依赖族元素

```el
import { transport } from "el:mathematics/proof/transport.el"
import { Eq, Type } from "el:language/proofs.el"
fn demo(A: Type(0), F: fn(x: A): Type(0), a: A, b: A, p: Eq(A, a, b), v: F(a)): F(b) =>
	transport<A: A, family: F>(a, b, p, v)
```

## transportRefl {#api-f8a358dc66615c0d073d}

源码：`src/stdlib/mathematics/proof/transport.el:117` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/transport.el#L117)

沿反身路径搬运定义等价于恒等映射。

```el-signature
export fn transportRefl<A: Sort(u), family: fn(value: A): Sort(v)>(at: A, value: family(at)): Eq(family(at), transport<A: A, family: family>(at, at, refl(A, at), value), value)
```

### 示例：化简沿反身路径的纤维搬运

```el
import { transport, transportRefl } from "el:mathematics/proof/transport.el"
import { Eq, Type, refl } from "el:language/proofs.el"
fn demo(A: Type(0), F: fn(x: A): Type(0), a: A, v: F(a)): Eq(F(a), transport<A: A, family: F>(a, a, refl(A, a), v), v) =>
	transportRefl<A: A, family: F>(a, v)
```

## transportCompose {#api-0aa2a57c32dd3bed979d}

源码：`src/stdlib/mathematics/proof/transport.el:128` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/transport.el#L128)

沿复合路径搬运等于依次沿两条路径搬运。

```el-signature
export fn transportCompose<A: Sort(u), family: fn(value: A): Sort(v)>(
	left: A, middle: A, right: A, first: Eq(A, left, middle), second: Eq(A, middle, right), value: family(left)
): Eq(family(right),
	transport<A: A, family: family>(left, right, pathCompose(left, middle, right, first, second), value),
	transport<A: A, family: family>(middle, right, second, transport<A: A, family: family>(left, middle, first, value)))
```

### 示例：拆分沿复合路径的纤维搬运

```el
import { pathCompose, transport, transportCompose } from "el:mathematics/proof/transport.el"
import { Eq, Type } from "el:language/proofs.el"
fn demo(A: Type(0), F: fn(x: A): Type(0), a: A, b: A, c: A, p: Eq(A, a, b), q: Eq(A, b, c), v: F(a)): Eq(F(c), transport<A: A, family: F>(a, c, pathCompose<A: A>(a, b, c, p, q), v), transport<A: A, family: F>(b, c, q, transport<A: A, family: F>(a, b, p, v))) =>
	transportCompose<A: A, family: F>(a, b, c, p, q, v)
```

## transportInverseLeft {#api-7411281ea6ebf623691d}

源码：`src/stdlib/mathematics/proof/transport.el:146` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/transport.el#L146)

先沿路径搬运再沿逆路径搬运回到原值。

```el-signature
export fn transportInverseLeft<A: Sort(u), family: fn(value: A): Sort(v)>(left: A, right: A, path: Eq(A, left, right), value: family(left)): Eq(family(left), transport<A: A, family: family>(right, left, pathInverse(left, right, path), transport<A: A, family: family>(left, right, path, value)), value)
```

### 示例：化简正向再逆向的纤维搬运

```el
import { pathInverse, transport, transportInverseLeft } from "el:mathematics/proof/transport.el"
import { Eq, Type } from "el:language/proofs.el"
fn demo(A: Type(0), F: fn(x: A): Type(0), a: A, b: A, p: Eq(A, a, b), v: F(a)): Eq(F(a), transport<A: A, family: F>(b, a, pathInverse<A: A>(a, b, p), transport<A: A, family: F>(a, b, p, v)), v) =>
	transportInverseLeft<A: A, family: F>(a, b, p, v)
```

## transportInverseRight {#api-f99aa12faf0b969916f9}

源码：`src/stdlib/mathematics/proof/transport.el:160` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/transport.el#L160)

先沿逆路径搬运再沿原路径搬运回到原值。

```el-signature
export fn transportInverseRight<A: Sort(u), family: fn(value: A): Sort(v)>(left: A, right: A, path: Eq(A, left, right), value: family(right)): Eq(family(right), transport<A: A, family: family>(left, right, path, transport<A: A, family: family>(right, left, pathInverse(left, right, path), value)), value)
```

### 示例：化简逆向再正向的纤维搬运

```el
import { pathInverse, transport, transportInverseRight } from "el:mathematics/proof/transport.el"
import { Eq, Type } from "el:language/proofs.el"
fn demo(A: Type(0), F: fn(x: A): Type(0), a: A, b: A, p: Eq(A, a, b), v: F(b)): Eq(F(b), transport<A: A, family: F>(a, b, p, transport<A: A, family: F>(b, a, pathInverse<A: A>(a, b, p), v)), v) =>
	transportInverseRight<A: A, family: F>(a, b, p, v)
```

## sigmaTransportPath {#api-d2b34f4570a486d01ee9}

源码：`src/stdlib/mathematics/proof/transport.el:174` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/transport.el#L174)

沿基路径搬运纤维分量即可构造对应 Sigma 依赖对之间的等式。

```el-signature
export fn sigmaTransportPath<A: Sort(u), family: fn(value: A): Sort(v)>(left: A, right: A, path: Eq(A, left, right), value: family(left)): Eq(Sigma(A, family), Sigma.pair(A, family, left, value), Sigma.pair(A, family, right, transport<A: A, family: family>(left, right, path, value)))
```

### 示例：沿基路径构造 Sigma 依赖对的等式

```el
import { sigmaTransportPath, transport } from "el:mathematics/proof/transport.el"
import { Sigma } from "el:mathematics/proof/foundations.el"
import { Eq, Type } from "el:language/proofs.el"
fn demo(A: Type(0), F: fn(x: A): Type(0), a: A, b: A, p: Eq(A, a, b), v: F(a)): Eq(Sigma(A, F), Sigma.pair(A, F, a, v), Sigma.pair(A, F, b, transport<A: A, family: F>(a, b, p, v))) =>
	sigmaTransportPath<A: A, family: F>(a, b, p, v)
```
