# mathematics/proof/classical-decision.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/mathematics.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 经典排中律与不可计算判定 {#api-ccff8cddd0a19b42b679}

源码：`src/stdlib/mathematics/proof/classical-decision.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/classical-decision.el#L1)

由选择公理、商与命题外延性导出排中律（Diaconescu 构造），并给出经典德摩根律与任意命题的不可计算判定。

## classicalExcludedMiddle {#api-6a60b4a83d39da5ca005}

源码：`src/stdlib/mathematics/proof/classical-decision.el:42` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/classical-decision.el#L42)

经典排中律：由商、命题外延性与选择公理导出 Or(P, Not(P))。

```el-signature
export fn classicalExcludedMiddle(P: Prop): Or(P, Not(P))
```

**返回类型**：[`Or`](logic.md#api-883c6fb1365763b35a69)([`P`](../../../types.md#api-9180d9d7d000583e5811), `Not`([`P`](../../../types.md#api-9180d9d7d000583e5811)))

未解析：`Not`

### 示例：获取命题的经典排中律见证

```el
import { classicalExcludedMiddle } from "el:mathematics/proof/classical-decision.el"
import { Prop } from "el:language/proofs.el"
import { Or } from "el:mathematics/proof/logic.el"
import { Not } from "el:mathematics/proof/propositions.el"
fn demo(P: Prop): Or(P, Not(P)) => classicalExcludedMiddle(P)
```

## classicalNotAnd {#api-d373749a67961b89dc74}

源码：`src/stdlib/mathematics/proof/classical-decision.el:78` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/classical-decision.el#L78)

经典德摩根律：合取的否定等价于至少一项否定。

```el-signature
export fn classicalNotAnd(P: Prop, Q: Prop): Iff(Not(And(P, Q)), Or(Not(P), Not(Q)))
```

**返回类型**：[`Iff`](logic.md#api-2f2a898ef8f579618587)(`Not`([`And`](logic.md#api-9556cb62a74531299a24)(`P`, `Q`)), [`Or`](logic.md#api-883c6fb1365763b35a69)(`Not`(`P`), `Not`(`Q`)))

未解析：`Not`、`P`、`Q`

### 示例：将合取的否定转换为析取否定

```el
import { classicalNotAnd } from "el:mathematics/proof/classical-decision.el"
import { Prop } from "el:language/proofs.el"
import { And, Or, Iff } from "el:mathematics/proof/logic.el"
import { Not } from "el:mathematics/proof/propositions.el"
fn demo(P: Prop, Q: Prop): Iff(Not(And(P, Q)), Or(Not(P), Not(Q))) => classicalNotAnd(P, Q)
```

## classicalDecision {#api-42f1b555a81375f75b60}

源码：`src/stdlib/mathematics/proof/classical-decision.el:90` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/classical-decision.el#L90)

为任意命题 P 提供经典（不可计算）的 Dec(P) 判定。

```el-signature
export fn classicalDecision(P: Prop): Dec(P)
```

**返回类型**：[`Dec`](propositions.md#api-64fd59d2836e9b22fe40)(`P`)

未解析：`P`

### 示例：为任意命题构造经典判定

```el
import { classicalDecision } from "el:mathematics/proof/classical-decision.el"
import { Prop } from "el:language/proofs.el"
import { Dec } from "el:mathematics/proof/propositions.el"
fn demo(P: Prop): Dec(P) => classicalDecision(P)
```
