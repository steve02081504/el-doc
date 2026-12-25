# database/queries/incremental.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/database.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 成员总览

- [IncrementalRuntime.revision](#api-dcdd38a2d5cf573cf329)
- [IncrementalRuntime.stats](#api-ee9c17173826fe195b38)
- [IncrementalRuntime.invalidateAll](#api-f082586fd21f642bfc83)
- [IncrementalRuntime.setInput](#api-8d78e9d6a50f66d924ac)
- [IncrementalRuntime.hasInput](#api-5cb553d8f853de8adc17)
- [IncrementalRuntime.readInput](#api-0173a48294e1f147a1b0)
- [IncrementalRuntime.defineQuery](#api-cb21542c0b17eab323d4)
- [IncrementalRuntime.query](#api-c3497a220d87aa50a52c)

## 按需增量计算 {#api-69c4a2ebabad1ee7eeca}

源码：`src/stdlib/database/queries/incremental.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/database/queries/incremental.el#L1)

提供 Salsa 式按需增量计算依赖图、版本化缓存校验与早停（Early Cutoff）机制。

## IncrementalStats {#api-b2de52b7b888d96febde}

源码：`src/stdlib/database/queries/incremental.el:79` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/database/queries/incremental.el#L79)

增量计算运行时的统计快照，记录当前版本号、重算次数、缓存命中次数和早停次数。

```el-signature
export @assign(mode: "copy") class IncrementalStats
```

### 示例：读取运行时统计

```el
import { IncrementalRuntime } from "el:database/queries/incremental.el"
let rt = IncrementalRuntime()
let snap = rt.stats()
console.stdout.writeLine(snap.revision)
```

## IncrementalRuntime {#api-1928dedd5b9ade297384}

源码：`src/stdlib/database/queries/incremental.el:109` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/database/queries/incremental.el#L109)

按需增量计算运行时，维护输入表、派生查询缓存、自动依赖追踪、循环检测与早停优化。

```el-signature
export @assign(mode: "shared") class IncrementalRuntime
```

### 示例：定义并执行派生查询

```el
import { IncrementalRuntime } from "el:database/queries/incremental.el"
let rt = IncrementalRuntime()
rt.setInput("x", 10)
rt.defineQuery("double", (runtime, key) => runtime.readInput(key) * 2)
console.stdout.writeLine(rt.query("double", "x"))
```

## IncrementalRuntime.revision {#api-dcdd38a2d5cf573cf329}

源码：`src/stdlib/database/queries/incremental.el:126` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/database/queries/incremental.el#L126)

返回当前单调递增的版本号（初始为 1）。

```el-signature
get revision(): Number
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)

### 示例：读取当前版本号

```el
import { IncrementalRuntime } from "el:database/queries/incremental.el"
let rt = IncrementalRuntime()
let rev = rt.revision
```

## IncrementalRuntime.stats {#api-ee9c17173826fe195b38}

源码：`src/stdlib/database/queries/incremental.el:135` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/database/queries/incremental.el#L135)

返回当前运行时的统计快照。

```el-signature
fn stats(): IncrementalStats
```

**返回类型**：[`IncrementalStats`](incremental.md#api-b2de52b7b888d96febde)

### 示例：读取运行时统计快照

```el
import { IncrementalRuntime } from "el:database/queries/incremental.el"
let rt = IncrementalRuntime()
let snap = rt.stats()
```

## IncrementalRuntime.invalidateAll {#api-f082586fd21f642bfc83}

源码：`src/stdlib/database/queries/incremental.el:146` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/database/queries/incremental.el#L146)

递增版本号，强制后续查询重新校验其依赖链。

```el-signature
fn invalidateAll()
```

### 示例：触发全量依赖重校验

```el
import { IncrementalRuntime } from "el:database/queries/incremental.el"
let rt = IncrementalRuntime()
rt.invalidateAll()
```

## IncrementalRuntime.setInput {#api-8d78e9d6a50f66d924ac}

源码：`src/stdlib/database/queries/incremental.el:160` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/database/queries/incremental.el#L160)

设置或更新输入值。若旧值存在且相等则不推进版本号；否则递增版本号并更新变更记录。

```el-signature
fn setInput(key: Text, value: any, equalFn: (fn(any, any): Bool) | nil_t = nil)
```

**参数**：key 输入键。

**参数**：value 新的输入值。

**参数**：equalFn 可选的自定义相等比较函数；为 nil 时使用默认 `==`。

### 示例：设置输入键值

```el
import { IncrementalRuntime } from "el:database/queries/incremental.el"
let rt = IncrementalRuntime()
rt.setInput("count", 72)
```

## IncrementalRuntime.hasInput {#api-5cb553d8f853de8adc17}

源码：`src/stdlib/database/queries/incremental.el:183` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/database/queries/incremental.el#L183)

判断指定输入键是否存在。

```el-signature
fn hasInput(key: Text): Bool
```

**返回类型**：[`Bool`](../../language/values.md#api-3f0af31783849ef30c6e)

**参数**：key 输入键。

**返回值**：存在时返回 t，否则返回 f。

### 示例：检查输入键是否存在

```el
import { IncrementalRuntime } from "el:database/queries/incremental.el"
let rt = IncrementalRuntime()
rt.setInput("count", 1)
let exists = rt.hasInput("count")
```

## IncrementalRuntime.readInput {#api-0173a48294e1f147a1b0}

源码：`src/stdlib/database/queries/incremental.el:197` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/database/queries/incremental.el#L197)

读取指定输入键的值；若当前处于派生查询计算中，自动登记对该输入键的依赖。

```el-signature
fn readInput(key: Text): any
```

**返回类型**：[`any`](../../../../../reference/language/types.md)

**参数**：key 输入键。

**返回值**：输入值。

### 示例：读取已设置的输入值

```el
import { IncrementalRuntime } from "el:database/queries/incremental.el"
let rt = IncrementalRuntime()
rt.setInput("count", 10)
let value = rt.readInput("count")
```

## IncrementalRuntime.defineQuery {#api-cb21542c0b17eab323d4}

源码：`src/stdlib/database/queries/incremental.el:214` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/database/queries/incremental.el#L214)

注册命名派生查询及其计算函数与可选相等比较函数。

```el-signature
fn defineQuery(name: Text, compute: fn(IncrementalRuntime, Text): any, equalFn: (fn(any, any): Bool) | nil_t = nil)
```

**参数**：name 查询名称。

**参数**：compute 接收运行时与查询键并返回结果的计算函数。

**参数**：equalFn 可选的自定义结果相等比较函数；为 nil 时使用默认 `==`。

### 示例：注册命名派生查询

```el
import { IncrementalRuntime } from "el:database/queries/incremental.el"
let rt = IncrementalRuntime()
rt.defineQuery("double", (runtime, key) => runtime.readInput(key) * 2)
```

## IncrementalRuntime.query {#api-c3497a220d87aa50a52c}

源码：`src/stdlib/database/queries/incremental.el:231` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/database/queries/incremental.el#L231)

按需执行或复用命名派生查询，自动处理循环依赖检测、依赖校验、早停与父级依赖登记。

```el-signature
fn query(name: Text, key: Text): any
```

**返回类型**：[`any`](../../../../../reference/language/types.md)

**参数**：name 查询名称。

**参数**：key 查询键。

**返回值**：查询结果值。

### 示例：执行派生查询并复用缓存

```el
import { IncrementalRuntime } from "el:database/queries/incremental.el"
let rt = IncrementalRuntime()
rt.setInput("x", 5)
rt.defineQuery("double", (runtime, key) => runtime.readInput(key) * 2)
let result = rt.query("double", "x")
```
