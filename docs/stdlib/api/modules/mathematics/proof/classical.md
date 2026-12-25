# mathematics/proof/classical.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/mathematics.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 经典逻辑公理基础 {#api-86e9be685c61ccebb2b9}

源码：`src/stdlib/mathematics/proof/classical.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/classical.el#L1)

声明非空性命题 Nonempty，以及显式追踪依赖的命题外延性 propext 与选择公理 choice。

## Nonempty {#api-65de04b4e07f393451df}

源码：`src/stdlib/mathematics/proof/classical.el:16` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/classical.el#L16)

断言载体 A 至少存在一个成员的命题；它位于 Prop 中，不直接向数据层暴露见证。

```el-signature
export data Nonempty<A: Sort(u)>: Prop
```

### 示例：由具体成员构造非空性命题证据

```el
import { Nonempty } from "el:mathematics/proof/classical.el"
import { Type } from "el:language/proofs.el"
fn demo(A: Type(0), value: A): Nonempty(A) => Nonempty.intro(A, value)
```

## propext {#api-52c969a9348e9c91e1ad}

源码：`src/stdlib/mathematics/proof/classical.el:26` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/classical.el#L26)

命题外延性公理：两个逻辑等价的命题作为 Prop 成员相等。

```el-signature
export @builtin:qeth:proof:axiom fn propext(left: Prop, right: Prop, equivalent: Iff(left, right)): Eq(left, right)
```

**返回类型**：[`Eq`](../../language/proofs.md#api-d323fe4b5742a94294fc)([`left`](../../../types.md#api-6447e51a4b545e4ffcff), [`right`](../../../types.md#api-5a7b142fdbfaa2cdae5c))

### 示例：由逻辑等价推出命题相等

```el
import { propext } from "el:mathematics/proof/classical.el"
import { Prop, Eq } from "el:language/proofs.el"
import { Iff } from "el:mathematics/proof/logic.el"
fn demo(P: Prop, Q: Prop, equivalent: Iff(P, Q)): Eq(P, Q) => propext(P, Q, equivalent)
```

## choice {#api-d0ee3ab14126bbc31c2a}

源码：`src/stdlib/mathematics/proof/classical.el:35` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/classical.el#L35)

选择公理：从非空命题 Nonempty(A) 选出载体 A 中的一个非构造性成员。

```el-signature
export @builtin:qeth:proof:axiom fn choice<A: Sort(u)>(nonempty: Nonempty(A)): A
```

### 示例：从非空性证据选出载体成员

```el
import { Nonempty, choice } from "el:mathematics/proof/classical.el"
import { Type } from "el:language/proofs.el"
fn demo(A: Type(0), nonempty: Nonempty(A)): A => choice<A: A>(nonempty)
```
