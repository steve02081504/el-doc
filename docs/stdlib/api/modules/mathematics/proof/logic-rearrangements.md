# mathematics/proof/logic-rearrangements.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/mathematics.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 命题重排与分配等价 {#api-bdf69baa6d286431cb09}

源码：`src/stdlib/mathematics/proof/logic-rearrangements.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/logic-rearrangements.el#L1)

提供合取与析取的结合律、交换重排、幂等吸收、分配律，以及合取前提的蕴含柯里化等价。

## iff_true_intro {#api-3ca9080ec4db8c6b517c}

源码：`src/stdlib/mathematics/proof/logic-rearrangements.el:17` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/logic-rearrangements.el#L17)

已知命题 P 成立时，P 等价于 True。

```el-signature
export fn iff_true_intro(P: Prop, proof: P): Iff(P, True)
```

**返回类型**：[`Iff`](logic.md#api-2f2a898ef8f579618587)(`P`, [`True`](logic.md#api-e5d56dea4b75387e764d))

未解析：`P`

### 示例：将已证命题与 True 建立等价

```el
import { iff_true_intro } from "el:mathematics/proof/logic-rearrangements.el"
import { Prop } from "el:language/proofs.el"
import { True, Iff } from "el:mathematics/proof/logic.el"
fn demo(P: Prop, proof: P): Iff(P, True) => iff_true_intro(P, proof)
```

## and_assoc {#api-190b0a89a518a4c7d6d1}

源码：`src/stdlib/mathematics/proof/logic-rearrangements.el:28` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/logic-rearrangements.el#L28)

合取结合律：And(And(P, Q), R) 等价于 And(P, And(Q, R))。

```el-signature
export fn and_assoc(P: Prop, Q: Prop, R: Prop): Iff(And(And(P, Q), R), And(P, And(Q, R)))
```

**返回类型**：[`Iff`](logic.md#api-2f2a898ef8f579618587)([`And`](logic.md#api-9556cb62a74531299a24)([`And`](logic.md#api-9556cb62a74531299a24)(`P`, `Q`), `R`), [`And`](logic.md#api-9556cb62a74531299a24)(`P`, [`And`](logic.md#api-9556cb62a74531299a24)(`Q`, `R`)))

未解析：`P`、`Q`、`R`

### 示例：重结合三元合取

```el
import { and_assoc } from "el:mathematics/proof/logic-rearrangements.el"
import { Prop } from "el:language/proofs.el"
import { And, Iff } from "el:mathematics/proof/logic.el"
fn demo(P: Prop, Q: Prop, R: Prop): Iff(And(And(P, Q), R), And(P, And(Q, R))) => and_assoc(P, Q, R)
```

## and_left_comm {#api-95700aa74cfe48eb8f66}

源码：`src/stdlib/mathematics/proof/logic-rearrangements.el:46` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/logic-rearrangements.el#L46)

合取左交换律：交换右结合三元合取的前两项。

```el-signature
export fn and_left_comm(P: Prop, Q: Prop, R: Prop): Iff(And(P, And(Q, R)), And(Q, And(P, R)))
```

**返回类型**：[`Iff`](logic.md#api-2f2a898ef8f579618587)([`And`](logic.md#api-9556cb62a74531299a24)(`P`, [`And`](logic.md#api-9556cb62a74531299a24)(`Q`, `R`)), [`And`](logic.md#api-9556cb62a74531299a24)(`Q`, [`And`](logic.md#api-9556cb62a74531299a24)(`P`, `R`)))

未解析：`P`、`Q`、`R`

### 示例：交换右结合合取的前两项

```el
import { and_left_comm } from "el:mathematics/proof/logic-rearrangements.el"
import { Prop } from "el:language/proofs.el"
import { And, Iff } from "el:mathematics/proof/logic.el"
fn demo(P: Prop, Q: Prop, R: Prop): Iff(And(P, And(Q, R)), And(Q, And(P, R))) => and_left_comm(P, Q, R)
```

## and_right_comm {#api-db19fccfb1d1684bba3c}

源码：`src/stdlib/mathematics/proof/logic-rearrangements.el:62` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/logic-rearrangements.el#L62)

合取右交换律：交换左结合三元合取的后两项。

```el-signature
export fn and_right_comm(P: Prop, Q: Prop, R: Prop): Iff(And(And(P, Q), R), And(And(P, R), Q))
```

**返回类型**：[`Iff`](logic.md#api-2f2a898ef8f579618587)([`And`](logic.md#api-9556cb62a74531299a24)([`And`](logic.md#api-9556cb62a74531299a24)(`P`, `Q`), `R`), [`And`](logic.md#api-9556cb62a74531299a24)([`And`](logic.md#api-9556cb62a74531299a24)(`P`, `R`), `Q`))

未解析：`P`、`Q`、`R`

### 示例：交换左结合合取的后两项

```el
import { and_right_comm } from "el:mathematics/proof/logic-rearrangements.el"
import { Prop } from "el:language/proofs.el"
import { And, Iff } from "el:mathematics/proof/logic.el"
fn demo(P: Prop, Q: Prop, R: Prop): Iff(And(And(P, Q), R), And(And(P, R), Q)) => and_right_comm(P, Q, R)
```

## and_rotate {#api-bcdf3f7e46644ebff832}

源码：`src/stdlib/mathematics/proof/logic-rearrangements.el:75` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/logic-rearrangements.el#L75)

三元合取轮换等价：And(P, And(Q, R)) 等价于 And(Q, And(R, P))。

```el-signature
export fn and_rotate(P: Prop, Q: Prop, R: Prop): Iff(And(P, And(Q, R)), And(Q, And(R, P)))
```

**返回类型**：[`Iff`](logic.md#api-2f2a898ef8f579618587)([`And`](logic.md#api-9556cb62a74531299a24)(`P`, [`And`](logic.md#api-9556cb62a74531299a24)(`Q`, `R`)), [`And`](logic.md#api-9556cb62a74531299a24)(`Q`, [`And`](logic.md#api-9556cb62a74531299a24)(`R`, `P`)))

未解析：`P`、`Q`、`R`

### 示例：轮换三元合取的各项顺序

```el
import { and_rotate } from "el:mathematics/proof/logic-rearrangements.el"
import { Prop } from "el:language/proofs.el"
import { And, Iff } from "el:mathematics/proof/logic.el"
fn demo(P: Prop, Q: Prop, R: Prop): Iff(And(P, And(Q, R)), And(Q, And(R, P))) => and_rotate(P, Q, R)
```

## and_and_and_comm {#api-23ec38c491beab51806f}

源码：`src/stdlib/mathematics/proof/logic-rearrangements.el:96` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/logic-rearrangements.el#L96)

四元合取分组转置：And(And(P, Q), And(R, S)) 等价于 And(And(P, R), And(Q, S))。

```el-signature
export fn and_and_and_comm(P: Prop, Q: Prop, R: Prop, S: Prop): Iff(And(And(P, Q), And(R, S)), And(And(P, R), And(Q, S)))
```

**返回类型**：[`Iff`](logic.md#api-2f2a898ef8f579618587)([`And`](logic.md#api-9556cb62a74531299a24)([`And`](logic.md#api-9556cb62a74531299a24)(`P`, `Q`), [`And`](logic.md#api-9556cb62a74531299a24)(`R`, `S`)), [`And`](logic.md#api-9556cb62a74531299a24)([`And`](logic.md#api-9556cb62a74531299a24)(`P`, `R`), [`And`](logic.md#api-9556cb62a74531299a24)(`Q`, `S`)))

未解析：`P`、`Q`、`R`、`S`

### 示例：转置四元合取的分组结构

```el
import { and_and_and_comm } from "el:mathematics/proof/logic-rearrangements.el"
import { Prop } from "el:language/proofs.el"
import { And, Iff } from "el:mathematics/proof/logic.el"
fn demo(P: Prop, Q: Prop, R: Prop, S: Prop): Iff(And(And(P, Q), And(R, S)), And(And(P, R), And(Q, S))) =>
	and_and_and_comm(P, Q, R, S)
