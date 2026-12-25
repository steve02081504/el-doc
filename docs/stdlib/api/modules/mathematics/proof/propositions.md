# mathematics/proof/propositions.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/mathematics.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 否定与命题判定 {#api-a631f3539a22c7b5d95a}

源码：`src/stdlib/mathematics/proof/propositions.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/propositions.el#L1)

定义否定、蕴含和带证据的可判定性，并给出合取、析取与否定的构造性同余及推理规则。

## Not {#api-e16c408c9adec6467f0b}

源码：`src/stdlib/mathematics/proof/propositions.el:15` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/propositions.el#L15)

把命题映射为从该命题的证据推出矛盾的函数类型。

```el-signature
export fn Not(P: Prop): Prop
```

**返回类型**：[`Prop`](../../language/proofs.md#api-a376131941dc82f3eb3f)

### 示例：使用 Not

```el
import { Not } from "el:mathematics/proof/propositions.el"
import { Prop } from "el:language/proofs.el"
fn keep(P: Prop, evidence: Not(P)): Not(P) => evidence
```

## Implies {#api-d06ec7b51a6326b16ac5}

源码：`src/stdlib/mathematics/proof/propositions.el:24` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/propositions.el#L24)

构造两个命题之间的蕴含命题类型。

```el-signature
export fn Implies(P: Prop, Q: Prop): Prop
```

**返回类型**：[`Prop`](../../language/proofs.md#api-a376131941dc82f3eb3f)

### 示例：构造恒等蕴含证明

```el
import { Implies } from "el:mathematics/proof/propositions.el"
import { Prop } from "el:language/proofs.el"
fn idProof(P: Prop): Implies(P, P) => fn(p: P): P => p
```

## not_congr {#api-12a45e6980972e1b90c8}

源码：`src/stdlib/mathematics/proof/propositions.el:34` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/propositions.el#L34)

逻辑等价保持否定。

```el-signature
export fn not_congr(P: Prop, Q: Prop, equivalence: Iff(P, Q)): Iff(Not(P), Not(Q))
```

**返回类型**：[`Iff`](logic.md#api-2f2a898ef8f579618587)(`Not`(`P`), `Not`(`Q`))

未解析：`Not`、`P`、`Q`

### 示例：沿逻辑等价保持否定

```el
import { Not, not_congr } from "el:mathematics/proof/propositions.el"
import { Iff } from "el:mathematics/proof/logic.el"
import { Prop } from "el:language/proofs.el"
fn demo(P: Prop, Q: Prop, eq: Iff(P, Q)): Iff(Not(P), Not(Q)) => not_congr(P, Q, eq)
```

## Dec {#api-64fd59d2836e9b22fe40}

源码：`src/stdlib/mathematics/proof/propositions.el:51` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/propositions.el#L51)

携带命题证明或反证的可判定性数据类型；标签保留到运行期，证明载荷在检查后擦除。

```el-signature
export data Dec<P: Prop>: Type(0)
```

### 示例：对 Dec 判定结果做分支处理

```el
import { Dec, Not } from "el:mathematics/proof/propositions.el"
import { Or } from "el:mathematics/proof/logic.el"
import { Prop } from "el:language/proofs.el"
fn toOr(P: Prop, d: Dec(P)): Or(P, Not(P)) => match d {
	Dec.yes(p) => Or.inl(P, Not(P), p)
	Dec.no(np) => Or.inr(P, Not(P), np)
}
```

## and_self_iff {#api-5abbeb31c0dcaabc2c57}

源码：`src/stdlib/mathematics/proof/propositions.el:63` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/propositions.el#L63)

合取幂等律：And(P, P) 等价于 P。

```el-signature
export fn and_self_iff(P: Prop): Iff(And(P, P), P)
```

**返回类型**：[`Iff`](logic.md#api-2f2a898ef8f579618587)([`And`](logic.md#api-9556cb62a74531299a24)(`P`, `P`), `P`)

未解析：`P`

### 示例：使用合取幂等律

```el
import { and_self_iff } from "el:mathematics/proof/propositions.el"
import { And, Iff } from "el:mathematics/proof/logic.el"
import { Prop } from "el:language/proofs.el"
fn demo(P: Prop): Iff(And(P, P), P) => and_self_iff(P)
```

## and_not_self_iff {#api-b4dce6d4c47b9b42e0b3}

源码：`src/stdlib/mathematics/proof/propositions.el:76` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/propositions.el#L76)

矛盾律：And(P, Not(P)) 等价于 False。

```el-signature
export fn and_not_self_iff(P: Prop): Iff(And(P, Not(P)), False)
```

**返回类型**：[`Iff`](logic.md#api-2f2a898ef8f579618587)([`And`](logic.md#api-9556cb62a74531299a24)(`P`, `Not`(`P`)), [`False`](logic.md#api-4512f60da46ef938d1a1))

未解析：`P`、`Not`

### 示例：将 P 与 Not(P) 的合取归约为 False

```el
import { Not, and_not_self_iff } from "el:mathematics/proof/propositions.el"
import { And, False, Iff } from "el:mathematics/proof/logic.el"
import { Prop } from "el:language/proofs.el"
fn demo(P: Prop): Iff(And(P, Not(P)), False) => and_not_self_iff(P)
```

## not_and_self_iff {#api-07375e9123d40ed65978}

源码：`src/stdlib/mathematics/proof/propositions.el:89` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/propositions.el#L89)

矛盾律对称形式：And(Not(P), P) 等价于 False。

```el-signature
export fn not_and_self_iff(P: Prop): Iff(And(Not(P), P), False)
```

**返回类型**：[`Iff`](logic.md#api-2f2a898ef8f579618587)([`And`](logic.md#api-9556cb62a74531299a24)(`Not`(`P`), `P`), [`False`](logic.md#api-4512f60da46ef938d1a1))

未解析：`Not`、`P`

### 示例：将 Not(P) 与 P 的合取归约为 False

```el
import { Not, not_and_self_iff } from "el:mathematics/proof/propositions.el"
import { And, False, Iff } from "el:mathematics/proof/logic.el"
import { Prop } from "el:language/proofs.el"
fn demo(P: Prop): Iff(And(Not(P), P), False) => not_and_self_iff(P)
```

## and_imp {#api-9626941e39d67f7ceab6}

源码：`src/stdlib/mathematics/proof/propositions.el:103` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/propositions.el#L103)

合取的函子映射：同时变换合取的左右两项。

```el-signature
export fn and_imp(P: Prop, Q: Prop, R: Prop, S: Prop, first: fn(value: P): R, second: fn(value: Q): S, pair: And(P, Q)): And(R, S)
```

**返回类型**：[`And`](logic.md#api-9556cb62a74531299a24)(`R`, `S`)

未解析：`R`、`S`

### 示例：同时映射合取两项

```el
import { and_imp } from "el:mathematics/proof/propositions.el"
import { And } from "el:mathematics/proof/logic.el"
import { Prop } from "el:language/proofs.el"
fn demo(P: Prop, Q: Prop, R: Prop, S: Prop, f: fn(p: P): R, g: fn(q: Q): S, pair: And(P, Q)): And(R, S) =>
	and_imp(P, Q, R, S, f, g, pair)
