# database/stream.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/database.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 成员总览

- [RowStream.remainingHint](#api-10b98941c95425baddf6)

## 数据库行流 {#api-048e250a619f71670cf3}

源码：`src/stdlib/database/stream.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/database/stream.el#L1)

按需交付行批次，并维护上游所有权。

## RowStream {#api-6955d28aebf4e39bc7b1}

源码：`src/stdlib/database/stream.el:93` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/database/stream.el#L93)

数据库拉取式行流的公共基类。调用 nextBatch 时最多交付请求的行数，返回 nil 表示结束。

```el-signature
@assign(mode: "shared")
export class RowStream
```

### 示例：以行流接口访问内存行

```el
import { RowStream, arrayStream } from "el:database/stream.el"
import { RelationSchema, Row, defineColumn } from "el:database/schema.el"
let schema = RelationSchema("readings", @[defineColumn("value", Number)])
let stream: RowStream = arrayStream(schema, @[Row(schema, @[10])], 2)
try { console.stdout.writeLine(stream.nextBatch(1) isnot nil_t) }
finally { stream.close() }
```

## RowStream.remainingHint {#api-10b98941c95425baddf6}

源码：`src/stdlib/database/stream.el:120` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/database/stream.el#L120)

返回剩余输出行数的可选提示，不推进流、不读取上游。未知返回 nil。

```el-signature
virtual fn remainingHint(): RemainingCountHint | nil_t
```

**返回类型**：[`RemainingCountHint`](../collections/sequences/remaining-count.md#api-c44d294d4afb4c41d7c7) | [`nil_t`](../language/values.md#api-86357ad50ef0535f6333)

### 示例：查询内存流精确的剩余行数

```el
import { RowStream, arrayStream } from "el:database/stream.el"
import { RelationSchema, Row, defineColumn, numberType } from "el:database/schema.el"
let schema = RelationSchema("readings", @[defineColumn("value", numberType())])
let rows: Row[] = @[Row(schema, @[10]), Row(schema, @[20])]
let stream: RowStream = arrayStream(schema, rows, 2)
try {
	let hint = stream.remainingHint()
	if (hint isnot nil_t) console.stdout.writeLine(hint.exact)
} finally { stream.close() }
```

## arrayStream {#api-ce00591719b25ff32c7a}

源码：`src/stdlib/database/stream.el:499` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/database/stream.el#L499)

将已物化的行按给定批大小交给拉取式行流。

```el-signature
export fn arrayStream(schema: RelationSchema, rows: Row[], batchSize: Number, label: Text = "materialized"): ArrayStream
```

**返回类型**：[`ArrayStream`](../../types.md#api-8138e428dd0a16841965)

### 示例：将两条内存记录按单行批次交付

```el
import { arrayStream } from "el:database/stream.el"
import { RelationSchema, Row, defineColumn } from "el:database/schema.el"
let schema = RelationSchema("readings", @[defineColumn("value", Number)])
let stream = arrayStream(schema, @[Row(schema, @[10]), Row(schema, @[20])], 1)
try { console.stdout.writeLine(stream.nextBatch(1) isnot nil_t) }
finally { stream.close() }
```
