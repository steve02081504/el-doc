# language/proofs.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/language.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 证明内核原语 {#api-61171ddb609ecb13e078}

源码：`src/stdlib/language/proofs.el:2` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/language/proofs.el#L2)

提供 sort、依赖函数类型、命题相等、J 消去与通用商所需的语言原语；具体证明脚本由普通语法和证明库组合。

## Prop {#api-a376131941dc82f3eb3f}

源码：`src/stdlib/language/proofs.el:13` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/language/proofs.el#L13)

命题的 sort；命题类型中的证明由证明内核检查，不作为普通运行时数据使用。

```el-signature
export @builtin:qeth:proof:prop class Prop
```

### 示例：声明一个命题值

```el
import { Natural } from "el:mathematics/arithmetic/natural.el"
let proposition: Prop = Eq(Natural, Natural.zero(), Natural.zero())
```

## Type {#api-2c69e2f6858e85964893}

源码：`src/stdlib/language/proofs.el:21` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/language/proofs.el#L21)

表示给定 universe 层级的类型 sort。

```el-signature
export @builtin:qeth:proof:type fn Type(level): type
```

**返回类型**：[`type`](../../../../reference/language/types.md)

### 示例：在类型注解中使用 Type

```el
import { Type } from "el:language/proofs.el"
let naturalType: type = Type(0)
```

## Sort {#api-de9304750b330a6a92cf}

源码：`src/stdlib/language/proofs.el:29` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/language/proofs.el#L29)

表示包含 Prop（层级 0）与 Type(u)（层级 succ(u)）的统一宇宙 sort。

```el-signature
export @builtin:qeth:proof:sort fn Sort(level): type
```

**返回类型**：[`type`](../../../../reference/language/types.md)

### 示例：在类型注解中使用 Sort

```el
import { Sort } from "el:language/proofs.el"
let lowestSort: type = Sort(0)
```

## liftType {#api-6241f98beb4f0dd9297a}

源码：`src/stdlib/language/proofs.el:38` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/language/proofs.el#L38)

将类型 value : Type(u) 显式累计提升到更高宇宙层级 Type(level)。

```el-signature
export @builtin:qeth:proof:lift fn liftType(value: type, level): type
```

**返回类型**：[`type`](../../../../reference/language/types.md)

### 示例：将低层级类型提升到更高宇宙层级

```el
import { Type, liftType } from "el:language/proofs.el"
fn raised(A: Type(0)): type => liftType(A, 1)
```

## Pi {#api-5191335d0d35b7fcc859}

源码：`src/stdlib/language/proofs.el:46` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/language/proofs.el#L46)

构造依赖函数类型 Π(x: domain) -> family(x)；family 须为定义结果族的匿名函数。

```el-signature
export @builtin:qeth:proof:pi fn Pi(domain: type, family): type
```

**返回类型**：[`type`](../../../../reference/language/types.md)

### 示例：构造依赖函数类型

```el
import { Type, Pi } from "el:language/proofs.el"
fn dependentType(A: Type(0), B: fn(value: A): Type(0)): type => Pi(A, B)
```

## Eq {#api-d323fe4b5742a94294fc}

源码：`src/stdlib/language/proofs.el:59` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/language/proofs.el#L59)

构造载体类型上两个项相等的命题；载体参数明确指定被比较项的类型。

```el-signature
export @builtin:qeth:proof:eq fn Eq(carrier: type, left, right): type
```

**返回类型**：[`type`](../../../../reference/language/types.md)

**参数**：carrier 两端项的载体类型。

**参数**：left 等式左端。

**参数**：right 等式右端。

**返回值**：一个 Prop 命题类型。

### 示例：写出 Natural 上的反身等式

```el
import { Natural } from "el:mathematics/arithmetic/natural.el"
let same: type = Eq(Natural, Natural.zero(), Natural.zero())
```

## refl {#api-216f2c238f4488e3dbb6}

源码：`src/stdlib/language/proofs.el:69` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/language/proofs.el#L69)

为定义上相等的两端构造反身性证据；内核会检查载体与项的一致性。

```el-signature
export @builtin:qeth:proof:refl fn refl(carrier: type, value)
```

**参数**：carrier 被比较项的载体类型。

**参数**：value 同时作为等式两端的项。

### 示例：证明零与自身相等

```el
import { Natural } from "el:mathematics/arithmetic/natural.el"
fn zeroEqZero(): Eq(Natural, Natural.zero(), Natural.zero()) => prove { refl }
```

## J {#api-d0bb7d7a6062df40bf47}

