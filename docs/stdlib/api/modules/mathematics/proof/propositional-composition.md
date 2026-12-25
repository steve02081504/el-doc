# mathematics/proof/propositional-composition.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/mathematics.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 命题复合与语境单调性 {#api-c6ef8584ecb74ff28712}

源码：`src/stdlib/mathematics/proof/propositional-composition.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/propositional-composition.el#L1)

提供否定蕴含、三元析取消去与映射、语境下蕴含/合取同余与单调性，以及常见逻辑等价刻画。

## notImpliesGivesNotNotPremise {#api-d4a9fc37cdc086d5be76}

源码：`src/stdlib/mathematics/proof/propositional-composition.el:19` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/propositional-composition.el#L19)

否定一条蕴含可推出前提的双重否定。

```el-signature
export fn notImpliesGivesNotNotPremise(Premise: Prop, Conclusion: Prop): Implies(Not(Implies(Premise, Conclusion)), Not(Not(Premise)))
```

**返回类型**：`Implies`(`Not`(`Implies`(`Premise`, `Conclusion`)), `Not`(`Not`(`Premise`)))

未解析：`Implies`、`Not`、`Premise`、`Conclusion`

### 示例：由蕴含的否定推出前提的双重否定

```el
import { notImpliesGivesNotNotPremise } from "el:mathematics/proof/propositional-composition.el"
import { Implies, Not } from "el:mathematics/proof/propositions.el"
import { Prop } from "el:language/proofs.el"
fn demo(P: Prop, Q: Prop, denied: Not(Implies(P, Q))): Not(Not(P)) =>
	notImpliesGivesNotNotPremise(P, Q)(denied)
```

## notImpliesGivesNotConclusion {#api-e941ada2b039aaf3167a}

源码：`src/stdlib/mathematics/proof/propositional-composition.el:33` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/propositional-composition.el#L33)

否定一条蕴含可推出结论的否定。

```el-signature
export fn notImpliesGivesNotConclusion(Premise: Prop, Conclusion: Prop): Implies(Not(Implies(Premise, Conclusion)), Not(Conclusion))
```

**返回类型**：`Implies`(`Not`(`Implies`(`Premise`, `Conclusion`)), `Not`(`Conclusion`))

未解析：`Implies`、`Not`、`Premise`、`Conclusion`

### 示例：由蕴含的否定推出结论的否定

```el
import { notImpliesGivesNotConclusion } from "el:mathematics/proof/propositional-composition.el"
import { Implies, Not } from "el:mathematics/proof/propositions.el"
import { Prop } from "el:language/proofs.el"
fn demo(P: Prop, Q: Prop, denied: Not(Implies(P, Q))): Not(Q) =>
	notImpliesGivesNotConclusion(P, Q)(denied)
```

## impliesCongruentInContext {#api-043b4158ab2bef683708}

源码：`src/stdlib/mathematics/proof/propositional-composition.el:48` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/propositional-composition.el#L48)

在新前提语境下对蕴含的结论做同余变换。

```el-signature
export fn impliesCongruentInContext(Premise: Prop, Conclusion: Prop, NewPremise: Prop, NewConclusion: Prop,
	premises: Iff(Premise, NewPremise), conclusions: Implies(NewPremise, Iff(Conclusion, NewConclusion))):
```

### 示例：在新前提语境下变换蕴含

```el
import { impliesCongruentInContext } from "el:mathematics/proof/propositional-composition.el"
import { Implies } from "el:mathematics/proof/propositions.el"
import { Iff } from "el:mathematics/proof/logic.el"
import { Prop } from "el:language/proofs.el"
fn demo(P: Prop, Q: Prop, P2: Prop, Q2: Prop, eqP: Iff(P, P2), eqQ: Implies(P2, Iff(Q, Q2))): Iff(Implies(P, Q), Implies(P2, Q2)) =>
	impliesCongruentInContext(P, Q, P2, Q2, eqP, eqQ)
```

## orElimThree {#api-ed97547de9cd0eff1a1b}

源码：`src/stdlib/mathematics/proof/propositional-composition.el:69` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/propositional-composition.el#L69)

右结合三元析取的分类消去。

```el-signature
export fn orElimThree(First: Prop, Second: Prop, Third: Prop, Result: Prop, choice: Or(First, Or(Second, Third)),
	onFirst: Implies(First, Result), onSecond: Implies(Second, Result), onThird: Implies(Third, Result)): Result
```

**返回类型**：`Result`

未解析：`Result`

### 示例：对三元析取做分类消去

```el
import { orElimThree } from "el:mathematics/proof/propositional-composition.el"
import { Implies } from "el:mathematics/proof/propositions.el"
import { Or } from "el:mathematics/proof/logic.el"
import { Prop } from "el:language/proofs.el"
fn demo(A: Prop, B: Prop, C: Prop, R: Prop, choice: Or(A, Or(B, C)), onA: Implies(A, R), onB: Implies(B, R), onC: Implies(C, R)): R =>
	orElimThree(A, B, C, R, choice, onA, onB, onC)
