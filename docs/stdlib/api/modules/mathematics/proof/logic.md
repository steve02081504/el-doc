# mathematics/proof/logic.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/mathematics.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 命题联结词 {#api-ed73e208afe484ff7cb1}

源码：`src/stdlib/mathematics/proof/logic.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/logic.el#L1)

提供假命题、真命题、合取、析取、等价及其引入、消去和基本对称规则。

## False {#api-4512f60da46ef938d1a1}

源码：`src/stdlib/mathematics/proof/logic.el:15` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/logic.el#L15)

无构造器的命题，表示矛盾。对假设的证据作分类讨论时没有需要证明的分支，因此可以得出任意层级目标。

```el-signature
export data False: Prop
```

### 示例：从矛盾推出指定命题

```el
import { False } from "el:mathematics/proof/logic.el"
import { Prop } from "el:language/proofs.el"
fn fromContradiction(goal: Prop, impossible: False): goal => match impossible {}
```

## True {#api-e5d56dea4b75387e764d}

源码：`src/stdlib/mathematics/proof/logic.el:23` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/logic.el#L23)

单构造器的平凡真命题，无需前提即可引入。

```el-signature
export data True: Prop
```

### 示例：构造平凡真命题证据

```el
import { True } from "el:mathematics/proof/logic.el"
fn demo(): True => True.intro()
```

## And {#api-9556cb62a74531299a24}

源码：`src/stdlib/mathematics/proof/logic.el:32` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/logic.el#L32)

合取命题的证据包含左右两个命题各自的证据。

```el-signature
export data And<P: Prop, Q: Prop>: Prop
```

### 示例：使用 And

```el
import { And } from "el:mathematics/proof/logic.el"
import { Prop } from "el:language/proofs.el"
fn keep(P: Prop, Q: Prop, evidence: And(P, Q)): And(P, Q) => evidence
```

## Or {#api-883c6fb1365763b35a69}

源码：`src/stdlib/mathematics/proof/logic.el:41` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/logic.el#L41)

析取命题的证据携带左分支或右分支中某一个命题的证据。

```el-signature
export data Or<P: Prop, Q: Prop>: Prop
```

### 示例：从左分支证据构造析取命题

```el
import { Or } from "el:mathematics/proof/logic.el"
import { Prop } from "el:language/proofs.el"
fn demo(P: Prop, Q: Prop, evidence: P): Or(P, Q) => Or.inl(P, Q, evidence)
```

## Iff {#api-2f2a898ef8f579618587}

源码：`src/stdlib/mathematics/proof/logic.el:51` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/logic.el#L51)

逻辑等价命题的证据包含双向蕴含函数。

```el-signature
export data Iff<P: Prop, Q: Prop>: Prop
```

### 示例：由双向蕴含构造逻辑等价

```el
import { Iff } from "el:mathematics/proof/logic.el"
import { Prop } from "el:language/proofs.el"
fn demo(P: Prop, Q: Prop, forward: fn(value: P): Q, backward: fn(value: Q): P): Iff(P, Q) =>
	Iff.intro(P, Q, forward, backward)