源码：`src/stdlib/language/proofs.el:78` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/language/proofs.el#L78)

等式路径归纳（J 消去器）：在反身等式处提供基例，并沿等式证据将动机 motive 消去至右端点。

```el-signature
export @builtin:qeth:proof:j fn J(carrier: type, left, motive, base, right, equality)
```

### 示例：沿等式证据应用路径归纳

```el
import { Type, Eq, J } from "el:language/proofs.el"
fn transportAlongEq(A: Type(0), motive: fn(right: A, proof: Eq(A, left, right)): Type(0), left: A, right: A, base: motive(left, refl(A, left)), equality: Eq(A, left, right)): motive(right, equality) =>
	J(A, left, motive, base, right, equality)
```

## Quot {#api-8bef86b294ef2629c1c5}

源码：`src/stdlib/language/proofs.el:88` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/language/proofs.el#L88)

构造载体 carrier 按任意命题关系 relation 取商得到的商类型，保持 carrier 的宇宙层级。

```el-signature
export @builtin:qeth:proof:quot fn Quot(carrier: type, relation): type
```

**返回类型**：[`type`](../../../../reference/language/types.md)

### 示例：按等价关系构造商类型

```el
import { Prop, Type, Quot } from "el:language/proofs.el"
fn quotientType(A: Type(0), relation: fn(left: A, right: A): Prop): type => Quot(A, relation)
```

## quotMk {#api-ea47b5cc0e9df14e4b02}

源码：`src/stdlib/language/proofs.el:96` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/language/proofs.el#L96)

将载体元素 value 规范投射到商类型 Quot(carrier, relation) 中。

```el-signature
export @builtin:qeth:proof:quot:mk fn quotMk(carrier: type, relation, value)
```

### 示例：将代表元投射到商类型

```el
import { Prop, Type, Quot, quotMk } from "el:language/proofs.el"
fn project(A: Type(0), relation: fn(left: A, right: A): Prop, value: A): Quot(A, relation) => quotMk(A, relation, value)
```

## quotSound {#api-edb8d62445e7b79b6b81}

源码：`src/stdlib/language/proofs.el:105` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/language/proofs.el#L105)

商的可靠性规则：若两代表元满足关系 relation，则二者在商类型中的像相等。

```el-signature
export @builtin:qeth:proof:quot:sound fn quotSound(carrier: type, relation, left, right, evidence)
```

### 示例：由关系证据得出商类相等

```el
import { Prop, Type, Eq, Quot, quotMk, quotSound } from "el:language/proofs.el"
fn equalClasses(A: Type(0), relation: fn(left: A, right: A): Prop, left: A, right: A, evidence: relation(left, right)): Eq(Quot(A, relation), quotMk(A, relation, left), quotMk(A, relation, right)) =>
	quotSound(A, relation, left, right, evidence)
```

## quotLift {#api-dfc71c93631d45ee3e61}

源码：`src/stdlib/language/proofs.el:114` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/language/proofs.el#L114)

将尊重商关系的函数提升到商类型；在 quotMk(a) 上定义归约为 function(a)。

```el-signature
export @builtin:qeth:proof:quot:lift fn quotLift(carrier: type, relation, resultType, function, respects, value)
```

### 示例：将尊重关系的函数提升到商类型

```el
import { Prop, Type, Eq, Quot, quotLift } from "el:language/proofs.el"
fn liftOnQuot(A: Type(0), B: Type(0), relation: fn(left: A, right: A): Prop, function: fn(value: A): B, respects: fn(left: A, right: A, evidence: relation(left, right)): Eq(B, function(left), function(right)), value: Quot(A, relation)): B =>
	quotLift(A, relation, B, function, respects, value)
```

## quotInd {#api-062549cc4f4d5faa4fbe}

源码：`src/stdlib/language/proofs.el:123` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/language/proofs.el#L123)

商的命题归纳规则：对目标为 Prop 的动机，只需在所有代表元 quotMk(a) 处成立即可推知全商成立。

```el-signature
export @builtin:qeth:proof:quot:ind fn quotInd(carrier: type, relation, motive, branch, value)
```

### 示例：在商类型上按代表元做命题归纳

```el
import { Prop, Type, Quot, quotMk, quotInd } from "el:language/proofs.el"
fn proveOnQuot(A: Type(0), relation: fn(left: A, right: A): Prop, motive: fn(item: Quot(A, relation)): Prop, branch: fn(value: A): motive(quotMk(A, relation, value)), value: Quot(A, relation)): motive(value) =>
	quotInd(A, relation, motive, branch, value)
```
