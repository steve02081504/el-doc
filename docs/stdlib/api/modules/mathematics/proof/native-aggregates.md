# mathematics/proof/native-aggregates.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/mathematics.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 原生聚合与数学和积转换 {#api-860ade4921dbb1bf2da6}

源码：`src/stdlib/mathematics/proof/native-aggregates.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/native-aggregates.el#L1)

提供原生联合/记录与数学 Sum/Pair 之间的显式运行期转换；当联合两支重叠时如实返回 nil。

## sumFromUnion {#api-ef68dc3344669b5552ba}

源码：`src/stdlib/mathematics/proof/native-aggregates.el:14` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/native-aggregates.el#L14)

在运行期类型唯一区分 A 与 B 时将原生联合恢复为带标签的 Sum；两支重叠或无法归属时返回 nil。

```el-signature
export fn sumFromUnion<A: type, B: type>(value: A | B): Sum<A: A, B: B> | nil_t
```

**返回类型**：[`Sum`](sort-sum.md#api-d37f0fbce7835496c303)<A: `A`, B: `B`> | [`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

未解析：`A`、`B`

### 示例：从原生联合恢复带标签的 Sum

```el
import { sumFromUnion } from "el:mathematics/proof/native-aggregates.el"
let tagged = sumFromUnion<A: Number, B: Text>(1)
```

## sumToUnion {#api-f9eb0d640452a4fe176c}

源码：`src/stdlib/mathematics/proof/native-aggregates.el:31` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/native-aggregates.el#L31)

擦除 Sum 标签，返回原生联合值。

```el-signature
export fn sumToUnion<A: type, B: type>(value: Sum<A: A, B: B>): A | B
```

**返回类型**：`A` | `B`

未解析：`A`、`B`

### 示例：擦除 Sum 标签得到原生联合

```el
import { sumToUnion } from "el:mathematics/proof/native-aggregates.el"
import { Sum } from "el:mathematics/proof/sort-sum.el"
let raw = sumToUnion<A: Number, B: Text>(Sum<A: Number, B: Text>.inl(1))
```

## pairFromRecord {#api-65fef6b23705cf024b65}

源码：`src/stdlib/mathematics/proof/native-aggregates.el:42` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/native-aggregates.el#L42)

从带 first/second 字段的原生记录构造 Pair。

```el-signature
export fn pairFromRecord<A: type, B: type>(value): Pair<A: A, B: B>
```

**返回类型**：[`Pair`](../../../types.md#api-36ce7c312a10ef6e2b11)<A: `A`, B: `B`>

未解析：`A`、`B`

### 示例：从原生记录构造 Pair

```el
import { pairFromRecord } from "el:mathematics/proof/native-aggregates.el"
let pair = pairFromRecord<A: Number, B: Text>(@{first: 1, second: "ok"})
```

## pairToRecord {#api-2169d5e5f959b40b1158}

源码：`src/stdlib/mathematics/proof/native-aggregates.el:51` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/proof/native-aggregates.el#L51)

将 Pair 投影为带 first/second 字段的原生记录。

```el-signature
export fn pairToRecord<A: type, B: type>(value: Pair<A: A, B: B>)
```

### 示例：将 Pair 转换为原生记录

```el
import { pairFromRecord, pairToRecord } from "el:mathematics/proof/native-aggregates.el"
let record = pairToRecord<A: Number, B: Text>(pairFromRecord<A: Number, B: Text>(@{first: 1, second: "ok"}))
```