```

## and_and_left {#api-cfd5c7485693aa8fa787}

源码：`src/stdlib/mathematics/proof/logic-rearrangements.el:109` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/logic-rearrangements.el#L109)

合取左自拷贝分配：And(P, And(Q, R)) 等价于 And(And(P, Q), And(P, R))。

```el-signature
export fn and_and_left(P: Prop, Q: Prop, R: Prop): Iff(And(P, And(Q, R)), And(And(P, Q), And(P, R)))
```

**返回类型**：[`Iff`](logic.md#api-2f2a898ef8f579618587)([`And`](logic.md#api-9556cb62a74531299a24)(`P`, [`And`](logic.md#api-9556cb62a74531299a24)(`Q`, `R`)), [`And`](logic.md#api-9556cb62a74531299a24)([`And`](logic.md#api-9556cb62a74531299a24)(`P`, `Q`), [`And`](logic.md#api-9556cb62a74531299a24)(`P`, `R`)))

未解析：`P`、`Q`、`R`

### 示例：对合取执行左自拷贝分配

```el
import { and_and_left } from "el:mathematics/proof/logic-rearrangements.el"
import { Prop } from "el:language/proofs.el"
import { And, Iff } from "el:mathematics/proof/logic.el"
fn demo(P: Prop, Q: Prop, R: Prop): Iff(And(P, And(Q, R)), And(And(P, Q), And(P, R))) => and_and_left(P, Q, R)
```

## and_and_right {#api-eaa2883d89e0d87f34cb}

源码：`src/stdlib/mathematics/proof/logic-rearrangements.el:126` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/logic-rearrangements.el#L126)

合取右自拷贝分配：And(And(P, Q), R) 等价于 And(And(P, R), And(Q, R))。

```el-signature
export fn and_and_right(P: Prop, Q: Prop, R: Prop): Iff(And(And(P, Q), R), And(And(P, R), And(Q, R)))
```

**返回类型**：[`Iff`](logic.md#api-2f2a898ef8f579618587)([`And`](logic.md#api-9556cb62a74531299a24)([`And`](logic.md#api-9556cb62a74531299a24)(`P`, `Q`), `R`), [`And`](logic.md#api-9556cb62a74531299a24)([`And`](logic.md#api-9556cb62a74531299a24)(`P`, `R`), [`And`](logic.md#api-9556cb62a74531299a24)(`Q`, `R`)))

未解析：`P`、`Q`、`R`

### 示例：对合取执行右自拷贝分配

```el
import { and_and_right } from "el:mathematics/proof/logic-rearrangements.el"
import { Prop } from "el:language/proofs.el"
import { And, Iff } from "el:mathematics/proof/logic.el"
fn demo(P: Prop, Q: Prop, R: Prop): Iff(And(And(P, Q), R), And(And(P, R), And(Q, R))) => and_and_right(P, Q, R)
```

## and_self_left {#api-d01fbf0e519350d60fa3}

源码：`src/stdlib/mathematics/proof/logic-rearrangements.el:143` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/logic-rearrangements.el#L143)

吸收左侧重复合取项：And(P, And(P, Q)) 等价于 And(P, Q)。

```el-signature
export fn and_self_left(P: Prop, Q: Prop): Iff(And(P, And(P, Q)), And(P, Q))
```

**返回类型**：[`Iff`](logic.md#api-2f2a898ef8f579618587)([`And`](logic.md#api-9556cb62a74531299a24)(`P`, [`And`](logic.md#api-9556cb62a74531299a24)(`P`, `Q`)), [`And`](logic.md#api-9556cb62a74531299a24)(`P`, `Q`))

未解析：`P`、`Q`

### 示例：吸收左侧重复的合取项

```el
import { and_self_left } from "el:mathematics/proof/logic-rearrangements.el"
import { Prop } from "el:language/proofs.el"
import { And, Iff } from "el:mathematics/proof/logic.el"
fn demo(P: Prop, Q: Prop): Iff(And(P, And(P, Q)), And(P, Q)) => and_self_left(P, Q)
```

## and_self_right {#api-4ca6dd3d34472449583f}

源码：`src/stdlib/mathematics/proof/logic-rearrangements.el:156` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/logic-rearrangements.el#L156)

吸收右侧重复合取项：And(And(P, Q), Q) 等价于 And(P, Q)。

```el-signature
export fn and_self_right(P: Prop, Q: Prop): Iff(And(And(P, Q), Q), And(P, Q))
```

**返回类型**：[`Iff`](logic.md#api-2f2a898ef8f579618587)([`And`](logic.md#api-9556cb62a74531299a24)([`And`](logic.md#api-9556cb62a74531299a24)(`P`, `Q`), `Q`), [`And`](logic.md#api-9556cb62a74531299a24)(`P`, `Q`))

未解析：`P`、`Q`

### 示例：吸收右侧重复的合取项

```el
import { and_self_right } from "el:mathematics/proof/logic-rearrangements.el"
import { Prop } from "el:language/proofs.el"
import { And, Iff } from "el:mathematics/proof/logic.el"
fn demo(P: Prop, Q: Prop): Iff(And(And(P, Q), Q), And(P, Q)) => and_self_right(P, Q)
```

## or_assoc {#api-6d2cd3abba33de751761}

源码：`src/stdlib/mathematics/proof/logic-rearrangements.el:169` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/logic-rearrangements.el#L169)

析取结合律：Or(Or(P, Q), R) 等价于 Or(P, Or(Q, R))。

```el-signature
export fn or_assoc(P: Prop, Q: Prop, R: Prop): Iff(Or(Or(P, Q), R), Or(P, Or(Q, R)))
```

**返回类型**：[`Iff`](logic.md#api-2f2a898ef8f579618587)([`Or`](logic.md#api-883c6fb1365763b35a69)([`Or`](logic.md#api-883c6fb1365763b35a69)(`P`, `Q`), `R`), [`Or`](logic.md#api-883c6fb1365763b35a69)(`P`, [`Or`](logic.md#api-883c6fb1365763b35a69)(`Q`, `R`)))

未解析：`P`、`Q`、`R`

### 示例：重结合三元析取

```el
import { or_assoc } from "el:mathematics/proof/logic-rearrangements.el"
import { Prop } from "el:language/proofs.el"
import { Or, Iff } from "el:mathematics/proof/logic.el"
fn demo(P: Prop, Q: Prop, R: Prop): Iff(Or(Or(P, Q), R), Or(P, Or(Q, R))) => or_assoc(P, Q, R)
```

## or_left_comm {#api-2f861ec720a67fcd3e9e}

源码：`src/stdlib/mathematics/proof/logic-rearrangements.el:202` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/logic-rearrangements.el#L202)

析取左交换律：交换右结合三元析取的前两项。

```el-signature
export fn or_left_comm(P: Prop, Q: Prop, R: Prop): Iff(Or(P, Or(Q, R)), Or(Q, Or(P, R)))
```

**返回类型**：[`Iff`](logic.md#api-2f2a898ef8f579618587)([`Or`](logic.md#api-883c6fb1365763b35a69)(`P`, [`Or`](logic.md#api-883c6fb1365763b35a69)(`Q`, `R`)), [`Or`](logic.md#api-883c6fb1365763b35a69)(`Q`, [`Or`](logic.md#api-883c6fb1365763b35a69)(`P`, `R`)))

未解析：`P`、`Q`、`R`

### 示例：交换右结合析取的前两项

```el
import { or_left_comm } from "el:mathematics/proof/logic-rearrangements.el"
import { Prop } from "el:language/proofs.el"
import { Or, Iff } from "el:mathematics/proof/logic.el"
fn demo(P: Prop, Q: Prop, R: Prop): Iff(Or(P, Or(Q, R)), Or(Q, Or(P, R))) => or_left_comm(P, Q, R)
```

## or_right_comm {#api-47e96ff4a4212615f32d}

源码：`src/stdlib/mathematics/proof/logic-rearrangements.el:223` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/logic-rearrangements.el#L223)

析取右交换律：交换左结合三元析取的后两项。

```el-signature
export fn or_right_comm(P: Prop, Q: Prop, R: Prop): Iff(Or(Or(P, Q), R), Or(Or(P, R), Q))
```

**返回类型**：[`Iff`](logic.md#api-2f2a898ef8f579618587)([`Or`](logic.md#api-883c6fb1365763b35a69)([`Or`](logic.md#api-883c6fb1365763b35a69)(`P`, `Q`), `R`), [`Or`](logic.md#api-883c6fb1365763b35a69)([`Or`](logic.md#api-883c6fb1365763b35a69)(`P`, `R`), `Q`))

未解析：`P`、`Q`、`R`

### 示例：交换左结合析取的后两项

```el
import { or_right_comm } from "el:mathematics/proof/logic-rearrangements.el"
import { Prop } from "el:language/proofs.el"
import { Or, Iff } from "el:mathematics/proof/logic.el"
fn demo(P: Prop, Q: Prop, R: Prop): Iff(Or(Or(P, Q), R), Or(Or(P, R), Q)) => or_right_comm(P, Q, R)
```

## or_or_or_comm {#api-9f795d440d772a862b34}

源码：`src/stdlib/mathematics/proof/logic-rearrangements.el:248` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/logic-rearrangements.el#L248)

四元析取分组转置：Or(Or(P, Q), Or(R, S)) 等价于 Or(Or(P, R), Or(Q, S))。

```el-signature
export fn or_or_or_comm(P: Prop, Q: Prop, R: Prop, S: Prop): Iff(Or(Or(P, Q), Or(R, S)), Or(Or(P, R), Or(Q, S)))
```

**返回类型**：[`Iff`](logic.md#api-2f2a898ef8f579618587)([`Or`](logic.md#api-883c6fb1365763b35a69)([`Or`](logic.md#api-883c6fb1365763b35a69)(`P`, `Q`), [`Or`](logic.md#api-883c6fb1365763b35a69)(`R`, `S`)), [`Or`](logic.md#api-883c6fb1365763b35a69)([`Or`](logic.md#api-883c6fb1365763b35a69)(`P`, `R`), [`Or`](logic.md#api-883c6fb1365763b35a69)(`Q`, `S`)))

未解析：`P`、`Q`、`R`、`S`

### 示例：转置四元析取的分组结构

```el
import { or_or_or_comm } from "el:mathematics/proof/logic-rearrangements.el"
import { Prop } from "el:language/proofs.el"
import { Or, Iff } from "el:mathematics/proof/logic.el"
fn demo(P: Prop, Q: Prop, R: Prop, S: Prop): Iff(Or(Or(P, Q), Or(R, S)), Or(Or(P, R), Or(Q, S))) =>
	or_or_or_comm(P, Q, R, S)
