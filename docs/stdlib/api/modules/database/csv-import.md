# database/csv-import.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/database.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## CSV 数据源 {#api-b8721c47aada5db2d5e7}

源码：`src/stdlib/database/csv-import.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/database/csv-import.el#L1)

用声明的表结构读取 CSV。

## CsvSource {#api-92d7e6e6edac6abbcc46}

源码：`src/stdlib/database/csv-import.el:372` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/database/csv-import.el#L372)

提供只读单表扫描。每次扫描都打开新的读取器，并验证声明的完整表结构。

```el-signature
export @assign(mode: "shared") class CsvSource extends @shared RelationProvider
```

### 示例：使用已有表结构和读取器工厂建立数据源

```el
// @external exampleCsvSchema: CsvSchema, exampleOpenCsv: fn(): CsvRowReader
import { CsvSource } from "el:database/csv-import.el"
let source = CsvSource(exampleCsvSchema, exampleOpenCsv)
let relation = source.tableSchema(0)
```
