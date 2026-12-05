# logic/cells.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/logic.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 二维坐标关系 {#api-ae8dcdfed06527f0740e}

源码：`src/stdlib/logic/cells.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/logic/cells.el#L1)

把有限二维源快照为逻辑事实或可查询的坐标关系。

## cells {#api-ee38b3806841246b092d}

源码：`src/stdlib/logic/cells.el:34` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/logic/cells.el#L34)

快照有限二维源，按行优先顺序返回零基 [row, column, value] 逻辑事实。

```el-signature
export fn cells(source)
```

**参数**：source 提供 rowCount()、columnCount() 和 cellAt(row, column)；读取期间由调用者保持源稳定。

**参数**：encode 可选的基 Term 编码函数。默认支持逻辑库的 Text 和 Number 编码。

**参数**：withRead 三参数重载持有源的读租约，同步调用一次 action，成功或失败退出前均释放租约。

### 示例：快照包含两个值的一行

```el
import { cells } from "el:logic/cells.el"
class Row {
	fn rowCount(): Number => 1
	fn columnCount(): Number => 2
	fn cellAt(row: Number, column: Number): Number => column + 10
}
let source = Row()
let facts = cells(source)
```

## indexed {#api-9579fa3a10ddeaf51a8a}

源码：`src/stdlib/logic/cells.el:117` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/logic/cells.el#L117)

取得可由 rules/use 或 search 调用的有限坐标关系。快照与 cells 相同，
查询由普通事实索引和合一完成；越界整数没有对应事实。
变量坐标携带整数域检查，使用流式声明式或 Ordered 搜索。

```el-signature
export fn indexed(source): Relation
```

**返回类型**：[`Relation`](../../types.md#api-6aaea2202cbbeeb20d68)

### 示例：为有限二维源创建坐标关系

```el
import { indexed } from "el:logic/cells.el"
class Row {
	fn rowCount(): Number => 1
	fn columnCount(): Number => 2
	fn cellAt(row: Number, column: Number): Number => column + 10
}
let source = Row()
let relation = indexed(source)
```
