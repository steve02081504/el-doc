# mathematics/proof/existence.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/mathematics.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 命题存在量词 {#api-0e3561f0da4ed86f0e15}

源码：`src/stdlib/mathematics/proof/existence.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/existence.el#L1)

定义跨层级载体上的存在命题 Exists 及其引入、消去与映射规则。

## Exists {#api-2694134c65452d439534}

源码：`src/stdlib/mathematics/proof/existence.el:17` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/existence.el#L17)

存在量化命题，断言载体 A 中存在满足谓词 predicate 的见证。

```el-signature
export data Exists<A: Sort(u), predicate: fn(value: A): Prop>: Prop
```

**返回类型**：[`Prop`](../../language/proofs.md#api-a376131941dc82f3eb3f)>: [`Prop`](../../language/proofs.md#api-a376131941dc82f3eb3f)

### 示例：用见证与证据构造存在命题

```el
import { Exists } from "el:mathematics/proof/existence.el"
import { Prop, Type } from "el:language/proofs.el"
fn demo(A: Type(0), predicate: fn(value: A): Prop, witness: A, evidence: predicate(witness)): Exists(A, predicate) =>
	Exists.intro(A, predicate, witness, evidence)
```

## exists_intro {#api-db703ea974486e3cdbe2}

源码：`src/stdlib/mathematics/proof/existence.el:29` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/existence.el#L29)

由具体见证与满足谓词的证据构造存在命题证据。

```el-signature
export fn exists_intro(A: Sort(u), predicate: fn(value: A): Prop, witness: A, evidence: predicate(witness)): Exists(A, predicate)
```

**返回类型**：[`Exists`](existence.md#api-2694134c65452d439534)(`A`, `predicate`)

未解析：`A`、`predicate`

### 示例：引入存在命题证据

```el
import { Exists, exists_intro } from "el:mathematics/proof/existence.el"
import { Prop, Type } from "el:language/proofs.el"
fn demo(A: Type(0), predicate: fn(value: A): Prop, witness: A, evidence: predicate(witness)): Exists(A, predicate) =>
	exists_intro(A, predicate, witness, evidence)
```

## exists_elim {#api-aba50860d7e654b06c8a}

源码：`src/stdlib/mathematics/proof/existence.el:40` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/existence.el#L40)

向目标命题消去存在证据，在分支中获得见证及其性质证据。

```el-signature
export fn exists_elim(
	A: Sort(u), predicate: fn(value: A): Prop, result: Prop,
	existence: Exists(A, predicate), branch: fn(witness: A, evidence: predicate(witness)): result
): result
```

**返回类型**：`result`

未解析：`result`

### 示例：消去存在命题得到目标命题

```el
import { Exists, exists_elim } from "el:mathematics/proof/existence.el"
import { Prop, Type } from "el:language/proofs.el"
fn demo(A: Type(0), predicate: fn(value: A): Prop, result: Prop, existence: Exists(A, predicate), branch: fn(witness: A, evidence: predicate(witness)): result): result =>
	exists_elim(A, predicate, result, existence, branch)
```

## exists_map {#api-1cbedcc08ef13fccdd9f}

源码：`src/stdlib/mathematics/proof/existence.el:55` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/existence.el#L55)

沿保持谓词的映射将存在见证从载体 A 推送到载体 B。

```el-signature
export fn exists_map(
	A: Sort(u), B: Sort(v), source: fn(value: A): Prop, target: fn(value: B): Prop,
	function: fn(value: A): B, preserves: fn(value: A, evidence: source(value)): target(function(value)),
	existence: Exists(A, source)
): Exists(B, target)
```

**返回类型**：[`Exists`](existence.md#api-2694134c65452d439534)(`B`, `target`)

未解析：`B`、`target`

### 示例：沿函数映射转换存在见证

```el
import { Exists, exists_map } from "el:mathematics/proof/existence.el"
import { Prop, Type } from "el:language/proofs.el"
fn demo(A: Type(0), B: Type(0), source: fn(value: A): Prop, target: fn(value: B): Prop, function: fn(value: A): B, preserves: fn(value: A, evidence: source(value)): target(function(value)), existence: Exists(A, source)): Exists(B, target) =>
	exists_map(A, B, source, target, function, preserves, existence)
```