```

## or_or_distrib_left {#api-15ccb92bcbd827c9e9d6}

源码：`src/stdlib/mathematics/proof/logic-rearrangements.el:261` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/logic-rearrangements.el#L261)

析取左自拷贝分配：Or(P, Or(Q, R)) 等价于 Or(Or(P, Q), Or(P, R))。

```el-signature
export fn or_or_distrib_left(P: Prop, Q: Prop, R: Prop): Iff(Or(P, Or(Q, R)), Or(Or(P, Q), Or(P, R)))
```

**返回类型**：[`Iff`](logic.md#api-2f2a898ef8f579618587)([`Or`](logic.md#api-883c6fb1365763b35a69)(`P`, [`Or`](logic.md#api-883c6fb1365763b35a69)(`Q`, `R`)), [`Or`](logic.md#api-883c6fb1365763b35a69)([`Or`](logic.md#api-883c6fb1365763b35a69)(`P`, `Q`), [`Or`](logic.md#api-883c6fb1365763b35a69)(`P`, `R`)))

未解析：`P`、`Q`、`R`

### 示例：对析取执行左自拷贝分配

```el
import { or_or_distrib_left } from "el:mathematics/proof/logic-rearrangements.el"
import { Prop } from "el:language/proofs.el"
import { Or, Iff } from "el:mathematics/proof/logic.el"
fn demo(P: Prop, Q: Prop, R: Prop): Iff(Or(P, Or(Q, R)), Or(Or(P, Q), Or(P, R))) => or_or_distrib_left(P, Q, R)
```

## or_or_distrib_right {#api-945d42e8b1d00f1a0a44}

源码：`src/stdlib/mathematics/proof/logic-rearrangements.el:289` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/logic-rearrangements.el#L289)

析取右自拷贝分配：Or(Or(P, Q), R) 等价于 Or(Or(P, R), Or(Q, R))。

```el-signature
export fn or_or_distrib_right(P: Prop, Q: Prop, R: Prop): Iff(Or(Or(P, Q), R), Or(Or(P, R), Or(Q, R)))
```

**返回类型**：[`Iff`](logic.md#api-2f2a898ef8f579618587)([`Or`](logic.md#api-883c6fb1365763b35a69)([`Or`](logic.md#api-883c6fb1365763b35a69)(`P`, `Q`), `R`), [`Or`](logic.md#api-883c6fb1365763b35a69)([`Or`](logic.md#api-883c6fb1365763b35a69)(`P`, `R`), [`Or`](logic.md#api-883c6fb1365763b35a69)(`Q`, `R`)))

未解析：`P`、`Q`、`R`

### 示例：对析取执行右自拷贝分配

```el
import { or_or_distrib_right } from "el:mathematics/proof/logic-rearrangements.el"
import { Prop } from "el:language/proofs.el"
import { Or, Iff } from "el:mathematics/proof/logic.el"
fn demo(P: Prop, Q: Prop, R: Prop): Iff(Or(Or(P, Q), R), Or(Or(P, R), Or(Q, R))) => or_or_distrib_right(P, Q, R)
```

## or_rotate {#api-0047ce20d25f0eaace9c}

源码：`src/stdlib/mathematics/proof/logic-rearrangements.el:317` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/logic-rearrangements.el#L317)

三元析取轮换等价：Or(P, Or(Q, R)) 等价于 Or(Q, Or(R, P))。

```el-signature
export fn or_rotate(P: Prop, Q: Prop, R: Prop): Iff(Or(P, Or(Q, R)), Or(Q, Or(R, P)))
```

**返回类型**：[`Iff`](logic.md#api-2f2a898ef8f579618587)([`Or`](logic.md#api-883c6fb1365763b35a69)(`P`, [`Or`](logic.md#api-883c6fb1365763b35a69)(`Q`, `R`)), [`Or`](logic.md#api-883c6fb1365763b35a69)(`Q`, [`Or`](logic.md#api-883c6fb1365763b35a69)(`R`, `P`)))

未解析：`P`、`Q`、`R`

### 示例：轮换三元析取的各项顺序

```el
import { or_rotate } from "el:mathematics/proof/logic-rearrangements.el"
import { Prop } from "el:language/proofs.el"
import { Or, Iff } from "el:mathematics/proof/logic.el"
fn demo(P: Prop, Q: Prop, R: Prop): Iff(Or(P, Or(Q, R)), Or(Q, Or(R, P))) => or_rotate(P, Q, R)
```

## or_self_left {#api-0c49bc669c7ad4d1af50}

源码：`src/stdlib/mathematics/proof/logic-rearrangements.el:342` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/logic-rearrangements.el#L342)

吸收左侧重复析取项：Or(P, Or(P, Q)) 等价于 Or(P, Q)。

```el-signature
export fn or_self_left(P: Prop, Q: Prop): Iff(Or(P, Or(P, Q)), Or(P, Q))
```

**返回类型**：[`Iff`](logic.md#api-2f2a898ef8f579618587)([`Or`](logic.md#api-883c6fb1365763b35a69)(`P`, [`Or`](logic.md#api-883c6fb1365763b35a69)(`P`, `Q`)), [`Or`](logic.md#api-883c6fb1365763b35a69)(`P`, `Q`))

未解析：`P`、`Q`

### 示例：吸收左侧重复的析取项

```el
import { or_self_left } from "el:mathematics/proof/logic-rearrangements.el"
import { Prop } from "el:language/proofs.el"
import { Or, Iff } from "el:mathematics/proof/logic.el"
fn demo(P: Prop, Q: Prop): Iff(Or(P, Or(P, Q)), Or(P, Q)) => or_self_left(P, Q)
```

## or_self_right {#api-d078f24e9413067954b1}

源码：`src/stdlib/mathematics/proof/logic-rearrangements.el:358` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/logic-rearrangements.el#L358)

吸收右侧重复析取项：Or(Or(P, Q), Q) 等价于 Or(P, Q)。

```el-signature
export fn or_self_right(P: Prop, Q: Prop): Iff(Or(Or(P, Q), Q), Or(P, Q))
```

**返回类型**：[`Iff`](logic.md#api-2f2a898ef8f579618587)([`Or`](logic.md#api-883c6fb1365763b35a69)([`Or`](logic.md#api-883c6fb1365763b35a69)(`P`, `Q`), `Q`), [`Or`](logic.md#api-883c6fb1365763b35a69)(`P`, `Q`))

未解析：`P`、`Q`

### 示例：吸收右侧重复的析取项

```el
import { or_self_right } from "el:mathematics/proof/logic-rearrangements.el"
import { Prop } from "el:language/proofs.el"
import { Or, Iff } from "el:mathematics/proof/logic.el"
fn demo(P: Prop, Q: Prop): Iff(Or(Or(P, Q), Q), Or(P, Q)) => or_self_right(P, Q)
```

## and_imp_left_iff_true {#api-d6cb229b5ab3da74762d}

源码：`src/stdlib/mathematics/proof/logic-rearrangements.el:377` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/logic-rearrangements.el#L377)

合取左投影蕴含恒真。

```el-signature
export fn and_imp_left_iff_true(P: Prop, Q: Prop): Iff(Implies(And(P, Q), P), True)
```

**返回类型**：[`Iff`](logic.md#api-2f2a898ef8f579618587)(`Implies`([`And`](logic.md#api-9556cb62a74531299a24)(`P`, `Q`), `P`), [`True`](logic.md#api-e5d56dea4b75387e764d))

未解析：`Implies`、`P`、`Q`

### 示例：将合取左投影蕴含化简为 True

```el
import { and_imp_left_iff_true } from "el:mathematics/proof/logic-rearrangements.el"
import { Prop } from "el:language/proofs.el"
import { True, And, Iff } from "el:mathematics/proof/logic.el"
import { Implies } from "el:mathematics/proof/propositions.el"
fn demo(P: Prop, Q: Prop): Iff(Implies(And(P, Q), P), True) => and_imp_left_iff_true(P, Q)
```

## and_imp_right_iff_true {#api-b9063f3190ab3d2769d9}

源码：`src/stdlib/mathematics/proof/logic-rearrangements.el:389` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/logic-rearrangements.el#L389)

合取右投影蕴含恒真。

```el-signature
export fn and_imp_right_iff_true(P: Prop, Q: Prop): Iff(Implies(And(P, Q), Q), True)
```

**返回类型**：[`Iff`](logic.md#api-2f2a898ef8f579618587)(`Implies`([`And`](logic.md#api-9556cb62a74531299a24)(`P`, `Q`), `Q`), [`True`](logic.md#api-e5d56dea4b75387e764d))

未解析：`Implies`、`P`、`Q`

### 示例：将合取右投影蕴含化简为 True

```el
import { and_imp_right_iff_true } from "el:mathematics/proof/logic-rearrangements.el"
import { Prop } from "el:language/proofs.el"
import { True, And, Iff } from "el:mathematics/proof/logic.el"
import { Implies } from "el:mathematics/proof/propositions.el"
fn demo(P: Prop, Q: Prop): Iff(Implies(And(P, Q), Q), True) => and_imp_right_iff_true(P, Q)
```

## imp_or_left_iff_true {#api-1081d9e2753dad68597b}

源码：`src/stdlib/mathematics/proof/logic-rearrangements.el:401` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/logic-rearrangements.el#L401)

析取左注入蕴含恒真。

```el-signature
export fn imp_or_left_iff_true(P: Prop, Q: Prop): Iff(Implies(P, Or(P, Q)), True)
```

**返回类型**：[`Iff`](logic.md#api-2f2a898ef8f579618587)(`Implies`(`P`, [`Or`](logic.md#api-883c6fb1365763b35a69)(`P`, `Q`)), [`True`](logic.md#api-e5d56dea4b75387e764d))

未解析：`Implies`、`P`、`Q`

### 示例：将析取左注入蕴含化简为 True

```el
import { imp_or_left_iff_true } from "el:mathematics/proof/logic-rearrangements.el"
import { Prop } from "el:language/proofs.el"
import { True, Or, Iff } from "el:mathematics/proof/logic.el"
import { Implies } from "el:mathematics/proof/propositions.el"
fn demo(P: Prop, Q: Prop): Iff(Implies(P, Or(P, Q)), True) => imp_or_left_iff_true(P, Q)
```

## imp_or_right_iff_true {#api-dfdeb5564a7b03476636}

源码：`src/stdlib/mathematics/proof/logic-rearrangements.el:413` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/logic-rearrangements.el#L413)

析取右注入蕴含恒真。

```el-signature
export fn imp_or_right_iff_true(P: Prop, Q: Prop): Iff(Implies(Q, Or(P, Q)), True)
```

**返回类型**：[`Iff`](logic.md#api-2f2a898ef8f579618587)(`Implies`(`Q`, [`Or`](logic.md#api-883c6fb1365763b35a69)(`P`, `Q`)), [`True`](logic.md#api-e5d56dea4b75387e764d))

未解析：`Implies`、`Q`、`P`

### 示例：将析取右注入蕴含化简为 True

```el
import { imp_or_right_iff_true } from "el:mathematics/proof/logic-rearrangements.el"
import { Prop } from "el:language/proofs.el"
import { True, Or, Iff } from "el:mathematics/proof/logic.el"
import { Implies } from "el:mathematics/proof/propositions.el"
fn demo(P: Prop, Q: Prop): Iff(Implies(Q, Or(P, Q)), True) => imp_or_right_iff_true(P, Q)
```

## and_or_left {#api-fee39b765b8d73eb0b9c}

源码：`src/stdlib/mathematics/proof/logic-rearrangements.el:426` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/logic-rearrangements.el#L426)

合取对析取的左分配律：And(P, Or(Q, R)) 等价于 Or(And(P, Q), And(P, R))。

```el-signature
export fn and_or_left(P: Prop, Q: Prop, R: Prop): Iff(And(P, Or(Q, R)), Or(And(P, Q), And(P, R)))
```

**返回类型**：[`Iff`](logic.md#api-2f2a898ef8f579618587)([`And`](logic.md#api-9556cb62a74531299a24)(`P`, [`Or`](logic.md#api-883c6fb1365763b35a69)(`Q`, `R`)), [`Or`](logic.md#api-883c6fb1365763b35a69)([`And`](logic.md#api-9556cb62a74531299a24)(`P`, `Q`), [`And`](logic.md#api-9556cb62a74531299a24)(`P`, `R`)))

未解析：`P`、`Q`、`R`

### 示例：展开合取对析取的左分配律

```el
import { and_or_left } from "el:mathematics/proof/logic-rearrangements.el"
import { Prop } from "el:language/proofs.el"
import { And, Or, Iff } from "el:mathematics/proof/logic.el"
fn demo(P: Prop, Q: Prop, R: Prop): Iff(And(P, Or(Q, R)), Or(And(P, Q), And(P, R))) => and_or_left(P, Q, R)
```

## or_and_right {#api-8bf88f59351e45a6b216}

源码：`src/stdlib/mathematics/proof/logic-rearrangements.el:445` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/logic-rearrangements.el#L445)

合取对析取的右分配律：And(Or(P, Q), R) 等价于 Or(And(P, R), And(Q, R))。

```el-signature
export fn or_and_right(P: Prop, Q: Prop, R: Prop): Iff(And(Or(P, Q), R), Or(And(P, R), And(Q, R)))
```

**返回类型**：[`Iff`](logic.md#api-2f2a898ef8f579618587)([`And`](logic.md#api-9556cb62a74531299a24)([`Or`](logic.md#api-883c6fb1365763b35a69)(`P`, `Q`), `R`), [`Or`](logic.md#api-883c6fb1365763b35a69)([`And`](logic.md#api-9556cb62a74531299a24)(`P`, `R`), [`And`](logic.md#api-9556cb62a74531299a24)(`Q`, `R`)))

未解析：`P`、`Q`、`R`

### 示例：展开合取对析取的右分配律

```el
import { or_and_right } from "el:mathematics/proof/logic-rearrangements.el"
import { Prop } from "el:language/proofs.el"
import { And, Or, Iff } from "el:mathematics/proof/logic.el"
fn demo(P: Prop, Q: Prop, R: Prop): Iff(And(Or(P, Q), R), Or(And(P, R), And(Q, R))) => or_and_right(P, Q, R)
```

## or_and_left {#api-7900e0854c5526425663}

源码：`src/stdlib/mathematics/proof/logic-rearrangements.el:464` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/logic-rearrangements.el#L464)

析取对合取的左分配律：Or(P, And(Q, R)) 等价于 And(Or(P, Q), Or(P, R))。

```el-signature
export fn or_and_left(P: Prop, Q: Prop, R: Prop): Iff(Or(P, And(Q, R)), And(Or(P, Q), Or(P, R)))
```

**返回类型**：[`Iff`](logic.md#api-2f2a898ef8f579618587)([`Or`](logic.md#api-883c6fb1365763b35a69)(`P`, [`And`](logic.md#api-9556cb62a74531299a24)(`Q`, `R`)), [`And`](logic.md#api-9556cb62a74531299a24)([`Or`](logic.md#api-883c6fb1365763b35a69)(`P`, `Q`), [`Or`](logic.md#api-883c6fb1365763b35a69)(`P`, `R`)))

未解析：`P`、`Q`、`R`

### 示例：展开析取对合取的左分配律

```el
import { or_and_left } from "el:mathematics/proof/logic-rearrangements.el"
import { Prop } from "el:language/proofs.el"
import { And, Or, Iff } from "el:mathematics/proof/logic.el"
fn demo(P: Prop, Q: Prop, R: Prop): Iff(Or(P, And(Q, R)), And(Or(P, Q), Or(P, R))) => or_and_left(P, Q, R)
```

## and_or_right {#api-4dffd4e9a8e1fc3397d9}

源码：`src/stdlib/mathematics/proof/logic-rearrangements.el:486` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/logic-rearrangements.el#L486)

析取对合取的右分配律：Or(And(P, Q), R) 等价于 And(Or(P, R), Or(Q, R))。

```el-signature
export fn and_or_right(P: Prop, Q: Prop, R: Prop): Iff(Or(And(P, Q), R), And(Or(P, R), Or(Q, R)))
```

**返回类型**：[`Iff`](logic.md#api-2f2a898ef8f579618587)([`Or`](logic.md#api-883c6fb1365763b35a69)([`And`](logic.md#api-9556cb62a74531299a24)(`P`, `Q`), `R`), [`And`](logic.md#api-9556cb62a74531299a24)([`Or`](logic.md#api-883c6fb1365763b35a69)(`P`, `R`), [`Or`](logic.md#api-883c6fb1365763b35a69)(`Q`, `R`)))

未解析：`P`、`Q`、`R`

### 示例：展开析取对合取的右分配律

```el
import { and_or_right } from "el:mathematics/proof/logic-rearrangements.el"
import { Prop } from "el:language/proofs.el"
import { And, Or, Iff } from "el:mathematics/proof/logic.el"
fn demo(P: Prop, Q: Prop, R: Prop): Iff(Or(And(P, Q), R), And(Or(P, R), Or(Q, R))) => and_or_right(P, Q, R)
```

## and_imp_curry {#api-4d59f6293ff89ea35662}

源码：`src/stdlib/mathematics/proof/logic-rearrangements.el:511` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/logic-rearrangements.el#L511)

合取前提的柯里化等价：Implies(And(P, Q), R) 等价于 Implies(P, Implies(Q, R))。

```el-signature
export fn and_imp_curry(P: Prop, Q: Prop, R: Prop): Iff(Implies(And(P, Q), R), Implies(P, Implies(Q, R)))
```

**返回类型**：[`Iff`](logic.md#api-2f2a898ef8f579618587)(`Implies`([`And`](logic.md#api-9556cb62a74531299a24)(`P`, `Q`), `R`), `Implies`(`P`, `Implies`(`Q`, `R`)))

未解析：`Implies`、`P`、`Q`、`R`

### 示例：将合取前提蕴含柯里化

```el
import { and_imp_curry } from "el:mathematics/proof/logic-rearrangements.el"
import { Prop } from "el:language/proofs.el"
import { And, Iff } from "el:mathematics/proof/logic.el"
import { Implies } from "el:mathematics/proof/propositions.el"
fn demo(P: Prop, Q: Prop, R: Prop): Iff(Implies(And(P, Q), R), Implies(P, Implies(Q, R))) => and_imp_curry(P, Q, R)
```