```

## false_elim {#api-88a3470dd6d0c57cd8c0}

源码：`src/stdlib/mathematics/proof/logic.el:62` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/logic.el#L62)

爆炸原理：从矛盾证据推出任意层级 Sort(u) 中的目标（包括 Prop 与 Type）。

```el-signature
export fn false_elim(A: Sort(u), contradiction: False): A
```

**返回类型**：`A`

未解析：`A`

### 示例：由矛盾推出任意目标命题

```el
import { False, false_elim } from "el:mathematics/proof/logic.el"
import { Prop } from "el:language/proofs.el"
fn demo(P: Prop, contradiction: False): P => false_elim(P, contradiction)
```

## true_intro {#api-2e4e510618893d5efb3a}

源码：`src/stdlib/mathematics/proof/logic.el:70` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/logic.el#L70)

构造真命题 True 的规范证据。

```el-signature
export fn true_intro(): True
```

**返回类型**：[`True`](logic.md#api-e5d56dea4b75387e764d)

### 示例：引入 True 的规范证据

```el
import { True, true_intro } from "el:mathematics/proof/logic.el"
fn demo(): True => true_intro()
```

## and_left {#api-fbb17b3c9b4f953a85d6}

源码：`src/stdlib/mathematics/proof/logic.el:79` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/logic.el#L79)

从合取证据投影出左侧命题证据。

```el-signature
export fn and_left(P: Prop, Q: Prop, pair: And(P, Q)): P
```

**返回类型**：`P`

未解析：`P`

### 示例：提取合取左侧证据

```el
import { And, and_left } from "el:mathematics/proof/logic.el"
import { Prop } from "el:language/proofs.el"
fn demo(P: Prop, Q: Prop, pair: And(P, Q)): P => and_left(P, Q, pair)
```

## and_right {#api-374178fa58610de667d2}

源码：`src/stdlib/mathematics/proof/logic.el:88` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/logic.el#L88)

从合取证据投影出右侧命题证据。

```el-signature
export fn and_right(P: Prop, Q: Prop, pair: And(P, Q)): Q
```

**返回类型**：`Q`

未解析：`Q`

### 示例：提取合取右侧证据

```el
import { And, and_right } from "el:mathematics/proof/logic.el"
import { Prop } from "el:language/proofs.el"
fn demo(P: Prop, Q: Prop, pair: And(P, Q)): Q => and_right(P, Q, pair)
```

## iff_mp {#api-5da4caf92c8e342a462d}

源码：`src/stdlib/mathematics/proof/logic.el:97` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/logic.el#L97)

沿逻辑等价的正向将 P 的证据转换为 Q 的证据。

```el-signature
export fn iff_mp(P: Prop, Q: Prop, equivalence: Iff(P, Q), value: P): Q
```

**返回类型**：`Q`

未解析：`Q`

### 示例：沿逻辑等价正向转换证据

```el
import { Iff, iff_mp } from "el:mathematics/proof/logic.el"
import { Prop } from "el:language/proofs.el"
fn demo(P: Prop, Q: Prop, equivalence: Iff(P, Q), value: P): Q => iff_mp(P, Q, equivalence, value)
```

## iff_mpr {#api-39e814f130ee3f3dba57}

源码：`src/stdlib/mathematics/proof/logic.el:106` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/logic.el#L106)

沿逻辑等价的逆向将 Q 的证据转换为 P 的证据。

```el-signature
export fn iff_mpr(P: Prop, Q: Prop, equivalence: Iff(P, Q), value: Q): P
```

**返回类型**：`P`

未解析：`P`

### 示例：沿逻辑等价逆向转换证据

```el
import { Iff, iff_mpr } from "el:mathematics/proof/logic.el"
import { Prop } from "el:language/proofs.el"
fn demo(P: Prop, Q: Prop, equivalence: Iff(P, Q), value: Q): P => iff_mpr(P, Q, equivalence, value)
```

## iff_refl {#api-4457174042a8487e5103}

源码：`src/stdlib/mathematics/proof/logic.el:115` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/logic.el#L115)

逻辑等价的自反性：任意命题等价于自身。

```el-signature
export fn iff_refl(P: Prop): Iff(P, P)
```

**返回类型**：[`Iff`](logic.md#api-2f2a898ef8f579618587)(`P`, `P`)

未解析：`P`

### 示例：构造命题自身的等价证据

```el
import { Iff, iff_refl } from "el:mathematics/proof/logic.el"
import { Prop } from "el:language/proofs.el"
fn demo(P: Prop): Iff(P, P) => iff_refl(P)
```

## iff_symm {#api-b7c5abec7fa2ccccd1f3}

源码：`src/stdlib/mathematics/proof/logic.el:125` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/logic.el#L125)

逻辑等价的对称性：交换等价两端。

```el-signature
export fn iff_symm(P: Prop, Q: Prop, equivalence: Iff(P, Q)): Iff(Q, P)
```

**返回类型**：[`Iff`](logic.md#api-2f2a898ef8f579618587)(`Q`, `P`)

未解析：`Q`、`P`

### 示例：翻转逻辑等价两端

```el
import { Iff, iff_symm } from "el:mathematics/proof/logic.el"
import { Prop } from "el:language/proofs.el"
fn demo(P: Prop, Q: Prop, equivalence: Iff(P, Q)): Iff(Q, P) => iff_symm(P, Q, equivalence)
```

## iff_trans {#api-1ffd01b9ef3d900bd784}

源码：`src/stdlib/mathematics/proof/logic.el:136` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/logic.el#L136)

逻辑等价的传递性：复合两个相邻的等价证明。

```el-signature
export fn iff_trans(P: Prop, Q: Prop, R: Prop, first: Iff(P, Q), second: Iff(Q, R)): Iff(P, R)
```

**返回类型**：[`Iff`](logic.md#api-2f2a898ef8f579618587)(`P`, `R`)

未解析：`P`、`R`

### 示例：复合两段相邻的逻辑等价

```el
import { Iff, iff_trans } from "el:mathematics/proof/logic.el"
import { Prop } from "el:language/proofs.el"
fn demo(P: Prop, Q: Prop, R: Prop, first: Iff(P, Q), second: Iff(Q, R)): Iff(P, R) =>
	iff_trans(P, Q, R, first, second)
