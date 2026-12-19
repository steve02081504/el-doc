# collections/caching/budgeted-lfu-cache.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/collections.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 成员总览

- [BudgetedLfuCache.budget](#api-5719f591fbf5dd67a975)
- [BudgetedLfuCache.usedWeight](#api-e66756634c82d459648d)
- [BudgetedLfuCache.count](#api-bb8ced8d1b8695a95d69)
- [BudgetedLfuCache.isEmpty](#api-eeb85f35cc7ff495890a)
- [BudgetedLfuCache.has](#api-f7c5a6af1829e43e7d10)
- [BudgetedLfuCache.get](#api-3055db3b3d829d5847dc)
- [BudgetedLfuCache.put](#api-b245530fe43b248264d9)
- [BudgetedLfuCache.pin](#api-487985882847f0658fd3)
- [BudgetedLfuCache.unpin](#api-845f4ea8a1d626d54168)
- [BudgetedLfuCache.pinCount](#api-8fcf74d8be347331e98e)
- [BudgetedLfuCache.remove](#api-2c49efecb0acbb3722d5)
- [BudgetedLfuCache.clear](#api-606652b296e2526cfef6)
- [BudgetedLfuCache.setBudget](#api-267b4ddb41cd9f05a699)
- [BudgetedLfuCache.stats](#api-09c0204548490281ed77)

## 预算制 LFU 缓存 {#api-c04fab12b9b1f8be499b}

源码：`src/stdlib/collections/caching/budgeted-lfu-cache.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/caching/budgeted-lfu-cache.el#L1)

提供带严格权重/字节预算、引用固定（pin/unpin）保护与前置容量校验的最不经常使用（LFU）缓存。
在逐出任何旧条目之前先验证可逐出权重是否足够容纳新项，避免超大项或全固定缓存发生无谓清空。

## BudgetedLfuStats {#api-d7d677488c20e73e7c83}

源码：`src/stdlib/collections/caching/budgeted-lfu-cache.el:43` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/caching/budgeted-lfu-cache.el#L43)

预算制 LFU 缓存的统计信息快照。

```el-signature
export @assign(mode: "copy") class BudgetedLfuStats
```

### 示例：构造并读取缓存统计快照

```el
import { BudgetedLfuStats } from "el:collections/caching/budgeted-lfu-cache.el"
let snapshot = BudgetedLfuStats(100, 40, 60, 2, 5, 1, 0)
console.stdout.writeLine(snapshot.usedWeight)
```

## BudgetedLfuCache {#api-a300ee85dc8e2df94e59}

源码：`src/stdlib/collections/caching/budgeted-lfu-cache.el:78` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/caching/budgeted-lfu-cache.el#L78)

创建以键和值类型参数化的严格权重预算 LFU 缓存类型。
仅逐出未被固定（`pinCount == 0`）的条目，并在逐出前先核验可逐出总权重是否足够，防止无法容纳的写入冲毁缓存。

```el-signature
@inferConstruction
export fn BudgetedLfuCache(key: type, value: type): type
```

**返回类型**：[`type`](../../../../../reference/language/types.md)

**参数**：key 键类型，须满足映射的键相等与哈希合同。

**参数**：value 缓存值类型。

**返回值**：可实例化的 BudgetedLfuCache 类型。

### 示例：带固定保护与权重预算的缓存操作

```el
let cache = BudgetedLfuCache<key: Text, value: Number>(100)
cache.put("hot", 1, 60)
cache.pin("hot")
cache.put("cold", 2, 40)
console.stdout.writeLine((cache.get("hot") ? 0))
```

## BudgetedLfuCache.budget {#api-5719f591fbf5dd67a975}

源码：`src/stdlib/collections/caching/budgeted-lfu-cache.el:136` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/caching/budgeted-lfu-cache.el#L136)

返回当前缓存的权重上限。

```el-signature
get budget(): Number
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)

**返回值**：权重预算。

### 示例：查询缓存权重上限

```el
import { BudgetedLfuCache } from "el:collections/caching/budgeted-lfu-cache.el"
let cache = BudgetedLfuCache<key: Text, value: Number>(100)
console.stdout.writeLine(cache.budget)
```

## BudgetedLfuCache.usedWeight {#api-e66756634c82d459648d}

源码：`src/stdlib/collections/caching/budgeted-lfu-cache.el:148` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/caching/budgeted-lfu-cache.el#L148)

返回当前已驻留条目的总权重。

```el-signature
get usedWeight(): Number
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)

**返回值**：已用权重。

### 示例：查询当前已用权重

```el
import { BudgetedLfuCache } from "el:collections/caching/budgeted-lfu-cache.el"
let cache = BudgetedLfuCache<key: Text, value: Number>(100)
cache.put("a", 1, 30)
console.stdout.writeLine(cache.usedWeight)
```

## BudgetedLfuCache.count {#api-bb8ced8d1b8695a95d69}

源码：`src/stdlib/collections/caching/budgeted-lfu-cache.el:160` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/caching/budgeted-lfu-cache.el#L160)

返回当前缓存中的条目数量。

```el-signature
get count(): Number
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)

**返回值**：条目数。

### 示例：查询缓存条目数量

```el
import { BudgetedLfuCache } from "el:collections/caching/budgeted-lfu-cache.el"
let cache = BudgetedLfuCache<key: Text, value: Number>(100)
cache.put("a", 1, 30)
console.stdout.writeLine(cache.count)
```

## BudgetedLfuCache.isEmpty {#api-eeb85f35cc7ff495890a}

源码：`src/stdlib/collections/caching/budgeted-lfu-cache.el:171` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/caching/budgeted-lfu-cache.el#L171)

返回缓存是否为空。

```el-signature
get isEmpty(): Bool
```

**返回类型**：[`Bool`](../../language/values.md#api-3f0af31783849ef30c6e)

**返回值**：无条目时为真。

### 示例：检查缓存是否为空

```el
import { BudgetedLfuCache } from "el:collections/caching/budgeted-lfu-cache.el"
let cache = BudgetedLfuCache<key: Text, value: Number>(100)
console.stdout.writeLine(cache.isEmpty)
```

## BudgetedLfuCache.has {#api-f7c5a6af1829e43e7d10}

源码：`src/stdlib/collections/caching/budgeted-lfu-cache.el:276` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/caching/budgeted-lfu-cache.el#L276)

检查给定键是否驻留在缓存中（不改变命中统计或访问频次）。

```el-signature
fn has(k: key): Bool
```

**返回类型**：[`Bool`](../../language/values.md#api-3f0af31783849ef30c6e)

**参数**：k 要检查的键。

**返回值**：存在时为真。

### 示例：检查键是否存在于缓存中

```el
import { BudgetedLfuCache } from "el:collections/caching/budgeted-lfu-cache.el"
let cache = BudgetedLfuCache<key: Text, value: Number>(100)
cache.put("a", 1, 30)
console.stdout.writeLine(cache.has("a"))
```

## BudgetedLfuCache.get {#api-3055db3b3d829d5847dc}

源码：`src/stdlib/collections/caching/budgeted-lfu-cache.el:291` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/caching/budgeted-lfu-cache.el#L291)

按键查找缓存值；命中时增加命中计数与条目频次，未命中时增加未命中计数并返回 `nil`。

```el-signature
fn get(k: key): value | nil_t
```

**返回类型**：[`value`](../../../types.md#api-77d6493e3c6f26f7949a) | [`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

**参数**：k 要查找的键。

**返回值**：缓存的值或 `nil`。

### 示例：查找缓存条目

```el
import { BudgetedLfuCache } from "el:collections/caching/budgeted-lfu-cache.el"
let cache = BudgetedLfuCache<key: Text, value: Number>(100)
cache.put("a", 42, 20)
console.stdout.writeLine((cache.get("a") ? 0))
```

## BudgetedLfuCache.put {#api-b245530fe43b248264d9}

源码：`src/stdlib/collections/caching/budgeted-lfu-cache.el:316` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/caching/budgeted-lfu-cache.el#L316)

按指定权重写入或更新缓存条目。若超出预算且未固定条目总权重不足以腾出空间，则不逐出任何现有条目并返回 `f`。

```el-signature
@discardable fn put(k: key, val: value, weight: Number): Bool
```

**返回类型**：[`Bool`](../../language/values.md#api-3f0af31783849ef30c6e)

**参数**：k 键。

**参数**：val 值。

**参数**：weight 条目权重（非负有限数）。

**返回值**：成功写入或更新时为真。

### 示例：写入带权重的缓存条目

```el
import { BudgetedLfuCache } from "el:collections/caching/budgeted-lfu-cache.el"
let cache = BudgetedLfuCache<key: Text, value: Number>(100)
let ok = cache.put("a", 1, 40)
console.stdout.writeLine(ok)
```

## BudgetedLfuCache.pin {#api-487985882847f0658fd3}

源码：`src/stdlib/collections/caching/budgeted-lfu-cache.el:353` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/caching/budgeted-lfu-cache.el#L353)

为指定键增加一次固定引用计数；固定计数大于 0 的条目不会被逐出。

```el-signature
@discardable fn pin(k: key): Bool
```

**返回类型**：[`Bool`](../../language/values.md#api-3f0af31783849ef30c6e)

**参数**：k 要固定的键。

**返回值**：键存在并成功固定时为真。

### 示例：固定缓存条目避免逐出

```el
import { BudgetedLfuCache } from "el:collections/caching/budgeted-lfu-cache.el"
let cache = BudgetedLfuCache<key: Text, value: Number>(100)
cache.put("hot", 1, 60)
console.stdout.writeLine(cache.pin("hot"))
```

## BudgetedLfuCache.unpin {#api-845f4ea8a1d626d54168}

源码：`src/stdlib/collections/caching/budgeted-lfu-cache.el:372` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/caching/budgeted-lfu-cache.el#L372)

为指定键减少一次固定引用计数。

```el-signature
@discardable fn unpin(k: key): Bool
```

**返回类型**：[`Bool`](../../language/values.md#api-3f0af31783849ef30c6e)

**参数**：k 要解除固定的键。

**返回值**：键存在且固定计数大于 0 时为真。

### 示例：解除缓存条目的固定状态

```el
import { BudgetedLfuCache } from "el:collections/caching/budgeted-lfu-cache.el"
let cache = BudgetedLfuCache<key: Text, value: Number>(100)
cache.put("hot", 1, 60)
cache.pin("hot")
console.stdout.writeLine(cache.unpin("hot"))
```

## BudgetedLfuCache.pinCount {#api-8fcf74d8be347331e98e}

源码：`src/stdlib/collections/caching/budgeted-lfu-cache.el:391` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/caching/budgeted-lfu-cache.el#L391)

返回指定键当前的固定引用计数，键不存在时返回 0。

```el-signature
fn pinCount(k: key): Number
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)

**参数**：k 目标键。

**返回值**：固定计数。

### 示例：查询条目的固定引用计数

```el
import { BudgetedLfuCache } from "el:collections/caching/budgeted-lfu-cache.el"
let cache = BudgetedLfuCache<key: Text, value: Number>(100)
cache.put("hot", 1, 60)
cache.pin("hot")
console.stdout.writeLine(cache.pinCount("hot"))
```

## BudgetedLfuCache.remove {#api-2c49efecb0acbb3722d5}

源码：`src/stdlib/collections/caching/budgeted-lfu-cache.el:408` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/caching/budgeted-lfu-cache.el#L408)

显式移除指定键并扣减已用权重。

```el-signature
@discardable fn remove(k: key): Bool
```

**返回类型**：[`Bool`](../../language/values.md#api-3f0af31783849ef30c6e)

**参数**：k 要移除的键。

**返回值**：找到并移除时为真。

### 示例：显式移除缓存条目

```el
import { BudgetedLfuCache } from "el:collections/caching/budgeted-lfu-cache.el"
let cache = BudgetedLfuCache<key: Text, value: Number>(100)
cache.put("a", 1, 30)
console.stdout.writeLine(cache.remove("a"))
```

## BudgetedLfuCache.clear {#api-606652b296e2526cfef6}

源码：`src/stdlib/collections/caching/budgeted-lfu-cache.el:426` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/caching/budgeted-lfu-cache.el#L426)

清空缓存中的所有条目并将已用权重归零。

```el-signature
fn clear()
```

### 示例：清空缓存全部条目

```el
import { BudgetedLfuCache } from "el:collections/caching/budgeted-lfu-cache.el"
let cache = BudgetedLfuCache<key: Text, value: Number>(100)
cache.put("a", 1, 30)
cache.clear()
console.stdout.writeLine(cache.count)
```

## BudgetedLfuCache.setBudget {#api-267b4ddb41cd9f05a699}

源码：`src/stdlib/collections/caching/budgeted-lfu-cache.el:443` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/caching/budgeted-lfu-cache.el#L443)

调整缓存权重预算；若当前已用权重超过新预算，则按 LFU 顺序尽量逐出未固定条目（不逐出固定条目）。

```el-signature
fn setBudget(newBudget: Number)
```

**参数**：newBudget 新的权重预算（非负有限数）。

### 示例：调低缓存权重预算

```el
import { BudgetedLfuCache } from "el:collections/caching/budgeted-lfu-cache.el"
let cache = BudgetedLfuCache<key: Text, value: Number>(100)
cache.put("a", 1, 40)
cache.put("b", 2, 40)
cache.setBudget(50)
console.stdout.writeLine(cache.usedWeight)
```

## BudgetedLfuCache.stats {#api-09c0204548490281ed77}

源码：`src/stdlib/collections/caching/budgeted-lfu-cache.el:469` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/caching/budgeted-lfu-cache.el#L469)

返回包含预算、已用/峰值权重、条目数、命中、未命中与逐出次数的统计快照。

```el-signature
fn stats(): BudgetedLfuStats
```

**返回类型**：[`BudgetedLfuStats`](budgeted-lfu-cache.md#api-d7d677488c20e73e7c83)

**返回值**：`BudgetedLfuStats` 实例。

### 示例：获取缓存统计快照

```el
import { BudgetedLfuCache } from "el:collections/caching/budgeted-lfu-cache.el"
let cache = BudgetedLfuCache<key: Text, value: Number>(100)
cache.put("a", 1, 30)
cache.get("a")
console.stdout.writeLine(cache.stats().hits)
```
