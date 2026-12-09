# collections/sets/bloom-filter.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/collections.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 布隆过滤器 {#api-82644d8d6232d2042cac}

源码：`src/stdlib/collections/sets/bloom-filter.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sets/bloom-filter.el#L1)

使用原生数位的固定容量或可重建的近似成员查询。

## BloomFilter {#api-ab22d3d9f31ddc79ba83}

源码：`src/stdlib/collections/sets/bloom-filter.el:308` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sets/bloom-filter.el#L308)

固定容量的紧凑布隆过滤器；提供完整快照来源 replay 时可后台重建。

```el-signature
export fn BloomFilter(element: type): type
```

**返回类型**：[`type`](../../../../../reference/language/types.md)

**参数**：element 支持稳定键哈希的元素类型。

**返回值**：可实例化的过滤器类型。要核验精确成员身份，使用 VerifiedBloomFilter。

replay 只打开一个不再变化的快照，不能挂起或重入本过滤器。它必须包含所有当前键；
用 add 的 commit 回调（或调用方等效同步）把数据源写入与过滤器写入排在同一快照边界。
peakBytes 是新旧位图合计预算；journalLimit 是后台积压上限。超限保留旧表。

### 示例：以固定容量跟踪可能已见过的路径

```el
import { BloomFilter } from "el:collections/sets/bloom-filter.el"
let seen = BloomFilter<element: Text>(1000)
seen.add("docs/index.md")
console.stdout.writeLine(seen.mightContain("docs/index.md"))
```

## CountingBloomFilter {#api-66b769212dd0df549477}

源码：`src/stdlib/collections/sets/bloom-filter.el:329` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sets/bloom-filter.el#L329)

可撤销插入的计数布隆过滤器。重复插入计多次；重放时必须保留重数。
removeKnown 的前置条件：这一个键确实还有一笔可撤销的插入，不能用 mightContain 证明。

```el-signature
export fn CountingBloomFilter(element: type): type
```

**返回类型**：[`type`](../../../../../reference/language/types.md)

### 示例：确知刚插入的键存在，因而可以撤销

```el
import { CountingBloomFilter } from "el:collections/sets/bloom-filter.el"
let recent = CountingBloomFilter<element: Text>(1000)
recent.add("batch-a")
recent.removeKnown("batch-a")
console.stdout.writeLine(recent.mightContain("batch-a"))
```

## VerifiedBloomFilter {#api-0b916af442e8a1895f7c}

源码：`src/stdlib/collections/sets/bloom-filter.el:353` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sets/bloom-filter.el#L353)

只有带核验能力的类型才公开 contains；首次填充期间直接查核验函数。

```el-signature
export fn VerifiedBloomFilter(element: type): type
```

**返回类型**：[`type`](../../../../../reference/language/types.md)

### 示例：用权威集合排除误报

```el
import { VerifiedBloomFilter } from "el:collections/sets/bloom-filter.el"
let exact: Text[] = @[]
let known = VerifiedBloomFilter<element: Text>(1000, (path: Text) => exact.has(path))
known.add("docs/index.md", commit: () => exact.push("docs/index.md"))
console.stdout.writeLine(known.contains("docs/index.md"))
console.stdout.writeLine(known.contains("missing.md"))
```

## VerifiedCountingBloomFilter {#api-0653587d74e0052df39e}

源码：`src/stdlib/collections/sets/bloom-filter.el:379` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sets/bloom-filter.el#L379)

带精确核验能力的计数布隆过滤器。

```el-signature
export fn VerifiedCountingBloomFilter(element: type): type
```

**返回类型**：[`type`](../../../../../reference/language/types.md)

### 示例：同步更新权威成员身份与可撤销的插入

```el
import { VerifiedCountingBloomFilter } from "el:collections/sets/bloom-filter.el"
let active = f
let filter = VerifiedCountingBloomFilter<element: Text>(1000, (name: Text) => name == "draft" & active)
filter.add("draft", commit: () => { active = t })
console.stdout.writeLine(filter.contains("draft"))
filter.removeKnown("draft", commit: () => { active = f })
console.stdout.writeLine(filter.contains("draft"))
```