```

## and_swap {#api-c4373cadb476d8e4f057}

源码：`src/stdlib/mathematics/proof/logic.el:148` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/logic.el#L148)

交换合取证据的左右分量。

```el-signature
export fn and_swap(P: Prop, Q: Prop, pair: And(P, Q)): And(Q, P)
```

**返回类型**：[`And`](logic.md#api-9556cb62a74531299a24)(`Q`, `P`)

未解析：`Q`、`P`

### 示例：交换合取证据的两项

```el
import { And, and_swap } from "el:mathematics/proof/logic.el"
import { Prop } from "el:language/proofs.el"
fn demo(P: Prop, Q: Prop, pair: And(P, Q)): And(Q, P) => and_swap(P, Q, pair)
```

## and_comm {#api-f55db32c68de4f0efecc}

源码：`src/stdlib/mathematics/proof/logic.el:158` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/logic.el#L158)

合取的交换等价：And(P, Q) 等价于 And(Q, P)。

```el-signature
export fn and_comm(P: Prop, Q: Prop): Iff(And(P, Q), And(Q, P))
```

**返回类型**：[`Iff`](logic.md#api-2f2a898ef8f579618587)([`And`](logic.md#api-9556cb62a74531299a24)(`P`, `Q`), [`And`](logic.md#api-9556cb62a74531299a24)(`Q`, `P`))

未解析：`P`、`Q`

### 示例：获取合取交换等价

```el
import { And, Iff, and_comm } from "el:mathematics/proof/logic.el"
import { Prop } from "el:language/proofs.el"
fn demo(P: Prop, Q: Prop): Iff(And(P, Q), And(Q, P)) => and_comm(P, Q)
```

## or_elim {#api-eabb1386b1d043ef01e7}

源码：`src/stdlib/mathematics/proof/logic.el:171` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/logic.el#L171)

析取消去：分别处理左右分支的证据并归约到同一目标命题。

```el-signature
export fn or_elim(P: Prop, Q: Prop, R: Prop, choice: Or(P, Q), left: fn(value: P): R, right: fn(value: Q): R): R
```

**返回类型**：`R`

未解析：`R`

### 示例：分情况消去析取证据

```el
import { Or, or_elim } from "el:mathematics/proof/logic.el"
import { Prop } from "el:language/proofs.el"
fn demo(P: Prop, Q: Prop, R: Prop, choice: Or(P, Q), left: fn(value: P): R, right: fn(value: Q): R): R =>
	or_elim(P, Q, R, choice, left, right)
```

## or_swap {#api-79f1e4424e62c296d52e}

源码：`src/stdlib/mathematics/proof/logic.el:183` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/logic.el#L183)

交换析取证据的左右分支。

```el-signature
export fn or_swap(P: Prop, Q: Prop, choice: Or(P, Q)): Or(Q, P)
```

**返回类型**：[`Or`](logic.md#api-883c6fb1365763b35a69)(`Q`, `P`)

未解析：`Q`、`P`

### 示例：交换析取证据的左右分支

```el
import { Or, or_swap } from "el:mathematics/proof/logic.el"
import { Prop } from "el:language/proofs.el"
fn demo(P: Prop, Q: Prop, choice: Or(P, Q)): Or(Q, P) => or_swap(P, Q, choice)
```

## or_comm {#api-5bc95fa8dfaaffb1ccc0}

源码：`src/stdlib/mathematics/proof/logic.el:195` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/logic.el#L195)

析取的交换等价：Or(P, Q) 等价于 Or(Q, P)。

```el-signature
export fn or_comm(P: Prop, Q: Prop): Iff(Or(P, Q), Or(Q, P))
```

**返回类型**：[`Iff`](logic.md#api-2f2a898ef8f579618587)([`Or`](logic.md#api-883c6fb1365763b35a69)(`P`, `Q`), [`Or`](logic.md#api-883c6fb1365763b35a69)(`Q`, `P`))

未解析：`P`、`Q`

### 示例：获取析取交换等价

```el
import { Or, Iff, or_comm } from "el:mathematics/proof/logic.el"
import { Prop } from "el:language/proofs.el"
fn demo(P: Prop, Q: Prop): Iff(Or(P, Q), Or(Q, P)) => or_comm(P, Q)
```
