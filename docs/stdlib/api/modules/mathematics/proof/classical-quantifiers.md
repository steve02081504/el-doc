# mathematics/proof/classical-quantifiers.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/mathematics.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 经典反证与量词否定 {#api-26ba3948e0edb99edd3b}

源码：`src/stdlib/mathematics/proof/classical-quantifiers.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/classical-quantifiers.el#L1)

基于排中律提供双重否定消去、全称量词否定推出存在反例，以及蕴含否定拆解。

## classicalByContradiction {#api-859d0b97b16a41cd4321}

源码：`src/stdlib/mathematics/proof/classical-quantifiers.el:20` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/classical-quantifiers.el#L20)

经典反证法（双重否定消去）：从 Not(Not(P)) 推出 P。

```el-signature
export fn classicalByContradiction(P: Prop, notNot: Not(Not(P))): P
```

**返回类型**：`P`

未解析：`P`

### 示例：消去命题的双重否定

```el
import { classicalByContradiction } from "el:mathematics/proof/classical-quantifiers.el"
import { Prop } from "el:language/proofs.el"
import { Not } from "el:mathematics/proof/propositions.el"
fn demo(P: Prop, notNot: Not(Not(P))): P => classicalByContradiction(P, notNot)
```

## classicalNotForall {#api-6b9daa8dfc33e2211634}

源码：`src/stdlib/mathematics/proof/classical-quantifiers.el:35` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/classical-quantifiers.el#L35)

经典全称否定：任意层级载体 A 上并非所有元素满足谓词时，存在反例见证。

```el-signature
export fn classicalNotForall(A: Sort(u), predicate: fn(value: A): Prop, notAll: Not(forall(value: A) => predicate(value))): Exists(A, fn(value: A): Prop => Not(predicate(value)))
```

**返回类型**：[`Exists`](existence.md#api-2694134c65452d439534)([`A`](../../../types.md#api-6b4564c9ca7fd0079480), `fn`(value: [`A`](../../../types.md#api-6b4564c9ca7fd0079480)): [`Prop`](../../language/proofs.md#api-a376131941dc82f3eb3f) => `Not`([`predicate`](../../../types.md#api-1f6ad452c387c9ad7459)(`value`)))

未解析：`fn`、`Not`、`value`

### 示例：从全称命题的否定推出存在反例

```el
import { classicalNotForall } from "el:mathematics/proof/classical-quantifiers.el"
import { Prop, Type, Pi } from "el:language/proofs.el"
import { Not } from "el:mathematics/proof/propositions.el"
import { Exists } from "el:mathematics/proof/existence.el"
fn demo(A: Type(0), predicate: fn(value: A): Prop, notAll: Not(Pi(A, predicate))): Exists(A, fn(value: A): Prop => Not(predicate(value))) =>
	classicalNotForall(A, predicate, notAll)
```

## classicalNotImplies {#api-3a1039cfb714e9757de9}

源码：`src/stdlib/mathematics/proof/classical-quantifiers.el:51` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/classical-quantifiers.el#L51)

经典蕴含否定：若 Implies(P, Q) 不成立，则前提 P 成立且结论 Q 不成立。

```el-signature
export fn classicalNotImplies(P: Prop, Q: Prop, notImp: Not(Implies(P, Q))): And(P, Not(Q))
```

**返回类型**：[`And`](logic.md#api-9556cb62a74531299a24)(`P`, `Not`(`Q`))

未解析：`P`、`Not`、`Q`

### 示例：拆解被否定的蕴含命题

```el
import { classicalNotImplies } from "el:mathematics/proof/classical-quantifiers.el"
import { Prop } from "el:language/proofs.el"
import { And } from "el:mathematics/proof/logic.el"
import { Not, Implies } from "el:mathematics/proof/propositions.el"
fn demo(P: Prop, Q: Prop, notImp: Not(Implies(P, Q))): And(P, Not(Q)) => classicalNotImplies(P, Q, notImp)
```