```

## and_imp_left {#api-84b7309fa92db90b6e6b}

源码：`src/stdlib/mathematics/proof/propositions.el:115` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/propositions.el#L115)

仅变换合取的左项。

```el-signature
export fn and_imp_left(P: Prop, Q: Prop, R: Prop, implication: fn(value: P): Q, pair: And(P, R)): And(Q, R)
```

**返回类型**：[`And`](logic.md#api-9556cb62a74531299a24)(`Q`, `R`)

未解析：`Q`、`R`

### 示例：仅映射合取左项

```el
import { and_imp_left } from "el:mathematics/proof/propositions.el"
import { And } from "el:mathematics/proof/logic.el"
import { Prop } from "el:language/proofs.el"
fn demo(P: Prop, Q: Prop, R: Prop, f: fn(p: P): Q, pair: And(P, R)): And(Q, R) =>
	and_imp_left(P, Q, R, f, pair)
```

## and_imp_right {#api-8f3d1967d8f7f76e8993}

源码：`src/stdlib/mathematics/proof/propositions.el:127` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/propositions.el#L127)

仅变换合取的右项。

```el-signature
export fn and_imp_right(P: Prop, Q: Prop, R: Prop, implication: fn(value: P): Q, pair: And(R, P)): And(R, Q)
```

**返回类型**：[`And`](logic.md#api-9556cb62a74531299a24)(`R`, `Q`)

未解析：`R`、`Q`

### 示例：仅映射合取右项

```el
import { and_imp_right } from "el:mathematics/proof/propositions.el"
import { And } from "el:mathematics/proof/logic.el"
import { Prop } from "el:language/proofs.el"
fn demo(P: Prop, Q: Prop, R: Prop, f: fn(p: P): Q, pair: And(R, P)): And(R, Q) =>
	and_imp_right(P, Q, R, f, pair)
