# documents/xlsx-rows.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/documents.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 成员总览

- [XlsxSheetReader.remainingHint](#api-51ca99321356fd55737c)

## XLSX 工作表逐行读取 {#api-1c40d9f75a72a707db26}

源码：`src/stdlib/documents/xlsx-rows.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/documents/xlsx-rows.el#L1)

记录读取位置，管理逐行发布、取消与读流收束。

## XlsxSheetReader {#api-e9fade9269ea31e29840}

源码：`src/stdlib/documents/xlsx-rows.el:70` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/documents/xlsx-rows.el#L70)

从 XML 事件逐行读取一个 XLSX 工作表部件，拥有传入的事件源。需要读取共享字符串时，调用方可提供接收零基索引的解析函数。

```el-signature
export @assign(mode: "shared") class XlsxSheetReader
```

### 示例：从单个工作表部件读一行

```el
import { XlsxSheetReader } from "el:documents/xlsx-rows.el"
import { XmlEventReader } from "el:formats/xml/index.el"
import { FormatReader } from "el:formats/internal/reader.el"
let xml = '<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><sheetData><row r="10"/></sheetData></worksheet>'
let sheet = XlsxSheetReader(XmlEventReader(FormatReader(xml)))
try { let row = sheet.next() } finally { sheet.close() }
```

## XlsxSheetReader.remainingHint {#api-51ca99321356fd55737c}

源码：`src/stdlib/documents/xlsx-rows.el:188` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/documents/xlsx-rows.el#L188)

剩余实际输出行数的上界，不将工作表坐标范围当作行数，也不会解压/读入数据。

```el-signature
fn remainingHint(): RemainingCountHint | nil_t
```

**返回类型**：[`RemainingCountHint`](../collections/sequences/remaining-count.md#api-c44d294d4afb4c41d7c7) | [`nil_t`](../language/values.md#api-86357ad50ef0535f6333)

### 示例：查询稀疏工作表的剩余行数上界

```el
import { XlsxSheetReader } from "el:documents/xlsx-rows.el"
import { XmlEventReader } from "el:formats/xml/index.el"
import { FormatReader } from "el:formats/internal/reader.el"
let xml = '<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><sheetData><row r="10"/></sheetData></worksheet>'
let sheet = XlsxSheetReader(XmlEventReader(FormatReader(xml)))
try {
	let hint = sheet.remainingHint()
	if (hint isnot nil_t) console.stdout.writeLine(hint.upper)
} finally { sheet.close() }
```
