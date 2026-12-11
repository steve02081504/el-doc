# database/column-batch.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/database.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 数据库列批 {#api-ddd0fd71b1142a5dab05}

源码：`src/stdlib/database/column-batch.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/database/column-batch.el#L1)

列视图的有效期随所属批次结束。

## ColumnView {#api-1736e7fb6d2bc73dc0fc}

源码：`src/stdlib/database/column-batch.el:27` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/database/column-batch.el#L27)

访问列批中的一列及其缺失状态。所属批次关闭后，已有视图失效。

```el-signature
export @assign(mode: "shared") class ColumnView
```

### 示例：读取现有批次的第一列

```el
// @external exampleColumnBatch: ColumnBatch
import { ColumnBatch, ColumnView } from "el:database/column-batch.el"
let view = ColumnView(exampleColumnBatch, 0)
let top = view.lookup(0)
```

## ColumnBatch {#api-1bd2ba0b9ff66d8822db}

源码：`src/stdlib/database/column-batch.el:47` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/database/column-batch.el#L47)

拥有从普通行复制的列，或持有原生来源的列片段。

```el-signature
export @assign(mode: "shared") class ColumnBatch
```

### 示例：把逐行读取结果复制为列批

```el
// @external exampleRelation: RelationSchema, exampleRowCount: Number, exampleReadRow: fn(Number): Row
import { ColumnBatch } from "el:database/column-batch.el"
let batch = ColumnBatch(exampleRelation, exampleRowCount, exampleReadRow)
try { console.stdout.writeLine(batch.count) } finally { batch.close() }
```
