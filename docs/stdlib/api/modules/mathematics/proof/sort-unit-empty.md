# mathematics/proof/sort-unit-empty.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/mathematics.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 任意层级的单位与空类型 {#api-a520143baacf7da658fe}

源码：`src/stdlib/mathematics/proof/sort-unit-empty.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/sort-unit-empty.el#L1)

提供可在任意宇宙 Sort(q)（含 Prop）中实例化的单位类型 UnitAt 与空类型 EmptyAt。

## UnitAt {#api-99fe6378ed0b758505e7}

源码：`src/stdlib/mathematics/proof/sort-unit-empty.el:15` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/sort-unit-empty.el#L15)

位于由层级见证选定的宇宙 Sort(q) 中的单元素类型。

```el-signature
export data UnitAt<levelWitness: Sort(succ(q))>: Sort(q)
```

### 示例：在 Prop 层级构造 UnitAt 唯一值

```el
import { UnitAt } from "el:mathematics/proof/sort-unit-empty.el"
import { Prop } from "el:language/proofs.el"
fn unitInProp(): UnitAt(Prop) => UnitAt.intro(Prop)
```

## EmptyAt {#api-855de6ae6392b3784d66}

源码：`src/stdlib/mathematics/proof/sort-unit-empty.el:26` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/sort-unit-empty.el#L26)

位于由层级见证选定的宇宙 Sort(q) 中的空类型（无构造子）。

```el-signature
export data EmptyAt<levelWitness: Sort(succ(q))>: Sort(q)
```

### 示例：对空类型值作空模式匹配

```el
import { EmptyAt } from "el:mathematics/proof/sort-unit-empty.el"
import { Prop, Type } from "el:language/proofs.el"
fn absurd(A: Type(0), empty: EmptyAt(Prop)): A => match empty {}
```

## unitUnique {#api-a980146460f0b50a768b}

源码：`src/stdlib/mathematics/proof/sort-unit-empty.el:35` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/sort-unit-empty.el#L35)

单位类型唯一性：UnitAt 的任意值都等于 UnitAt.intro。

```el-signature
export fn unitUnique<levelWitness: Sort(succ(q))>(value: UnitAt(levelWitness)): Eq(UnitAt(levelWitness), value, UnitAt.intro(levelWitness))
```

### 示例：证明 UnitAt 的值等于规范构造子

```el
import { UnitAt, unitUnique } from "el:mathematics/proof/sort-unit-empty.el"
import { Eq, Prop } from "el:language/proofs.el"
fn demo(x: UnitAt(Prop)): Eq(UnitAt(Prop), x, UnitAt.intro(Prop)) => unitUnique<levelWitness: Prop>(x)
```

## emptyElim {#api-818ed97291d18802ae24}

源码：`src/stdlib/mathematics/proof/sort-unit-empty.el:47` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/sort-unit-empty.el#L47)

空类型消去：由 EmptyAt 的值推出任意层级 Sort(v) 中的目标。

```el-signature
export fn emptyElim<levelWitness: Sort(succ(q)), A: Sort(v)>(value: EmptyAt(levelWitness)): A
```

### 示例：由 EmptyAt 消去推出目标类型的值

```el
import { EmptyAt, emptyElim } from "el:mathematics/proof/sort-unit-empty.el"
import { Prop, Type } from "el:language/proofs.el"
fn demo(A: Type(0), empty: EmptyAt(Prop)): A => emptyElim<levelWitness: Prop, A: A>(empty)
```
