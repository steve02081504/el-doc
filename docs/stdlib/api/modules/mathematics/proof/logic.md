# mathematics/proof/logic.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/mathematics.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 命题联结词 {#api-ed73e208afe484ff7cb1}

源码：`src/stdlib/mathematics/proof/logic.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/logic.el#L1)

提供合取、析取、等价及其引入和消去规则。

## False {#api-4512f60da46ef938d1a1}

源码：`src/stdlib/mathematics/proof/logic.el:16` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/logic.el#L16)

无构造器的命题，表示矛盾。对假设的证据作分类讨论时没有需要证明的分支，因此可以得出任意目标命题。

```el-signature
export data False: Prop
```

### 示例：从矛盾推出指定命题

```el
import { False } from "el:mathematics/proof/logic.el"
import { Prop } from "el:language/proofs.el"
fn fromContradiction(goal: Prop, impossible: False): goal => prove { cases impossible }
```

## And {#api-9556cb62a74531299a24}

源码：`src/stdlib/mathematics/proof/logic.el:26` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/logic.el#L26)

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