```

## orMapThree {#api-4d4b79b54527981dd931}

源码：`src/stdlib/mathematics/proof/propositional-composition.el:89` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/propositional-composition.el#L89)

逐分支映射右结合三元析取。

```el-signature
export fn orMapThree(First: Prop, Second: Prop, Third: Prop, NewFirst: Prop, NewSecond: Prop, NewThird: Prop,
	onFirst: Implies(First, NewFirst), onSecond: Implies(Second, NewSecond), onThird: Implies(Third, NewThird)):
```

### 示例：逐分支映射三元析取

```el
import { orMapThree } from "el:mathematics/proof/propositional-composition.el"
import { Implies } from "el:mathematics/proof/propositions.el"
import { Or } from "el:mathematics/proof/logic.el"
import { Prop } from "el:language/proofs.el"
fn demo(A: Prop, B: Prop, C: Prop, A2: Prop, B2: Prop, C2: Prop, onA: Implies(A, A2), onB: Implies(B, B2), onC: Implies(C, C2)): Implies(Or(A, Or(B, C)), Or(A2, Or(B2, C2))) =>
	orMapThree(A, B, C, A2, B2, C2, onA, onB, onC)
```

## impliesMonotoneInContext {#api-ceb8963b3d87124c9c13}

源码：`src/stdlib/mathematics/proof/propositional-composition.el:110` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/propositional-composition.el#L110)

在新前提语境下沿前提反变、结论协变地单调变换蕴含。

```el-signature
export fn impliesMonotoneInContext(Premise: Prop, Conclusion: Prop, NewPremise: Prop, NewConclusion: Prop,
	premises: Implies(NewPremise, Premise), conclusions: Implies(NewPremise, Implies(Conclusion, NewConclusion))):
```

### 示例：在语境下单调变换蕴含

```el
import { impliesMonotoneInContext } from "el:mathematics/proof/propositional-composition.el"
import { Implies } from "el:mathematics/proof/propositions.el"
import { Prop } from "el:language/proofs.el"
fn demo(P: Prop, Q: Prop, P2: Prop, Q2: Prop, onP: Implies(P2, P), onQ: Implies(P2, Implies(Q, Q2))): Implies(Implies(P, Q), Implies(P2, Q2)) =>
	impliesMonotoneInContext(P, Q, P2, Q2, onP, onQ)
```

## andMonotoneInContext {#api-3aff7ca7999fdf0911e1}

源码：`src/stdlib/mathematics/proof/propositional-composition.el:127` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/propositional-composition.el#L127)

在左项成立的语境下单调变换合取的左右两项。

```el-signature
export fn andMonotoneInContext(Left: Prop, Right: Prop, NewLeft: Prop, NewRight: Prop,
	leftProof: Implies(Left, NewLeft), rightProof: Implies(Left, Implies(Right, NewRight))): Implies(And(Left, Right), And(NewLeft, NewRight))
```

**返回类型**：`Implies`([`And`](logic.md#api-9556cb62a74531299a24)(`Left`, `Right`), [`And`](logic.md#api-9556cb62a74531299a24)(`NewLeft`, `NewRight`))

未解析：`Implies`、`Left`、`Right`、`NewLeft`、`NewRight`

### 示例：在左项语境下单调变换合取

```el
import { andMonotoneInContext } from "el:mathematics/proof/propositional-composition.el"
import { Implies } from "el:mathematics/proof/propositions.el"
import { And } from "el:mathematics/proof/logic.el"
import { Prop } from "el:language/proofs.el"
fn demo(L: Prop, R: Prop, L2: Prop, R2: Prop, onL: Implies(L, L2), onR: Implies(L, Implies(R, R2))): Implies(And(L, R), And(L2, R2)) =>
	andMonotoneInContext(L, R, L2, R2, onL, onR)