```

## and_congr {#api-c16994fb262e4036d58a}

源码：`src/stdlib/mathematics/proof/propositions.el:139` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/propositions.el#L139)

合取对逻辑等价的同余性。

```el-signature
export fn and_congr(P: Prop, Q: Prop, R: Prop, S: Prop, first: Iff(P, R), second: Iff(Q, S)): Iff(And(P, Q), And(R, S))
```

**返回类型**：[`Iff`](logic.md#api-2f2a898ef8f579618587)([`And`](logic.md#api-9556cb62a74531299a24)(`P`, `Q`), [`And`](logic.md#api-9556cb62a74531299a24)(`R`, `S`))

未解析：`P`、`Q`、`R`、`S`

### 示例：组合两侧等价得到合取等价

```el
import { and_congr } from "el:mathematics/proof/propositions.el"
import { And, Iff } from "el:mathematics/proof/logic.el"
import { Prop } from "el:language/proofs.el"
fn demo(P: Prop, Q: Prop, R: Prop, S: Prop, eq1: Iff(P, R), eq2: Iff(Q, S)): Iff(And(P, Q), And(R, S)) =>
	and_congr(P, Q, R, S, eq1, eq2)
```

## and_congr_left {#api-f9016ced0a4ca0d8c419}

源码：`src/stdlib/mathematics/proof/propositions.el:153` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/propositions.el#L153)

合取左项对逻辑等价的同余性。

```el-signature
export fn and_congr_left(P: Prop, Q: Prop, R: Prop, equivalence: Iff(P, Q)): Iff(And(P, R), And(Q, R))
```

**返回类型**：[`Iff`](logic.md#api-2f2a898ef8f579618587)([`And`](logic.md#api-9556cb62a74531299a24)(`P`, `R`), [`And`](logic.md#api-9556cb62a74531299a24)(`Q`, `R`))

未解析：`P`、`R`、`Q`

### 示例：替换合取左项

```el
import { and_congr_left } from "el:mathematics/proof/propositions.el"
import { And, Iff } from "el:mathematics/proof/logic.el"
import { Prop } from "el:language/proofs.el"
fn demo(P: Prop, Q: Prop, R: Prop, eq: Iff(P, Q)): Iff(And(P, R), And(Q, R)) =>
	and_congr_left(P, Q, R, eq)
```

## and_congr_right {#api-ef435ce05a954642ae80}

源码：`src/stdlib/mathematics/proof/propositions.el:165` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/propositions.el#L165)

合取右项对逻辑等价的同余性。

```el-signature
export fn and_congr_right(P: Prop, Q: Prop, R: Prop, equivalence: Iff(Q, R)): Iff(And(P, Q), And(P, R))
```

**返回类型**：[`Iff`](logic.md#api-2f2a898ef8f579618587)([`And`](logic.md#api-9556cb62a74531299a24)(`P`, `Q`), [`And`](logic.md#api-9556cb62a74531299a24)(`P`, `R`))

未解析：`P`、`Q`、`R`

### 示例：替换合取右项

```el
import { and_congr_right } from "el:mathematics/proof/propositions.el"
import { And, Iff } from "el:mathematics/proof/logic.el"
import { Prop } from "el:language/proofs.el"
fn demo(P: Prop, Q: Prop, R: Prop, eq: Iff(Q, R)): Iff(And(P, Q), And(P, R)) =>
	and_congr_right(P, Q, R, eq)
