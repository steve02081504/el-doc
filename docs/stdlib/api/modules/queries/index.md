# queries/index.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/queries.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 成员总览

- [ResultQueryCursor.remainingHint](#api-e628634c0e1e18defd30)

## 有限查询执行 {#api-b93a0acd8848aa5ec994}

源码：`src/stdlib/queries/index.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/queries/index.el#L1)

提供有限查询计划、结果游标和分组汇总。

## ResultQueryCursor {#api-53730a0335672e653525}

源码：`src/stdlib/queries/index.el:65` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/queries/index.el#L65)

按行类型生成有限查询的游标类型。游标从查询结果的 iterator 取得，可逐行推进并提前关闭。

```el-signature
export fn ResultQueryCursor(result: type): type
```

**返回类型**：[`type`](../../../../reference/language/types.md)

### 示例：为内存查询取得游标

```el
import { ResultQueryCursor, finiteQuery } from "el:queries/index.el"
let result = finiteQuery(@[10, 20], value => value).run()
let cursor: ResultQueryCursor<result: any> = result.iterator()
try { let first = cursor.next(); console.stdout.writeLine(first.done) }
finally { cursor.close(); result.close() }
```

## ResultQueryCursor.remainingHint {#api-e628634c0e1e18defd30}

源码：`src/stdlib/queries/index.el:102` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/queries/index.el#L102)

执行前只报告计划的上界。已有物化结果时报告实际剩余行，不触发求值或校验。

```el-signature
fn remainingHint(): RemainingCountHint | nil_t
```

**返回类型**：[`RemainingCountHint`](../collections/sequences/remaining-count.md#api-c44d294d4afb4c41d7c7) | [`nil_t`](../language/values.md#api-86357ad50ef0535f6333)

### 示例：查看内存查询求值前后的剩余行提示

```el
import { finiteQuery, ResultQueryCursor } from "el:queries/index.el"
let result = finiteQuery(@[10, 20, 30], value => value).run()
let cursor: ResultQueryCursor<result: any> = result.iterator()
let before = cursor.remainingHint()
if (before isnot nil_t) console.stdout.writeLine(before.upper)
let first = cursor.next()
let after = cursor.remainingHint()
if (after isnot nil_t) console.stdout.writeLine(after.exact)
result.close()
```

## finiteQuery {#api-586cef9f047eb9613e32}

源码：`src/stdlib/queries/index.el:432` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/queries/index.el#L432)

把有限输入复制成查询快照，并在查询执行时再次用 copyRow 交付独立结果。可变行需要提供适当的复制函数。

```el-signature
@callbackSafe(parameter: "copyRow")
export fn finiteQuery(values, copyRow): FiniteQuery
```

**返回类型**：[`FiniteQuery`](../../types.md#api-5fa2ab2ffec0aa4b4654)

### 示例：用整数数组创建有限查询

```el
import { finiteQuery } from "el:queries/index.el"
let queryRows = finiteQuery(@[10, 20], value => value)
let result = queryRows.run()
result.close()
```
