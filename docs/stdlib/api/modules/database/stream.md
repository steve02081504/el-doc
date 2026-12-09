# database/stream.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/database.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 成员总览

- [DbRowStream.remainingHint](#api-dc6c9be4ea72fdb542f0)

## 数据库行流 {#api-048e250a619f71670cf3}

源码：`src/stdlib/database/stream.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/database/stream.el#L1)

按需交付行批次，并维护上游所有权。

## DbRowStream {#api-8a0bd77500105acd6c2f}

源码：`src/stdlib/database/stream.el:25` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/database/stream.el#L25)

数据库拉取式行流的公共基类。调用 nextBatch 时最多交付请求的行数，返回 nil 表示结束。

```el-signature
@assign(mode: "shared")
export class DbRowStream
```

### 示例：以行流接口访问内存行

```el
import { DbRowStream, dbArrayStream } from "el:database/stream.el"
import { DbRelationSchema, DbRow, dbColumn } from "el:database/schema.el"
let schema = DbRelationSchema("readings", @[dbColumn("value", Number)])
let stream: DbRowStream = dbArrayStream(schema, @[DbRow(schema, @[10])], 2)
try { console.stdout.writeLine(stream.nextBatch(1) isnot nil_t) }
finally { stream.close() }
```

## DbRowStream.remainingHint {#api-dc6c9be4ea72fdb542f0}

源码：`src/stdlib/database/stream.el:45` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/database/stream.el#L45)

返回剩余输出行数的可选提示，不推进流、不读取上游。未知返回 nil。

```el-signature
virtual fn remainingHint(): RemainingCountHint | nil_t
```

**返回类型**：[`RemainingCountHint`](../collections/sequences/remaining-count.md#api-c44d294d4afb4c41d7c7) | [`nil_t`](../language/values.md#api-86357ad50ef0535f6333)

### 示例：查询内存流精确的剩余行数

```el
import { DbRowStream, dbArrayStream } from "el:database/stream.el"
import { DbRelationSchema, DbRow, dbColumn, dbNumberType } from "el:database/schema.el"
let schema = DbRelationSchema("readings", @[dbColumn("value", dbNumberType())])
let rows: DbRow[] = @[DbRow(schema, @[10]), DbRow(schema, @[20])]
let stream: DbRowStream = dbArrayStream(schema, rows, 2)
try {
	let hint = stream.remainingHint()
	if (hint isnot nil_t) console.stdout.writeLine(hint.exact)
} finally { stream.close() }
```

## dbArrayStream {#api-e9ca73bf314ad4469269}

源码：`src/stdlib/database/stream.el:391` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/database/stream.el#L391)

将已物化的行按给定批大小交给拉取式行流。

```el-signature
export fn dbArrayStream(schema: DbRelationSchema, rows: DbRow[], batchSize: Number, label: Text = "materialized"): DbArrayStream
```

**返回类型**：[`DbArrayStream`](../../types.md#api-d3cd28d8caf6565366be)

### 示例：将两条内存记录按单行批次交付

```el
import { dbArrayStream } from "el:database/stream.el"
import { DbRelationSchema, DbRow, dbColumn } from "el:database/schema.el"
let schema = DbRelationSchema("readings", @[dbColumn("value", Number)])
let stream = dbArrayStream(schema, @[DbRow(schema, @[10]), DbRow(schema, @[20])], 1)
try { console.stdout.writeLine(stream.nextBatch(1) isnot nil_t) }
finally { stream.close() }
```