```

## tripleNegationIff {#api-30f87fe5e078f9f237df}

源码：`src/stdlib/mathematics/proof/propositional-composition.el:141` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/propositional-composition.el#L141)

三重否定等价于单重否定。

```el-signature
export fn tripleNegationIff(Value: Prop): Iff(Not(Not(Not(Value))), Not(Value))
```

**返回类型**：[`Iff`](logic.md#api-2f2a898ef8f579618587)(`Not`(`Not`(`Not`(`Value`))), `Not`(`Value`))

未解析：`Not`、`Value`

### 示例：将三重否定化简为单重否定

```el
import { tripleNegationIff } from "el:mathematics/proof/propositional-composition.el"
import { Not } from "el:mathematics/proof/propositions.el"
import { Iff } from "el:mathematics/proof/logic.el"
import { Prop } from "el:language/proofs.el"
fn demo(P: Prop): Iff(Not(Not(Not(P))), Not(P)) => tripleNegationIff(P)
```

## iffOfEvidence {#api-8a113a25bb69b2232e8d}

源码：`src/stdlib/mathematics/proof/propositional-composition.el:156` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/propositional-composition.el#L156)

两个已知成立的命题彼此等价。

```el-signature
export fn iffOfEvidence(Left: Prop, Right: Prop, left: Left, right: Right): Iff(Left, Right)
```

**返回类型**：[`Iff`](logic.md#api-2f2a898ef8f579618587)(`Left`, `Right`)

未解析：`Left`、`Right`

### 示例：由两命题的证据构造逻辑等价

```el
import { iffOfEvidence } from "el:mathematics/proof/propositional-composition.el"
import { Iff } from "el:mathematics/proof/logic.el"
import { Prop } from "el:language/proofs.el"
fn demo(P: Prop, Q: Prop, p: P, q: Q): Iff(P, Q) => iffOfEvidence(P, Q, p, q)
```

## iffOfRefutations {#api-a4f86c4a367930192474}

源码：`src/stdlib/mathematics/proof/propositional-composition.el:168` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/propositional-composition.el#L168)

两个已知不成立的命题彼此等价。

```el-signature
export fn iffOfRefutations(Left: Prop, Right: Prop, refuteLeft: Not(Left), refuteRight: Not(Right)): Iff(Left, Right)
```

**返回类型**：[`Iff`](logic.md#api-2f2a898ef8f579618587)(`Left`, `Right`)

未解析：`Left`、`Right`

### 示例：由两命题的反证构造逻辑等价

```el
import { iffOfRefutations } from "el:mathematics/proof/propositional-composition.el"
import { Not } from "el:mathematics/proof/propositions.el"
import { Iff } from "el:mathematics/proof/logic.el"
import { Prop } from "el:language/proofs.el"
fn demo(P: Prop, Q: Prop, np: Not(P), nq: Not(Q)): Iff(P, Q) => iffOfRefutations(P, Q, np, nq)
```

## iffAsImplications {#api-8092cadfd0696fea6ab7}

源码：`src/stdlib/mathematics/proof/propositional-composition.el:182` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/propositional-composition.el#L182)

逻辑等价与双向蕴含的合取相互等价。

```el-signature
export fn iffAsImplications(Left: Prop, Right: Prop): Iff(Iff(Left, Right), And(Implies(Left, Right), Implies(Right, Left)))
```

**返回类型**：[`Iff`](logic.md#api-2f2a898ef8f579618587)([`Iff`](logic.md#api-2f2a898ef8f579618587)(`Left`, `Right`), [`And`](logic.md#api-9556cb62a74531299a24)(`Implies`(`Left`, `Right`), `Implies`(`Right`, `Left`)))

未解析：`Left`、`Right`、`Implies`

### 示例：将逻辑等价拆解为双向蕴含合取

```el
import { iffAsImplications } from "el:mathematics/proof/propositional-composition.el"
import { Implies } from "el:mathematics/proof/propositions.el"
import { And, Iff } from "el:mathematics/proof/logic.el"
import { Prop } from "el:language/proofs.el"
fn demo(P: Prop, Q: Prop): Iff(Iff(P, Q), And(Implies(P, Q), Implies(Q, P))) => iffAsImplications(P, Q)
```

## impliesIffConclusionOfPremise {#api-c9f3c331eede8c2ee95d}

源码：`src/stdlib/mathematics/proof/propositional-composition.el:198` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/propositional-composition.el#L198)

已知前提成立时，蕴含等价于其结论。

```el-signature
export fn impliesIffConclusionOfPremise(Premise: Prop, Conclusion: Prop, premise: Premise): Iff(Implies(Premise, Conclusion), Conclusion)
```

**返回类型**：[`Iff`](logic.md#api-2f2a898ef8f579618587)(`Implies`(`Premise`, `Conclusion`), `Conclusion`)

未解析：`Implies`、`Premise`、`Conclusion`

### 示例：消去已知成立的蕴含前提

```el
import { impliesIffConclusionOfPremise } from "el:mathematics/proof/propositional-composition.el"
import { Implies } from "el:mathematics/proof/propositions.el"
import { Iff } from "el:mathematics/proof/logic.el"
import { Prop } from "el:language/proofs.el"
fn demo(P: Prop, Q: Prop, p: P): Iff(Implies(P, Q), Q) => impliesIffConclusionOfPremise(P, Q, p)
```

## impliesFromFalseIffTrue {#api-38ce82a6dd4adecfc413}

源码：`src/stdlib/mathematics/proof/propositional-composition.el:213` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/propositional-composition.el#L213)

以假命题为前提的蕴含恒真。

```el-signature
export fn impliesFromFalseIffTrue(Value: Prop): Iff(Implies(False, Value), True)
```

**返回类型**：[`Iff`](logic.md#api-2f2a898ef8f579618587)(`Implies`([`False`](logic.md#api-4512f60da46ef938d1a1), `Value`), [`True`](logic.md#api-e5d56dea4b75387e764d))

未解析：`Implies`、`Value`

### 示例：化简以 False 为前提的蕴含

```el
import { impliesFromFalseIffTrue } from "el:mathematics/proof/propositional-composition.el"
import { Implies } from "el:mathematics/proof/propositions.el"
import { False, Iff, True } from "el:mathematics/proof/logic.el"
import { Prop } from "el:language/proofs.el"
fn demo(P: Prop): Iff(Implies(False, P), True) => impliesFromFalseIffTrue(P)
```

## impliesFromTrueIff {#api-a8357df42f239638266d}

源码：`src/stdlib/mathematics/proof/propositional-composition.el:225` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/propositional-composition.el#L225)

以真命题为前提的蕴含等价于其结论。

```el-signature
export fn impliesFromTrueIff(Value: Prop): Iff(Implies(True, Value), Value)
```

**返回类型**：[`Iff`](logic.md#api-2f2a898ef8f579618587)(`Implies`([`True`](logic.md#api-e5d56dea4b75387e764d), `Value`), `Value`)

未解析：`Implies`、`Value`

### 示例：化简以 True 为前提的蕴含

```el
import { impliesFromTrueIff } from "el:mathematics/proof/propositional-composition.el"
import { Implies } from "el:mathematics/proof/propositions.el"
import { Iff, True } from "el:mathematics/proof/logic.el"
import { Prop } from "el:language/proofs.el"
fn demo(P: Prop): Iff(Implies(True, P), P) => impliesFromTrueIff(P)
```

## iffOrRightIffImplies {#api-b034336a5a81f2f96ba5}

源码：`src/stdlib/mathematics/proof/propositional-composition.el:237` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/propositional-composition.el#L237)

Left 等价于 Or(Left, Right) 当且仅当 Right 蕴含 Left。

```el-signature
export fn iffOrRightIffImplies(Left: Prop, Right: Prop): Iff(Iff(Left, Or(Left, Right)), Implies(Right, Left))
```

**返回类型**：[`Iff`](logic.md#api-2f2a898ef8f579618587)([`Iff`](logic.md#api-2f2a898ef8f579618587)(`Left`, [`Or`](logic.md#api-883c6fb1365763b35a69)(`Left`, `Right`)), `Implies`(`Right`, `Left`))

未解析：`Left`、`Right`、`Implies`

### 示例：刻画左项吸收析取的条件

```el
import { iffOrRightIffImplies } from "el:mathematics/proof/propositional-composition.el"
import { Implies } from "el:mathematics/proof/propositions.el"
import { Iff, Or } from "el:mathematics/proof/logic.el"
import { Prop } from "el:language/proofs.el"
fn demo(P: Prop, Q: Prop): Iff(Iff(P, Or(P, Q)), Implies(Q, P)) => iffOrRightIffImplies(P, Q)
```

## iffOrLeftIffImplies {#api-28c0a86d78e7bedc15dc}

源码：`src/stdlib/mathematics/proof/propositional-composition.el:258` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/propositional-composition.el#L258)

Right 等价于 Or(Left, Right) 当且仅当 Left 蕴含 Right。

```el-signature
export fn iffOrLeftIffImplies(Left: Prop, Right: Prop): Iff(Iff(Right, Or(Left, Right)), Implies(Left, Right))
```

**返回类型**：[`Iff`](logic.md#api-2f2a898ef8f579618587)([`Iff`](logic.md#api-2f2a898ef8f579618587)(`Right`, [`Or`](logic.md#api-883c6fb1365763b35a69)(`Left`, `Right`)), `Implies`(`Left`, `Right`))

未解析：`Right`、`Left`、`Implies`

### 示例：刻画右项吸收析取的条件

```el
import { iffOrLeftIffImplies } from "el:mathematics/proof/propositional-composition.el"
import { Implies } from "el:mathematics/proof/propositions.el"
import { Iff, Or } from "el:mathematics/proof/logic.el"
import { Prop } from "el:language/proofs.el"
fn demo(P: Prop, Q: Prop): Iff(Iff(Q, Or(P, Q)), Implies(P, Q)) => iffOrLeftIffImplies(P, Q)
```
