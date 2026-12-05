# database/parquet-import.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/database.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## Parquet 数据源 {#api-47a1f44907480e857724}

源码：`src/stdlib/database/parquet-import.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/database/parquet-import.el#L1)

从本地 Parquet 文件读取列数据和表结构。

## DbParquetSource {#api-725fa6ffdd78c3beb785}

源码：`src/stdlib/database/parquet-import.el:171` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/database/parquet-import.el#L171)

扫描本地文件时拥有随机读取器。每次重开文件都会校验列结构。

```el-signature
export @assign(mode: "shared") class DbParquetSource extends @shared DbRelationProvider
```

### 示例：查看已存在的 Parquet 文件的表结构

```el
// @external exampleOpenParquet: fn(): FileReader, exampleParquetMemory: DbExecutionMemory
import { DbParquetSource } from "el:database/parquet-import.el"
let source = DbParquetSource("readings", exampleOpenParquet, exampleParquetMemory)
let relation = source.tableSchema(0)
```
