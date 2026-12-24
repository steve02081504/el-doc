# user-interface/grid-view.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/user-interface.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 网格数据视图 {#api-7aee84e1930c2e236823}

源码：`src/stdlib/user-interface/grid-view.el:15` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/grid-view.el#L15)

将二维数据源转换为可按坐标读取的呈现视图。

## dataView {#api-f2ebc0934aca73231ec0}

源码：`src/stdlib/user-interface/grid-view.el:180` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/grid-view.el#L180)

将二维数据源包装为网格视图，并把每个单元转换为 DataCell。

```el-signature
export fn dataView(source, present: fn(any): DataCell = (value: any) => dataCell(value)): DataView
```

**返回类型**：[`DataView`](../../types.md#api-fe55397ce53724d83a5e)

**参数**：source 提供 rowCount()、columnCount() 和 cellAt(row, column) 的数据源。

**返回值**：列数、行数和按坐标访问单元的 DataView。

### 示例：从二维数据源创建视图

```el
// @external source: Tensor<element: Number>
let view = dataView(source)
```

## keyed {#api-9fe309de58f9430f1798}

源码：`src/stdlib/user-interface/grid-view.el:199` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/grid-view.el#L199)

将显式键和可转为界面定义的值配成一条子边。键的唯一性在同一父节点内检查。

```el-signature
export fn keyed(key: Text, value): Edge
```

**返回类型**：[`Edge`](../../types.md#api-911cca92b98415bc5fe8)

**参数**：key 在父节点内标识本次挂载的键。

**参数**：value 要挂载的界面定义、文案或二维数据。

**返回值**：绑定了显式键的子边。

### 示例：用显式键挂载文本框

```el
import { column, keyed, input } from "el:user-interface/"
let form = column(@[keyed("name", input())])
```