```

## not_and_of_not_left {#api-1df6f3b285ad74d46ffa}

源码：`src/stdlib/mathematics/proof/propositions.el:176` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/propositions.el#L176)

左项不成立则整个合取不成立。

```el-signature
export fn not_and_of_not_left(P: Prop, Q: Prop, not_p: Not(P)): Not(And(P, Q))
```

**返回类型**：`Not`([`And`](logic.md#api-9556cb62a74531299a24)(`P`, `Q`))

未解析：`Not`、`P`、`Q`

### 示例：由左项反证推出合取反证

```el
import { Not, not_and_of_not_left } from "el:mathematics/proof/propositions.el"
import { And } from "el:mathematics/proof/logic.el"
import { Prop } from "el:language/proofs.el"
fn demo(P: Prop, Q: Prop, np: Not(P)): Not(And(P, Q)) => not_and_of_not_left(P, Q, np)
```

## not_and_of_not_right {#api-b7c24058d1568bebbf10}

源码：`src/stdlib/mathematics/proof/propositions.el:187` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/propositions.el#L187)

右项不成立则整个合取不成立。

```el-signature
export fn not_and_of_not_right(P: Prop, Q: Prop, not_q: Not(Q)): Not(And(P, Q))
```

**返回类型**：`Not`([`And`](logic.md#api-9556cb62a74531299a24)(`P`, `Q`))

未解析：`Not`、`P`、`Q`

### 示例：由右项反证推出合取反证

```el
import { Not, not_and_of_not_right } from "el:mathematics/proof/propositions.el"
import { And } from "el:mathematics/proof/logic.el"
import { Prop } from "el:language/proofs.el"
fn demo(P: Prop, Q: Prop, nq: Not(Q)): Not(And(P, Q)) => not_and_of_not_right(P, Q, nq)
```

## and_iff_left {#api-e35cc4e475d14ae8b8be}

源码：`src/stdlib/mathematics/proof/propositions.el:198` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/propositions.el#L198)

已知右项成立时，合取消去右项等价于左项。

```el-signature
export fn and_iff_left(P: Prop, Q: Prop, q: Q): Iff(And(P, Q), P)
```

**返回类型**：[`Iff`](logic.md#api-2f2a898ef8f579618587)([`And`](logic.md#api-9556cb62a74531299a24)(`P`, `Q`), `P`)

未解析：`P`、`Q`

### 示例：消去已知成立的合取右项

```el
import { and_iff_left } from "el:mathematics/proof/propositions.el"
import { And, Iff } from "el:mathematics/proof/logic.el"
import { Prop } from "el:language/proofs.el"
fn demo(P: Prop, Q: Prop, q: Q): Iff(And(P, Q), P) => and_iff_left(P, Q, q)
```

## and_iff_right {#api-f49bd37d5c64e0faa43b}

源码：`src/stdlib/mathematics/proof/propositions.el:211` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/propositions.el#L211)

已知左项成立时，合取消去左项等价于右项。

```el-signature
export fn and_iff_right(P: Prop, Q: Prop, p: P): Iff(And(P, Q), Q)
```

**返回类型**：[`Iff`](logic.md#api-2f2a898ef8f579618587)([`And`](logic.md#api-9556cb62a74531299a24)(`P`, `Q`), `Q`)

未解析：`P`、`Q`

### 示例：消去已知成立的合取左项

```el
import { and_iff_right } from "el:mathematics/proof/propositions.el"
import { And, Iff } from "el:mathematics/proof/logic.el"
import { Prop } from "el:language/proofs.el"
fn demo(P: Prop, Q: Prop, p: P): Iff(And(P, Q), Q) => and_iff_right(P, Q, p)
```

## or_self_iff {#api-844582ff82dac9252d23}

源码：`src/stdlib/mathematics/proof/propositions.el:224` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/propositions.el#L224)

析取幂等律：Or(P, P) 等价于 P。

```el-signature
export fn or_self_iff(P: Prop): Iff(Or(P, P), P)
```

**返回类型**：[`Iff`](logic.md#api-2f2a898ef8f579618587)([`Or`](logic.md#api-883c6fb1365763b35a69)(`P`, `P`), `P`)

未解析：`P`

### 示例：使用析取幂等律

```el
import { or_self_iff } from "el:mathematics/proof/propositions.el"
import { Iff, Or } from "el:mathematics/proof/logic.el"
import { Prop } from "el:language/proofs.el"
fn demo(P: Prop): Iff(Or(P, P), P) => or_self_iff(P)
```

## not_or_intro {#api-1c78867211e722f706df}

源码：`src/stdlib/mathematics/proof/propositions.el:240` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/propositions.el#L240)

两项均不成立则析取不成立。

```el-signature
export fn not_or_intro(P: Prop, Q: Prop, not_p: Not(P), not_q: Not(Q)): Not(Or(P, Q))
```

**返回类型**：`Not`([`Or`](logic.md#api-883c6fb1365763b35a69)(`P`, `Q`))

未解析：`Not`、`P`、`Q`

### 示例：由两分支反证构造析取反证

```el
import { Not, not_or_intro } from "el:mathematics/proof/propositions.el"
import { Or } from "el:mathematics/proof/logic.el"
import { Prop } from "el:language/proofs.el"
fn demo(P: Prop, Q: Prop, np: Not(P), nq: Not(Q)): Not(Or(P, Q)) => not_or_intro(P, Q, np, nq)
```

## or_map {#api-96fbcd7f0e27ca2a8347}

源码：`src/stdlib/mathematics/proof/propositions.el:255` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/propositions.el#L255)

析取的函子映射：同时变换析取的左右分支。

```el-signature
export fn or_map(P: Prop, Q: Prop, R: Prop, S: Prop, first: fn(value: P): R, second: fn(value: Q): S, choice: Or(P, Q)): Or(R, S)
```

**返回类型**：[`Or`](logic.md#api-883c6fb1365763b35a69)(`R`, `S`)

未解析：`R`、`S`

### 示例：同时映射析取左右分支

```el
import { or_map } from "el:mathematics/proof/propositions.el"
import { Or } from "el:mathematics/proof/logic.el"
import { Prop } from "el:language/proofs.el"
fn demo(P: Prop, Q: Prop, R: Prop, S: Prop, f: fn(p: P): R, g: fn(q: Q): S, choice: Or(P, Q)): Or(R, S) =>
	or_map(P, Q, R, S, f, g, choice)
