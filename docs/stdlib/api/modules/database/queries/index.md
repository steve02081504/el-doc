# database/queries/index.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/database.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 成员总览

- [ResultQueryCursor.remainingHint](#api-0d4a11fbb0033fdeedb9)

## 有限查询执行 {#api-ed53ebb0b99284bb4fe5}

源码：`src/stdlib/database/queries/index.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/database/queries/index.el#L1)

提供有限查询计划、结果游标和分组汇总。

## ResultQueryCursor {#api-c18599c657bf80507305}

源码：`src/stdlib/database/queries/index.el:45` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/database/queries/index.el#L45)

按行类型生成有限查询的游标类型。游标从查询结果的 iterator 取得，可逐行推进并提前关闭。

```el-signature
export @assign(mode: "shared") class ResultQueryCursor<result: type>
```

### 示例：为内存查询取得游标

```el
import { ResultQueryCursor, finiteQuery } from "el:database/queries/index.el"
let result = finiteQuery(@[10, 20], value => value).run()
let cursor: ResultQueryCursor<result: any> = result.iterator()
try { let first = cursor.next(); console.stdout.writeLine(first.done) }
finally { cursor.close(); result.close() }
```

## ResultQueryCursor.remainingHint {#api-0d4a11fbb0033fdeedb9}

源码：`src/stdlib/database/queries/index.el:80` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/database/queries/index.el#L80)

执行前只报告计划的上界。已有物化结果时报告实际剩余行，不触发求值或校验。

```el-signature
fn remainingHint(): RemainingCountHint | nil_t
```

**返回类型**：[`RemainingCountHint`](../../collections/sequences/remaining-count.md#api-c44d294d4afb4c41d7c7) | [`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

### 示例：查看内存查询求值前后的剩余行提示

```el
import { finiteQuery, ResultQueryCursor } from "el:database/queries/index.el"
let result = finiteQuery(@[10, 20, 30], value => value).run()
let cursor: ResultQueryCursor<result: any> = result.iterator()
let before = cursor.remainingHint()
if (before isnot nil_t) console.stdout.writeLine(before.upper)
let first = cursor.next()
let after = cursor.remainingHint()
if (after isnot nil_t) console.stdout.writeLine(after.exact)
result.close()
```

## finiteQuery {#api-b8331a980e8db2386d06}

源码：`src/stdlib/database/queries/index.el:387` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/database/queries/index.el#L387)

把有限输入复制成查询快照，并在查询执行时再次用 copyRow 交付独立结果。可变行需要提供适当的复制函数。

```el-signature
@callbackSafe(parameter: "copyRow")
export fn finiteQuery(values, copyRow): FiniteQuery
```

**返回类型**：[`FiniteQuery`](../../../types.md#api-8644c38a44c6bac2fb6c)

### 示例：用整数数组创建有限查询

```el
import { finiteQuery } from "el:database/queries/index.el"
let queryRows = finiteQuery(@[10, 20], value => value)
let result = queryRows.run()
result.close()
```
