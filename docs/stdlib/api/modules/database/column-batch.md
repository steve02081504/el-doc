# database/column-batch.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/database.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 数据库列批 {#api-ddd0fd71b1142a5dab05}

源码：`src/stdlib/database/column-batch.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/database/column-batch.el#L1)

列视图的有效期随所属批次结束。

## DbColumnView {#api-79979447f9f1041222e9}

源码：`src/stdlib/database/column-batch.el:22` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/database/column-batch.el#L22)

访问列批中的一列及其缺失状态。所属批次关闭后，已有视图失效。

```el-signature
export @assign(mode: "shared") class DbColumnView
```

### 示例：读取现有批次的第一列

```el
// @external exampleColumnBatch: DbColumnBatch
import { DbColumnBatch, DbColumnView } from "el:database/column-batch.el"
let view = DbColumnView(exampleColumnBatch, 0)
let top = view.lookup(0)
```

## DbColumnBatch {#api-c58c7a452ae28056bd07}

源码：`src/stdlib/database/column-batch.el:42` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/database/column-batch.el#L42)

将普通行复制到独立拥有的列中。返回值无需保留源批次的租约或原生指针。

```el-signature
export @assign(mode: "shared") class DbColumnBatch
```

### 示例：把逐行读取结果复制为列批

```el
// @external exampleRelation: DbRelationSchema, exampleRowCount: Number, exampleReadRow: fn(Number): DbRow
import { DbColumnBatch } from "el:database/column-batch.el"
let batch = DbColumnBatch(exampleRelation, exampleRowCount, exampleReadRow)
try { console.stdout.writeLine(batch.count) } finally { batch.close() }
```
