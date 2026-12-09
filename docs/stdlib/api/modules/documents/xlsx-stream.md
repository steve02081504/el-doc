# documents/xlsx-stream.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/documents.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## XLSX 工作簿与工作表流式读取 {#api-3d63490f1a7d13aec59c}

源码：`src/stdlib/documents/xlsx-stream.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/documents/xlsx-stream.el#L1)

打开工作簿并为选定的工作表配置行读取会话。

## openXLSXRows {#api-15ed0ccc8270f22f2bff}

源码：`src/stdlib/documents/xlsx-stream.el:105` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/documents/xlsx-stream.el#L105)

打开标准 XLSX 工作簿。工作表按需解压；共享字符串索引按预算使用内存和私有临时文件。

```el-signature
export fn openXLSXRows(path: Text, options: XlsxReadOptions = XlsxReadOptions()): XlsxRowReader
```

**返回类型**：[`XlsxRowReader`](../../types.md#api-c7d2cc5410b30868f14e)

**注意**：工作簿拥有文件和打开的工作表读取器，使用后应关闭。提前关闭未读尽的工作表会略过剩余内容的校验。

### 示例：读取工作表名称

```el
import { openXLSXRows } from "el:documents/workbook.el"
let workbook = openXLSXRows("report.xlsx")
try { let sheetNames = workbook.sheetNames() }
finally { workbook.close() }
```
