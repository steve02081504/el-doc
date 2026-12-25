# mathematics/proof/quotients/decision.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../../categories/mathematics.md) · [模块索引](../../../../modules.md) · [符号索引](../../../../symbols.md)

## 商上的可判定谓词提升 {#api-3615c60c3763ee813a5f}

源码：`src/stdlib/mathematics/proof/quotients/decision.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/quotients/decision.el#L1)

通过剥离二值标签并用 quotLift 提升标签、再用 quotInd 恢复命题证据，将代表元上的判定提升到商类型。

## quotDecide {#api-15dc5f8d245451224472}

源码：`src/stdlib/mathematics/proof/quotients/decision.el:21` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/quotients/decision.el#L21)

将代表元上对商谓词的判定提升为整个商类型上的可判定性。

```el-signature
export fn quotDecide<A: Sort(u), relation: fn(left: A, right: A): Prop>(
	predicate: fn(value: Quot(A, relation)): Prop,
	atRepresentative: fn(value: A): Dec(predicate(quotMk(A, relation, value))),
	value: Quot(A, relation)
): Dec(predicate(value))
```

### 示例：将代表元上的判定提升至商类型

```el
import { quotDecide } from "el:mathematics/proof/quotients/decision.el"
import { Dec } from "el:mathematics/proof/propositions.el"
import { Prop, Quot, Type, quotMk } from "el:language/proofs.el"
fn demo(A: Type(0), rel: fn(x: A, y: A): Prop, P: fn(q: Quot(A, rel)): Prop, decRep: fn(x: A): Dec(P(quotMk(A, rel, x))), q: Quot(A, rel)): Dec(P(q)) =>
	quotDecide<A: A, relation: rel>(P, decRep, q)
```

## quotDecideBinary {#api-f46128c0ca28f48691cf}

源码：`src/stdlib/mathematics/proof/quotients/decision.el:55` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/quotients/decision.el#L55)

将两个商类型的代表元上的二元判定提升为二元商谓词的判定。

```el-signature
export fn quotDecideBinary<A: Sort(u), leftRelation: fn(left: A, right: A): Prop, B: Sort(v), rightRelation: fn(left: B, right: B): Prop>(
	predicate: fn(left: Quot(A, leftRelation), right: Quot(B, rightRelation)): Prop,
	atRepresentatives: fn(left: A, right: B): Dec(predicate(quotMk(A, leftRelation, left), quotMk(B, rightRelation, right))),
	left: Quot(A, leftRelation), right: Quot(B, rightRelation)
): Dec(predicate(left, right))
```

### 示例：将代表元上的二元判定提升至双商类型

```el
import { quotDecideBinary } from "el:mathematics/proof/quotients/decision.el"
import { Dec } from "el:mathematics/proof/propositions.el"
import { Prop, Quot, Type, quotMk } from "el:language/proofs.el"
fn demo(A: Type(0), rA: fn(x: A, y: A): Prop, B: Type(0), rB: fn(x: B, y: B): Prop, P: fn(x: Quot(A, rA), y: Quot(B, rB)): Prop, decRep: fn(x: A, y: B): Dec(P(quotMk(A, rA, x), quotMk(B, rB, y))), x: Quot(A, rA), y: Quot(B, rB)): Dec(P(x, y)) =>
	quotDecideBinary<A: A, leftRelation: rA, B: B, rightRelation: rB>(P, decRep, x, y)
```
