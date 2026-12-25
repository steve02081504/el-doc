# mathematics/proof/decisions.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/mathematics.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 构造性判定组合子 {#api-39fd3298937cd3d772d8}

源码：`src/stdlib/mathematics/proof/decisions.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/decisions.el#L1)

提供可判定命题 Dec 的分支选择、联结词组合，以及将证明载荷与运行期二值标签分离的通用工具。

## decCases {#api-545d2742b254bc47ace6}

源码：`src/stdlib/mathematics/proof/decisions.el:19` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/decisions.el#L19)

根据判定结果分情形计算任意层级 Sort(u) 中的结果，并在分支中保留对应证据或反证。

```el-signature
export fn decCases(A: Sort(u), P: Prop, decision: Dec(P), yes: fn(evidence: P): A, no: fn(absent: Not(P)): A): A
```

**返回类型**：`A`

未解析：`A`

### 示例：按判定结果分情形计算

```el
import { decCases } from "el:mathematics/proof/decisions.el"
import { Prop, Type } from "el:language/proofs.el"
import { Dec, Not } from "el:mathematics/proof/propositions.el"
fn demo(A: Type(0), P: Prop, decision: Dec(P), yes: fn(evidence: P): A, no: fn(absent: Not(P)): A): A =>
	decCases(A, P, decision, yes, no)
```

## decSelect {#api-d4517cfb4682891823c7}

源码：`src/stdlib/mathematics/proof/decisions.el:32` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/decisions.el#L32)

根据判定结果在两个同层级候选值之间进行无依赖选择。

```el-signature
export fn decSelect(A: Sort(u), P: Prop, decision: Dec(P), yes: A, no: A): A
```

**返回类型**：`A`

未解析：`A`

### 示例：按判定结果在两个候选值间选择

```el
import { decSelect } from "el:mathematics/proof/decisions.el"
import { Prop, Type } from "el:language/proofs.el"
import { Dec } from "el:mathematics/proof/propositions.el"
fn demo(A: Type(0), P: Prop, decision: Dec(P), yes: A, no: A): A => decSelect(A, P, decision, yes, no)
```

## decSelectYes {#api-fe94c9d6e872e134233a}

源码：`src/stdlib/mathematics/proof/decisions.el:46` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/decisions.el#L46)

已知命题 P 成立时，decSelect 必然选出肯定分支的值。

```el-signature
export fn decSelectYes(A: Sort(u), P: Prop, decision: Dec(P), yes: A, no: A, evidence: P): Eq(A, decSelect(A, P, decision, yes, no), yes)
```

**返回类型**：[`Eq`](../../language/proofs.md#api-d323fe4b5742a94294fc)(`A`, `decSelect`(`A`, `P`, `decision`, `yes`, `no`), `yes`)

未解析：`A`、`decSelect`、`P`、`decision`、`yes`、`no`

### 示例：证明肯定证据下 decSelect 返回肯定分支

```el
import { decSelect, decSelectYes } from "el:mathematics/proof/decisions.el"
import { Prop, Type, Eq } from "el:language/proofs.el"
import { Dec } from "el:mathematics/proof/propositions.el"
fn demo(A: Type(0), P: Prop, decision: Dec(P), yes: A, no: A, evidence: P): Eq(A, decSelect(A, P, decision, yes, no), yes) =>
	decSelectYes(A, P, decision, yes, no, evidence)
```

## decSelectNo {#api-d5443af9697d1e1681ef}

源码：`src/stdlib/mathematics/proof/decisions.el:60` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/decisions.el#L60)

已知命题 P 不成立时，decSelect 必然选出否定分支的值。

```el-signature
export fn decSelectNo(A: Sort(u), P: Prop, decision: Dec(P), yes: A, no: A, absent: Not(P)): Eq(A, decSelect(A, P, decision, yes, no), no)
```

**返回类型**：[`Eq`](../../language/proofs.md#api-d323fe4b5742a94294fc)(`A`, `decSelect`(`A`, `P`, `decision`, `yes`, `no`), `no`)

未解析：`A`、`decSelect`、`P`、`decision`、`yes`、`no`

### 示例：证明否定证据下 decSelect 返回否定分支

```el
import { decSelect, decSelectNo } from "el:mathematics/proof/decisions.el"
import { Prop, Type, Eq } from "el:language/proofs.el"
import { Dec, Not } from "el:mathematics/proof/propositions.el"
fn demo(A: Type(0), P: Prop, decision: Dec(P), yes: A, no: A, absent: Not(P)): Eq(A, decSelect(A, P, decision, yes, no), no) =>
	decSelectNo(A, P, decision, yes, no, absent)