```

## or_map_left {#api-1a89ecfbe0fe5f65198d}

源码：`src/stdlib/mathematics/proof/propositions.el:269` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/propositions.el#L269)

仅变换析取的左分支。

```el-signature
export fn or_map_left(P: Prop, Q: Prop, R: Prop, implication: fn(value: P): Q, choice: Or(P, R)): Or(Q, R)
```

**返回类型**：[`Or`](logic.md#api-883c6fb1365763b35a69)(`Q`, `R`)

未解析：`Q`、`R`

### 示例：仅映射析取左分支

```el
import { or_map_left } from "el:mathematics/proof/propositions.el"
import { Or } from "el:mathematics/proof/logic.el"
import { Prop } from "el:language/proofs.el"
fn demo(P: Prop, Q: Prop, R: Prop, f: fn(p: P): Q, choice: Or(P, R)): Or(Q, R) =>
	or_map_left(P, Q, R, f, choice)
```

## or_map_right {#api-0296a847e2aaf21c5e17}

源码：`src/stdlib/mathematics/proof/propositions.el:283` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/propositions.el#L283)

仅变换析取的右分支。

```el-signature
export fn or_map_right(P: Prop, Q: Prop, R: Prop, implication: fn(value: P): Q, choice: Or(R, P)): Or(R, Q)
```

**返回类型**：[`Or`](logic.md#api-883c6fb1365763b35a69)(`R`, `Q`)

未解析：`R`、`Q`

### 示例：仅映射析取右分支

```el
import { or_map_right } from "el:mathematics/proof/propositions.el"
import { Or } from "el:mathematics/proof/logic.el"
import { Prop } from "el:language/proofs.el"
fn demo(P: Prop, Q: Prop, R: Prop, f: fn(p: P): Q, choice: Or(R, P)): Or(R, Q) =>
	or_map_right(P, Q, R, f, choice)
