# database/query.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/database.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 成员总览

- [QueryCursor.remainingHint](#api-f57feb44b87938338909)

## 数据库查询执行 {#api-c657c26d889110c744e0}

源码：`src/stdlib/database/query.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/database/query.el#L1)

构建查询计划并按批交付结果。

## QueryCursor {#api-07f5b1c3a189f0534a2d}

源码：`src/stdlib/database/query.el:200` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/database/query.el#L200)

拉取查询结果批次的游标。open 只取得游标；显式消费或关闭时才推进或清理它。

```el-signature
@assign(mode: "shared")
export class QueryCursor
```

### 示例：打开并关闭内存表的查询游标

```el
import { QueryCursor, scanRelation } from "el:database/query.el"
import { Execution } from "el:database/execution.el"
import { RelationSchema, defineColumn } from "el:database/schema.el"
import { memoryProvider } from "el:database/memory-provider.el"
let schema = RelationSchema("readings", @[defineColumn("value", Number)])
let provider = memoryProvider()
let execution = Execution()
try {
	let table = provider.createTable("readings", schema)
	let cursor: QueryCursor = scanRelation(provider, table).open(execution)
	try { console.stdout.writeLine(cursor.schema.name) }
	finally { cursor.close() }
} finally { execution.close(); provider.close() }
```

## QueryCursor.remainingHint {#api-f57feb44b87938338909}

源码：`src/stdlib/database/query.el:231` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/database/query.el#L231)

以尚未交付的查询结果行计；不执行读取、筛选、投影或远程请求。

```el-signature
fn remainingHint(): RemainingCountHint | nil_t
```

**返回类型**：[`RemainingCountHint`](../collections/sequences/remaining-count.md#api-c44d294d4afb4c41d7c7) | [`nil_t`](../language/values.md#api-86357ad50ef0535f6333)

### 示例：在内存表上查看尚未交付的行数

```el
import { QueryCursor, scanRelation } from "el:database/query.el"
import { Execution } from "el:database/execution.el"
import { RelationSchema, Row, defineColumn, numberType } from "el:database/schema.el"
import { memoryProvider } from "el:database/memory-provider.el"
let schema = RelationSchema("readings", @[defineColumn("value", numberType())])
let provider = memoryProvider()
let table = provider.createTable("readings", schema)
provider.append(table, @[Row(schema, @[10]), Row(schema, @[20])])
let execution = Execution(0, 2)
let cursor: QueryCursor = scanRelation(provider, table).open(execution)
try {
	let hint = cursor.remainingHint()
	if (hint isnot nil_t) console.stdout.writeLine(hint.exact)
} finally { cursor.close(); execution.close(); provider.close() }
```

## scanRelation {#api-1e38a3840bf2801bdeb5}

源码：`src/stdlib/database/query.el:439` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/database/query.el#L439)

从提供者和表编号构造关系扫描计划；此时不交付行批次。

```el-signature
export fn scanRelation(provider: RelationProvider, table: Number): RelationQuery
```

**返回类型**：[`RelationQuery`](../../types.md#api-2b8a5115cbf6002812e3)

### 示例：为内存关系构造扫描计划

```el
import { scanRelation } from "el:database/query.el"
import { RelationSchema, defineColumn } from "el:database/schema.el"
import { memoryProvider } from "el:database/memory-provider.el"
let schema = RelationSchema("readings", @[defineColumn("value", Number)])
let provider = memoryProvider()
try {
	let table = provider.createTable("readings", schema)
	let request = scanRelation(provider, table)
	console.stdout.writeLine(request.schema().name)
} finally { provider.close() }
```