```

## decSelectIff {#api-e71beec2530fa6301a30}

源码：`src/stdlib/mathematics/proof/decisions.el:76` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/decisions.el#L76)

两个逻辑等价命题在相同候选值上的 decSelect 结果相等，与各自使用的判定无关。

```el-signature
export fn decSelectIff(A: Sort(u), P: Prop, Q: Prop, equivalence: Iff(P, Q), left: Dec(P), right: Dec(Q), yes: A, no: A):
```

### 示例：证明等价命题的 decSelect 结果一致

```el
import { decSelect, decSelectIff } from "el:mathematics/proof/decisions.el"
import { Prop, Type, Eq } from "el:language/proofs.el"
import { Iff } from "el:mathematics/proof/logic.el"
import { Dec } from "el:mathematics/proof/propositions.el"
fn demo(A: Type(0), P: Prop, Q: Prop, equivalence: Iff(P, Q), left: Dec(P), right: Dec(Q), yes: A, no: A):
	Eq(A, decSelect(A, P, left, yes, no), decSelect(A, Q, right, yes, no)) =>
	decSelectIff(A, P, Q, equivalence, left, right, yes, no)
```

## decTrue {#api-47a2306108b084566f1e}

源码：`src/stdlib/mathematics/proof/decisions.el:92` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/decisions.el#L92)

真命题 True 的平凡肯定判定。

```el-signature
export fn decTrue(): Dec(True)
```

**返回类型**：[`Dec`](propositions.md#api-64fd59d2836e9b22fe40)([`True`](logic.md#api-e5d56dea4b75387e764d))

### 示例：构造 True 的判定

```el
import { decTrue } from "el:mathematics/proof/decisions.el"
import { True } from "el:mathematics/proof/logic.el"
import { Dec } from "el:mathematics/proof/propositions.el"
fn demo(): Dec(True) => decTrue()
```

## decFalse {#api-067ddbe2a4b4a04e46d9}

源码：`src/stdlib/mathematics/proof/decisions.el:102` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/decisions.el#L102)

假命题 False 的平凡否定判定。

```el-signature
export fn decFalse(): Dec(False)
```

**返回类型**：[`Dec`](propositions.md#api-64fd59d2836e9b22fe40)([`False`](logic.md#api-4512f60da46ef938d1a1))

### 示例：构造 False 的判定

```el
import { decFalse } from "el:mathematics/proof/decisions.el"
import { False } from "el:mathematics/proof/logic.el"
import { Dec } from "el:mathematics/proof/propositions.el"
fn demo(): Dec(False) => decFalse()
```

## decNot {#api-0c9ad3f5c682bd53bb7e}

源码：`src/stdlib/mathematics/proof/decisions.el:112` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/decisions.el#L112)

从 P 的判定构造否定命题 Not(P) 的判定。

```el-signature
export fn decNot(P: Prop, choice: Dec(P)): Dec(Not(P))
```

**返回类型**：[`Dec`](propositions.md#api-64fd59d2836e9b22fe40)(`Not`(`P`))

未解析：`Not`、`P`

### 示例：构造否定命题的判定

```el
import { decNot } from "el:mathematics/proof/decisions.el"
import { Prop } from "el:language/proofs.el"
import { Dec, Not } from "el:mathematics/proof/propositions.el"
fn demo(P: Prop, choice: Dec(P)): Dec(Not(P)) => decNot(P, choice)
```

## decAnd {#api-921c09faba69f529b7e7}

源码：`src/stdlib/mathematics/proof/decisions.el:126` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/decisions.el#L126)

组合两个判定，构造合取命题 And(P, Q) 的判定。

```el-signature
export fn decAnd(P: Prop, Q: Prop, left: Dec(P), right: Dec(Q)): Dec(And(P, Q))
```

**返回类型**：[`Dec`](propositions.md#api-64fd59d2836e9b22fe40)([`And`](logic.md#api-9556cb62a74531299a24)(`P`, `Q`))

未解析：`P`、`Q`

### 示例：组合两个判定得到合取判定

```el
import { decAnd } from "el:mathematics/proof/decisions.el"
import { Prop } from "el:language/proofs.el"
import { And } from "el:mathematics/proof/logic.el"
import { Dec } from "el:mathematics/proof/propositions.el"
fn demo(P: Prop, Q: Prop, left: Dec(P), right: Dec(Q)): Dec(And(P, Q)) => decAnd(P, Q, left, right)
```

## decOr {#api-e97e577a6271828008e5}

源码：`src/stdlib/mathematics/proof/decisions.el:144` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/decisions.el#L144)

组合两个判定，构造析取命题 Or(P, Q) 的构造性判定。

```el-signature
export fn decOr(P: Prop, Q: Prop, left: Dec(P), right: Dec(Q)): Dec(Or(P, Q))
```

**返回类型**：[`Dec`](propositions.md#api-64fd59d2836e9b22fe40)([`Or`](logic.md#api-883c6fb1365763b35a69)(`P`, `Q`))

未解析：`P`、`Q`

### 示例：组合两个判定得到析取判定

```el
import { decOr } from "el:mathematics/proof/decisions.el"
import { Prop } from "el:language/proofs.el"
import { Or } from "el:mathematics/proof/logic.el"
import { Dec } from "el:mathematics/proof/propositions.el"
fn demo(P: Prop, Q: Prop, left: Dec(P), right: Dec(Q)): Dec(Or(P, Q)) => decOr(P, Q, left, right)
```

## decImplies {#api-32efbafba6afccc74442}

源码：`src/stdlib/mathematics/proof/decisions.el:160` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/decisions.el#L160)

组合前提与结论的判定，构造蕴含命题 Implies(P, Q) 的判定。

```el-signature
export fn decImplies(P: Prop, Q: Prop, left: Dec(P), right: Dec(Q)): Dec(Implies(P, Q))
```

**返回类型**：[`Dec`](propositions.md#api-64fd59d2836e9b22fe40)(`Implies`(`P`, `Q`))

未解析：`Implies`、`P`、`Q`

### 示例：组合前提与结论的判定得到蕴含判定

```el
import { decImplies } from "el:mathematics/proof/decisions.el"
import { Prop } from "el:language/proofs.el"
import { Dec, Implies } from "el:mathematics/proof/propositions.el"
fn demo(P: Prop, Q: Prop, left: Dec(P), right: Dec(Q)): Dec(Implies(P, Q)) => decImplies(P, Q, left, right)
```

## decIff {#api-4a46f1dea2edabf9bb3a}

源码：`src/stdlib/mathematics/proof/decisions.el:177` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/decisions.el#L177)

组合两个命题的判定，构造逻辑等价 Iff(P, Q) 的判定。

```el-signature
export fn decIff(P: Prop, Q: Prop, left: Dec(P), right: Dec(Q)): Dec(Iff(P, Q))
```

**返回类型**：[`Dec`](propositions.md#api-64fd59d2836e9b22fe40)([`Iff`](logic.md#api-2f2a898ef8f579618587)(`P`, `Q`))

未解析：`P`、`Q`

### 示例：组合两个判定得到等价判定

```el
import { decIff } from "el:mathematics/proof/decisions.el"
import { Prop } from "el:language/proofs.el"
import { Iff } from "el:mathematics/proof/logic.el"
import { Dec } from "el:mathematics/proof/propositions.el"
fn demo(P: Prop, Q: Prop, left: Dec(P), right: Dec(Q)): Dec(Iff(P, Q)) => decIff(P, Q, left, right)
```

## decOfIff {#api-19eed950245cff766fd3}

源码：`src/stdlib/mathematics/proof/decisions.el:199` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/decisions.el#L199)

沿逻辑等价将 P 的判定搬运为 Q 的判定。

```el-signature
export fn decOfIff(P: Prop, Q: Prop, equivalence: Iff(P, Q), decision: Dec(P)): Dec(Q)
```

**返回类型**：[`Dec`](propositions.md#api-64fd59d2836e9b22fe40)(`Q`)

未解析：`Q`

### 示例：沿逻辑等价搬运判定

```el
import { decOfIff } from "el:mathematics/proof/decisions.el"
import { Prop } from "el:language/proofs.el"
import { Iff } from "el:mathematics/proof/logic.el"
import { Dec } from "el:mathematics/proof/propositions.el"
fn demo(P: Prop, Q: Prop, equivalence: Iff(P, Q), decision: Dec(P)): Dec(Q) => decOfIff(P, Q, equivalence, decision)
```

## DecisionTag {#api-9925cf118f61520eecad}

源码：`src/stdlib/mathematics/proof/decisions.el:211` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/decisions.el#L211)

仅保留判定方向而不携带命题载荷的纯数据二值标签。

```el-signature
export data DecisionTag: Type(0)
```

### 示例：构造肯定判定标签

```el
import { DecisionTag } from "el:mathematics/proof/decisions.el"
fn demo(): DecisionTag => DecisionTag.yes()
```

## decisionTagYesNeNo {#api-bc62401407cd63f4b1d6}

源码：`src/stdlib/mathematics/proof/decisions.el:226` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/decisions.el#L226)

肯定标签与否定标签彼此不等。

```el-signature
export fn decisionTagYesNeNo(equal: Eq(DecisionTag, DecisionTag.yes(), DecisionTag.no())): False
```

**返回类型**：[`False`](logic.md#api-4512f60da46ef938d1a1)

### 示例：从肯定标签等于否定标签导出矛盾

```el
import { DecisionTag, decisionTagYesNeNo } from "el:mathematics/proof/decisions.el"
import { Eq } from "el:language/proofs.el"
import { False } from "el:mathematics/proof/logic.el"
fn demo(equal: Eq(DecisionTag, DecisionTag.yes(), DecisionTag.no())): False => decisionTagYesNeNo(equal)
```

## decEqDecisionTag {#api-3ba385b657698f3d3642}

源码：`src/stdlib/mathematics/proof/decisions.el:237` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/decisions.el#L237)

判定两个二值标签是否相等。

```el-signature
export fn decEqDecisionTag(left: DecisionTag, right: DecisionTag): Dec(Eq(DecisionTag, left, right))
```

**返回类型**：[`Dec`](propositions.md#api-64fd59d2836e9b22fe40)([`Eq`](../../language/proofs.md#api-d323fe4b5742a94294fc)([`DecisionTag`](decisions.md#api-9925cf118f61520eecad), `left`, `right`))

未解析：`left`、`right`

### 示例：判定两个 DecisionTag 是否相等

```el
import { DecisionTag, decEqDecisionTag } from "el:mathematics/proof/decisions.el"
import { Eq } from "el:language/proofs.el"
import { Dec } from "el:mathematics/proof/propositions.el"
fn demo(left: DecisionTag, right: DecisionTag): Dec(Eq(DecisionTag, left, right)) => decEqDecisionTag(left, right)
```

## decTag {#api-4e66c1f4e26bcdbe8e70}

源码：`src/stdlib/mathematics/proof/decisions.el:258` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/decisions.el#L258)

提取判定值的二值标签。

```el-signature
export fn decTag(P: Prop, decision: Dec(P)): DecisionTag
```

**返回类型**：[`DecisionTag`](decisions.md#api-9925cf118f61520eecad)

### 示例：提取判定的纯数据二值标签

```el
import { DecisionTag, decTag } from "el:mathematics/proof/decisions.el"
import { Prop } from "el:language/proofs.el"
import { Dec } from "el:mathematics/proof/propositions.el"
fn demo(P: Prop, decision: Dec(P)): DecisionTag => decTag(P, decision)
```

## decTagEvidence {#api-ebdaa9a45983858473e1}

源码：`src/stdlib/mathematics/proof/decisions.el:270` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/decisions.el#L270)

将二值标签和命题映射回该方向所需的证据命题（肯定对应 P，否定对应 Not(P)）。

```el-signature
export fn decTagEvidence(tag: DecisionTag, P: Prop): Prop
```

**返回类型**：[`Prop`](../../language/proofs.md#api-a376131941dc82f3eb3f)

### 示例：计算二值标签对应的证据命题

```el
import { DecisionTag, decTagEvidence } from "el:mathematics/proof/decisions.el"
import { Prop } from "el:language/proofs.el"
fn demo(tag: DecisionTag, P: Prop): Prop => decTagEvidence(tag, P)
```

## decEvidence {#api-1aff7abd2909c7420029}

源码：`src/stdlib/mathematics/proof/decisions.el:283` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/decisions.el#L283)

提取判定值携带的命题证据，其类型由对应标签确定。

```el-signature
export fn decEvidence(P: Prop, decision: Dec(P)): decTagEvidence(decTag(P, decision), P)
```

**返回类型**：`decTagEvidence`(`decTag`(`P`, `decision`), `P`)

未解析：`decTagEvidence`、`decTag`、`P`、`decision`

### 示例：提取判定携带的命题证据

```el
import { decTag, decTagEvidence, decEvidence } from "el:mathematics/proof/decisions.el"
import { Prop } from "el:language/proofs.el"
import { Dec } from "el:mathematics/proof/propositions.el"
fn demo(P: Prop, decision: Dec(P)): decTagEvidence(decTag(P, decision), P) => decEvidence(P, decision)
```

## decFromTag {#api-4b03cd49b7f98447af1b}

源码：`src/stdlib/mathematics/proof/decisions.el:296` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/decisions.el#L296)

由二值标签与对应方向的命题证据重新装配 Dec(P)。

```el-signature
export fn decFromTag(P: Prop, tag: DecisionTag, evidence: decTagEvidence(tag, P)): Dec(P)
```

**返回类型**：[`Dec`](propositions.md#api-64fd59d2836e9b22fe40)(`P`)

未解析：`P`

### 示例：由标签与对应证据重新装配判定

```el
import { DecisionTag, decTagEvidence, decFromTag } from "el:mathematics/proof/decisions.el"
import { Prop } from "el:language/proofs.el"
import { Dec } from "el:mathematics/proof/propositions.el"
fn demo(P: Prop, tag: DecisionTag, evidence: decTagEvidence(tag, P)): Dec(P) => decFromTag(P, tag, evidence)
```

## decTagAgree {#api-856b45a2034d98b8d97b}

源码：`src/stdlib/mathematics/proof/decisions.el:311` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/decisions.el#L311)

两个逻辑等价命题的任意判定必然拥有相同的二值标签。

```el-signature
export fn decTagAgree(P: Prop, Q: Prop, equivalence: Iff(P, Q), left: Dec(P), right: Dec(Q)): Eq(DecisionTag, decTag(P, left), decTag(Q, right))
```

**返回类型**：[`Eq`](../../language/proofs.md#api-d323fe4b5742a94294fc)([`DecisionTag`](decisions.md#api-9925cf118f61520eecad), `decTag`(`P`, `left`), `decTag`(`Q`, `right`))

未解析：`decTag`、`P`、`left`、`Q`、`right`

### 示例：证明等价命题的判定标签相等

```el
import { DecisionTag, decTag, decTagAgree } from "el:mathematics/proof/decisions.el"
import { Prop, Eq } from "el:language/proofs.el"
import { Iff } from "el:mathematics/proof/logic.el"
import { Dec } from "el:mathematics/proof/propositions.el"
fn demo(P: Prop, Q: Prop, equivalence: Iff(P, Q), left: Dec(P), right: Dec(Q)): Eq(DecisionTag, decTag(P, left), decTag(Q, right)) =>
	decTagAgree(P, Q, equivalence, left, right)
```