```

## or_congr {#api-68ad69c00926bc2e7003}

源码：`src/stdlib/mathematics/proof/propositions.el:297` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/propositions.el#L297)

析取对逻辑等价的同余性。

```el-signature
export fn or_congr(P: Prop, Q: Prop, R: Prop, S: Prop, first: Iff(P, R), second: Iff(Q, S)): Iff(Or(P, Q), Or(R, S))
```

**返回类型**：[`Iff`](logic.md#api-2f2a898ef8f579618587)([`Or`](logic.md#api-883c6fb1365763b35a69)(`P`, `Q`), [`Or`](logic.md#api-883c6fb1365763b35a69)(`R`, `S`))

未解析：`P`、`Q`、`R`、`S`

### 示例：组合两侧等价得到析取等价

```el
import { or_congr } from "el:mathematics/proof/propositions.el"
import { Iff, Or } from "el:mathematics/proof/logic.el"
import { Prop } from "el:language/proofs.el"
fn demo(P: Prop, Q: Prop, R: Prop, S: Prop, eq1: Iff(P, R), eq2: Iff(Q, S)): Iff(Or(P, Q), Or(R, S)) =>
	or_congr(P, Q, R, S, eq1, eq2)
```

## or_congr_left {#api-7e22a36a0529af2fb710}

源码：`src/stdlib/mathematics/proof/propositions.el:311` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/propositions.el#L311)

析取左分支对逻辑等价的同余性。

```el-signature
export fn or_congr_left(P: Prop, Q: Prop, R: Prop, equivalence: Iff(P, Q)): Iff(Or(P, R), Or(Q, R))
```

**返回类型**：[`Iff`](logic.md#api-2f2a898ef8f579618587)([`Or`](logic.md#api-883c6fb1365763b35a69)(`P`, `R`), [`Or`](logic.md#api-883c6fb1365763b35a69)(`Q`, `R`))

未解析：`P`、`R`、`Q`

### 示例：替换析取左分支

```el
import { or_congr_left } from "el:mathematics/proof/propositions.el"
import { Iff, Or } from "el:mathematics/proof/logic.el"
import { Prop } from "el:language/proofs.el"
fn demo(P: Prop, Q: Prop, R: Prop, eq: Iff(P, Q)): Iff(Or(P, R), Or(Q, R)) =>
	or_congr_left(P, Q, R, eq)
```

## or_congr_right {#api-d6283ecbe65a858bf556}

源码：`src/stdlib/mathematics/proof/propositions.el:323` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/propositions.el#L323)

析取右分支对逻辑等价的同余性。

```el-signature
export fn or_congr_right(P: Prop, Q: Prop, R: Prop, equivalence: Iff(Q, R)): Iff(Or(P, Q), Or(P, R))
```

**返回类型**：[`Iff`](logic.md#api-2f2a898ef8f579618587)([`Or`](logic.md#api-883c6fb1365763b35a69)(`P`, `Q`), [`Or`](logic.md#api-883c6fb1365763b35a69)(`P`, `R`))

未解析：`P`、`Q`、`R`

### 示例：替换析取右分支

```el
import { or_congr_right } from "el:mathematics/proof/propositions.el"
import { Iff, Or } from "el:mathematics/proof/logic.el"
import { Prop } from "el:language/proofs.el"
fn demo(P: Prop, Q: Prop, R: Prop, eq: Iff(Q, R)): Iff(Or(P, Q), Or(P, R)) =>
	or_congr_right(P, Q, R, eq)
