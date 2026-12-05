# user-interface/virtual-table.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/user-interface.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 虚拟表格数据源 {#api-ace8ba81adc618293e3a}

源码：`src/stdlib/user-interface/virtual-table.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/virtual-table.el#L1)

按修订和行列键打开快照，并按矩形范围请求页面。

## TableQuery {#api-0540b28707a497708af8}

源码：`src/stdlib/user-interface/virtual-table.el:43` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/virtual-table.el#L43)

携带表格提供者应用的排序项和筛选文本。

```el-signature
export @assign(mode: "copy") class TableQuery
```

### 示例：按关键字筛选记录

```el
import { TableQuery } from "el:user-interface/"
let query = TableQuery(filter: "待处理")
```

## TableSnapshot {#api-4d02b13f3bb8e5f3f728}

源码：`src/stdlib/user-interface/virtual-table.el:60` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/virtual-table.el#L60)

记录快照修订、行列总数和是否支持随机访问。未知总数可用 nil 表示。

```el-signature
export @assign(mode: "copy") class TableSnapshot
```

### 示例：描述行数尚未知的快照

```el
import { TableSnapshot } from "el:user-interface/"
let snapshot = TableSnapshot("rev-1", nil, 3, f)
```

## TableRange {#api-d458e25f9d104f1f4dd0}

源码：`src/stdlib/user-interface/virtual-table.el:83` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/virtual-table.el#L83)

用从零开始的起点和数量表示表格单轴上的连续范围。

```el-signature
export @assign(mode: "copy") class TableRange
```

### 示例：选择从第 21 行开始的 10 行

```el
import { TableRange } from "el:user-interface/"
let rowRange = TableRange(20, 10)
```

## TablePageRequest {#api-287ca203f1b237d9e06a}

源码：`src/stdlib/user-interface/virtual-table.el:101` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/virtual-table.el#L101)

以查询编号、快照修订和两个轴上的范围标识矩形页面。

```el-signature
export @assign(mode: "copy") class TablePageRequest
```

### 示例：请求前三行两列

```el
import { TablePageRequest, TableRange } from "el:user-interface/"
let request = TablePageRequest(1, "rev-1", TableRange(0, 3), TableRange(0, 2))
```

## TableAxisItem {#api-1256b517d090958727b7}

源码：`src/stdlib/user-interface/virtual-table.el:147` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/virtual-table.el#L147)

定义行或列的键、显示标签和可选的正尺寸。

```el-signature
export @assign(mode: "copy") class TableAxisItem
```

### 示例：定义名称列

```el
import { TableAxisItem } from "el:user-interface/"
let nameColumn = TableAxisItem("name", "名称", 120)
```

## TablePage {#api-2aaa7135b98d7a56eafb}

源码：`src/stdlib/user-interface/virtual-table.el:168` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/virtual-table.el#L168)

返回对应查询及修订的行、列和按行组织的单元格，并标记是否到达各轴末尾。

```el-signature
export @assign(mode: "copy") class TablePage
```

### 示例：返回一行一列的末页

```el
import { TableAxisItem, TablePage } from "el:user-interface/"
let page = TablePage(1, "rev-1", @[TableAxisItem("r1", "第一行")],
	@[TableAxisItem("name", "名称")], @[@["记录"]], t, t)
```

## TableCancellation {#api-620f563e77cc6322ebbe}

源码：`src/stdlib/user-interface/virtual-table.el:203` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/virtual-table.el#L203)

在请求方和提供者之间共享取消状态。取消后，checkpoint 会抛出取消异常。

```el-signature
export @assign(mode: "shared") class TableCancellation
```

### 示例：取消请求并读取状态

```el
import { TableCancellation } from "el:user-interface/"
let cancellation = TableCancellation()
cancellation.cancel()
console.stdout.writeLine(cancellation.cancelled)
```

## cancellableTableSource {#api-80dfce7d989903f1947d}

源码：`src/stdlib/user-interface/virtual-table.el:277` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/virtual-table.el#L277)

提供者回调在事件线程之外运行。等待数据时应轮询或检查令牌。

```el-signature
export fn cancellableTableSource(open: fn(TableQuery, Number, TableCancellation): TableSnapshot, page: fn(TablePageRequest, TableCancellation): TablePage,
	axisPosition: (fn(Number, Text, Bool, Text, TableCancellation): Number | nil_t) | nil_t = nil): VirtualTableSource
```

**返回类型**：[`VirtualTableSource`](../../types.md#api-6b725bb8a14d6e40543b)

### 示例：为一个空快照提供可取消的回调

```el
import { TableCancellation, TablePage, TablePageRequest, TableQuery, TableSnapshot, cancellableTableSource } from "el:user-interface/"
let source = cancellableTableSource(
	fn(query: TableQuery, queryId: Number, cancellation: TableCancellation): TableSnapshot {
		cancellation.checkpoint()
		return TableSnapshot("empty", 0, 0, t)
	},
	fn(request: TablePageRequest, cancellation: TableCancellation): TablePage {
		cancellation.checkpoint()
		return TablePage(request.queryId, request.revision, @[], @[], @[], t, t)
	})
```

## arrayTableSource {#api-7aa60d8725f38196d2c1}

源码：`src/stdlib/user-interface/virtual-table.el:319` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/virtual-table.el#L319)

用调用方提供的修订与稳定行列键建立只读表格快照。单元格矩阵须与两轴等宽等高。
支持任意矩形分页及按双键定位。排序和过滤需要调用方先生成新快照。

```el-signature
export fn arrayTableSource(revision: Text, rows: TableAxisItem[], columns: TableAxisItem[], cells: Text[][]): VirtualTableSource
```

**返回类型**：[`VirtualTableSource`](../../types.md#api-6b725bb8a14d6e40543b)

### 示例：从一行和一列创建只读快照

```el
import { TableAxisItem, arrayTableSource } from "el:user-interface/"
let source = arrayTableSource("v1",
	@[TableAxisItem("summary", "汇总")],
	@[TableAxisItem("total", "总数")],
	@[@["72"]])
```
