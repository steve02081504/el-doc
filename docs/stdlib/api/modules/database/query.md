# database/query.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/database.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 成员总览

- [DbQueryCursor.remainingHint](#api-73cb31da9eb76907e077)

## 数据库查询执行 {#api-c657c26d889110c744e0}

源码：`src/stdlib/database/query.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/database/query.el#L1)

构建查询计划并按批交付结果。

## DbQueryCursor {#api-4765e10e5136f0bfaa20}

源码：`src/stdlib/database/query.el:202` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/database/query.el#L202)

拉取查询结果批次的游标。open 只取得游标；显式消费或关闭时才推进或清理它。

```el-signature
@assign(mode: "shared")
export class DbQueryCursor
```

### 示例：打开并关闭内存表的查询游标

```el
import { DbQueryCursor, dbScan } from "el:database/query.el"
import { DbExecution } from "el:database/execution.el"
import { DbRelationSchema, dbColumn } from "el:database/schema.el"
import { dbMemoryProvider } from "el:database/memory-provider.el"
let schema = DbRelationSchema("readings", @[dbColumn("value", Number)])
let provider = dbMemoryProvider()
let execution = DbExecution()
try {
	let table = provider.createTable("readings", schema)
	let cursor: DbQueryCursor = dbScan(provider, table).open(execution)
	try { console.stdout.writeLine(cursor.schema.name) }
	finally { cursor.close() }
} finally { execution.close(); provider.close() }
```

## DbQueryCursor.remainingHint {#api-73cb31da9eb76907e077}

源码：`src/stdlib/database/query.el:233` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/database/query.el#L233)

以尚未交付的查询结果行计；不执行读取、筛选、投影或远程请求。

```el-signature
fn remainingHint(): RemainingCountHint | nil_t
```

**返回类型**：[`RemainingCountHint`](../collections/sequences/remaining-count.md#api-c44d294d4afb4c41d7c7) | [`nil_t`](../language/values.md#api-86357ad50ef0535f6333)

### 示例：在内存表上查看尚未交付的行数

```el
import { DbQueryCursor, dbScan } from "el:database/query.el"
import { DbExecution } from "el:database/execution.el"
import { DbRelationSchema, DbRow, dbColumn, dbNumberType } from "el:database/schema.el"
import { dbMemoryProvider } from "el:database/memory-provider.el"
let schema = DbRelationSchema("readings", @[dbColumn("value", dbNumberType())])
let provider = dbMemoryProvider()
let table = provider.createTable("readings", schema)
provider.append(table, @[DbRow(schema, @[10]), DbRow(schema, @[20])])
let execution = DbExecution(0, 2)
let cursor: DbQueryCursor = dbScan(provider, table).open(execution)
try {
	let hint = cursor.remainingHint()
	if (hint isnot nil_t) console.stdout.writeLine(hint.exact)
} finally { cursor.close(); execution.close(); provider.close() }
```

## dbScan {#api-f118bd47bac4a63c59eb}

源码：`src/stdlib/database/query.el:440` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/database/query.el#L440)

从提供者和表编号构造关系扫描计划；此时不交付行批次。

```el-signature
export fn dbScan(provider: DbRelationProvider, table: Number): DbRelationQuery
```

**返回类型**：[`DbRelationQuery`](../../types.md#api-fa341f51baab38066cc6)

### 示例：为内存关系构造扫描计划

```el
import { dbScan } from "el:database/query.el"
import { DbRelationSchema, dbColumn } from "el:database/schema.el"
import { dbMemoryProvider } from "el:database/memory-provider.el"
let schema = DbRelationSchema("readings", @[dbColumn("value", Number)])
let provider = dbMemoryProvider()
try {
	let table = provider.createTable("readings", schema)
	let request = dbScan(provider, table)
	console.stdout.writeLine(request.schema().name)
} finally { provider.close() }
```