```

## or_iff_left {#api-b0a1ebeb78005231d9cb}

源码：`src/stdlib/mathematics/proof/propositions.el:334` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/propositions.el#L334)

已知右项不成立时，析取消去右项等价于左项。

```el-signature
export fn or_iff_left(P: Prop, Q: Prop, not_q: Not(Q)): Iff(Or(P, Q), P)
```

**返回类型**：[`Iff`](logic.md#api-2f2a898ef8f579618587)([`Or`](logic.md#api-883c6fb1365763b35a69)(`P`, `Q`), `P`)

未解析：`P`、`Q`

### 示例：消去已知不成立的析取右项

```el
import { Not, or_iff_left } from "el:mathematics/proof/propositions.el"
import { Iff, Or } from "el:mathematics/proof/logic.el"
import { Prop } from "el:language/proofs.el"
fn demo(P: Prop, Q: Prop, nq: Not(Q)): Iff(Or(P, Q), P) => or_iff_left(P, Q, nq)
```

## or_iff_right {#api-88d5e6532211a2d38d1f}

源码：`src/stdlib/mathematics/proof/propositions.el:350` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/propositions.el#L350)

已知左项不成立时，析取消去左项等价于右项。

```el-signature
export fn or_iff_right(P: Prop, Q: Prop, not_p: Not(P)): Iff(Or(P, Q), Q)
```

**返回类型**：[`Iff`](logic.md#api-2f2a898ef8f579618587)([`Or`](logic.md#api-883c6fb1365763b35a69)(`P`, `Q`), `Q`)

未解析：`P`、`Q`

### 示例：消去已知不成立的析取左项

```el
import { Not, or_iff_right } from "el:mathematics/proof/propositions.el"
import { Iff, Or } from "el:mathematics/proof/logic.el"
import { Prop } from "el:language/proofs.el"
fn demo(P: Prop, Q: Prop, np: Not(P)): Iff(Or(P, Q), Q) => or_iff_right(P, Q, np)
```

## not_imp_of_and_not {#api-618f571e76a8c2813f30}

源码：`src/stdlib/mathematics/proof/propositions.el:367` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/propositions.el#L367)

已知前提成立且结论不成立时，蕴含不成立。

```el-signature
export fn not_imp_of_and_not(P: Prop, Q: Prop, pair: And(P, Not(Q))): Not(Implies(P, Q))
```

**返回类型**：`Not`(`Implies`(`P`, `Q`))

未解析：`Not`、`Implies`、`P`、`Q`

### 示例：由前提成立与结论否定反驳蕴含

```el
import { Implies, Not, not_imp_of_and_not } from "el:mathematics/proof/propositions.el"
import { And } from "el:mathematics/proof/logic.el"
import { Prop } from "el:language/proofs.el"
fn demo(P: Prop, Q: Prop, pair: And(P, Not(Q))): Not(Implies(P, Q)) =>
	not_imp_of_and_not(P, Q, pair)
```

## or_imp {#api-a883a6a8632f9dc8957e}

源码：`src/stdlib/mathematics/proof/propositions.el:379` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/propositions.el#L379)

从析取出发的蕴含等价于两条分支蕴含的合取。

```el-signature
export fn or_imp(P: Prop, Q: Prop, R: Prop): Iff(Implies(Or(P, Q), R), And(Implies(P, R), Implies(Q, R)))
```

**返回类型**：[`Iff`](logic.md#api-2f2a898ef8f579618587)(`Implies`([`Or`](logic.md#api-883c6fb1365763b35a69)(`P`, `Q`), `R`), [`And`](logic.md#api-9556cb62a74531299a24)(`Implies`(`P`, `R`), `Implies`(`Q`, `R`)))

未解析：`Implies`、`P`、`Q`、`R`

### 示例：将析取蕴含拆分为分支蕴含合取

```el
import { Implies, or_imp } from "el:mathematics/proof/propositions.el"
import { And, Iff, Or } from "el:mathematics/proof/logic.el"
import { Prop } from "el:language/proofs.el"
fn demo(P: Prop, Q: Prop, R: Prop): Iff(Implies(Or(P, Q), R), And(Implies(P, R), Implies(Q, R))) =>
	or_imp(P, Q, R)
```

## not_or {#api-95d2ac63a3f995dc0fa1}

源码：`src/stdlib/mathematics/proof/propositions.el:399` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/propositions.el#L399)

构造性德摩根律：析取的否定等价于两项否定的合取。

```el-signature
export fn not_or(P: Prop, Q: Prop): Iff(Not(Or(P, Q)), And(Not(P), Not(Q)))
```

**返回类型**：[`Iff`](logic.md#api-2f2a898ef8f579618587)(`Not`([`Or`](logic.md#api-883c6fb1365763b35a69)(`P`, `Q`)), [`And`](logic.md#api-9556cb62a74531299a24)(`Not`(`P`), `Not`(`Q`)))

未解析：`Not`、`P`、`Q`

### 示例：将析取的否定转为两项否定的合取

```el
import { Not, not_or } from "el:mathematics/proof/propositions.el"
import { And, Iff, Or } from "el:mathematics/proof/logic.el"
import { Prop } from "el:language/proofs.el"
fn demo(P: Prop, Q: Prop): Iff(Not(Or(P, Q)), And(Not(P), Not(Q))) => not_or(P, Q)
```

## not_and_of_not_or_not {#api-209d8e92ee92c003c0ea}

源码：`src/stdlib/mathematics/proof/propositions.el:410` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/propositions.el#L410)

两项至少有一项不成立则合取不成立。

```el-signature
export fn not_and_of_not_or_not(P: Prop, Q: Prop, choice: Or(Not(P), Not(Q))): Not(And(P, Q))
```

**返回类型**：`Not`([`And`](logic.md#api-9556cb62a74531299a24)(`P`, `Q`))

未解析：`Not`、`P`、`Q`

### 示例：由否定析取推出合取否定

```el
import { Not, not_and_of_not_or_not } from "el:mathematics/proof/propositions.el"
import { And, Or } from "el:mathematics/proof/logic.el"
import { Prop } from "el:language/proofs.el"
fn demo(P: Prop, Q: Prop, choice: Or(Not(P), Not(Q))): Not(And(P, Q)) =>
	not_and_of_not_or_not(P, Q, choice)
