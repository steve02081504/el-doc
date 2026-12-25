# formats/delimited-text/records.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/formats.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 分隔文本记录投影 {#api-c3a10a03194fb0668c10}

源码：`src/stdlib/formats/delimited-text/records.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/delimited-text/records.el#L1)

按表头列名和可选列转换函数将 CSV/TSV 行投影为类型化格式输入。

## DelimitedColumn {#api-ae65a25c22678ca8826f}

源码：`src/stdlib/formats/delimited-text/records.el:19` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/delimited-text/records.el#L19)

为选中的列指定文本转换函数。转换须纯且可重复调用。未转换的列保留原文，空字符串也算出现。

```el-signature
export @assign(mode: "copy") class DelimitedColumn
```

### 示例：将编号列转成数值

```el
let idColumn = DelimitedColumn("id", text => Number(text))
```

## csvRecords {#api-1b3fa16b92e13c9751fd}

源码：`src/stdlib/formats/delimited-text/records.el:110` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/delimited-text/records.el#L110)

创建 CSV 记录格式。header 为 nil 时以第一条记录命名列，显式传入列名时从第一条记录读取数据。

```el-signature
export fn csvRecords(header: Text[] | nil_t, columns: DelimitedColumn[] = @[], limits: FormatLimits = FormatLimits())
```

### 示例：从首行读取列名

```el
let csv = csvRecords(nil).of(arrayOf(fields(@{name: Text})))
let rows = validateAndParseAs(csv, "name\r\nAda\r\n")
```

## tsvRecords {#api-0fa1975089f90d09d885}

源码：`src/stdlib/formats/delimited-text/records.el:120` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/delimited-text/records.el#L120)

按 csvRecords 的表头与列转换规则读取制表符分隔的记录。

```el-signature
export fn tsvRecords(header: Text[] | nil_t, columns: DelimitedColumn[] = @[], limits: FormatLimits = FormatLimits())
```

### 示例：为没有表头的数据指定列名

```el
let tsv = tsvRecords(@["name", "city"]).of(arrayOf(fields(@{name: Text})))
let rows = validateAndParseAs(tsv, "Ada\tLondon\n")
```