```

## not_and_iff_of_em {#api-1ee46e285eb9e6b72710}

源码：`src/stdlib/mathematics/proof/propositions.el:424` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/propositions.el#L424)

在显式给定左项排中律时，合取的否定等价于至少一项否定。

```el-signature
export fn not_and_iff_of_em(P: Prop, Q: Prop, excluded: Or(P, Not(P))): Iff(Not(And(P, Q)), Or(Not(P), Not(Q)))
```

**返回类型**：[`Iff`](logic.md#api-2f2a898ef8f579618587)(`Not`([`And`](logic.md#api-9556cb62a74531299a24)(`P`, `Q`)), [`Or`](logic.md#api-883c6fb1365763b35a69)(`Not`(`P`), `Not`(`Q`)))

未解析：`Not`、`P`、`Q`

### 示例：借助左项排中律展开合取否定

```el
import { Not, not_and_iff_of_em } from "el:mathematics/proof/propositions.el"
import { And, Iff, Or } from "el:mathematics/proof/logic.el"
import { Prop } from "el:language/proofs.el"
fn demo(P: Prop, Q: Prop, em: Or(P, Not(P))): Iff(Not(And(P, Q)), Or(Not(P), Not(Q))) =>
	not_and_iff_of_em(P, Q, em)
```

## imp_and {#api-fcc1222df06a5feec322}

源码：`src/stdlib/mathematics/proof/propositions.el:441` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/propositions.el#L441)

任意层级载体 A 上的常值全称量化对合取的分配律。

```el-signature
export fn imp_and(A: Sort(u), P: Prop, Q: Prop): Iff(constantProp(A, And(P, Q)), And(constantProp(A, P), constantProp(A, Q)))
```

**返回类型**：[`Iff`](logic.md#api-2f2a898ef8f579618587)(`constantProp`(`A`, [`And`](logic.md#api-9556cb62a74531299a24)(`P`, `Q`)), [`And`](logic.md#api-9556cb62a74531299a24)(`constantProp`(`A`, `P`), `constantProp`(`A`, `Q`)))

未解析：`constantProp`、`A`、`P`、`Q`

### 示例：拆分以载体 A 为前提的合取结论

```el
import { imp_and } from "el:mathematics/proof/propositions.el"
import { And, Iff } from "el:mathematics/proof/logic.el"
import { Prop, Type } from "el:language/proofs.el"
fn demo(A: Type(0), P: Prop, Q: Prop): Iff(forall(x: A) => And(P, Q), And(forall(x: A) => P, forall(x: A) => Q)) =>
	imp_and(A, P, Q)
```

## not_not_em {#api-224fa7c8f07f191bd062}

源码：`src/stdlib/mathematics/proof/propositions.el:458` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/propositions.el#L458)

排中律的双重否定在构造性逻辑中恒成立。

```el-signature
export fn not_not_em(P: Prop): Not(Not(Or(P, Not(P))))
```

**返回类型**：`Not`(`Not`([`Or`](logic.md#api-883c6fb1365763b35a69)(`P`, `Not`(`P`))))

未解析：`Not`、`P`

### 示例：构造排中律的双重否定证据

```el
import { Not, not_not_em } from "el:mathematics/proof/propositions.el"
import { Or } from "el:mathematics/proof/logic.el"
import { Prop } from "el:language/proofs.el"
fn demo(P: Prop): Not(Not(Or(P, Not(P)))) => not_not_em(P)
```
