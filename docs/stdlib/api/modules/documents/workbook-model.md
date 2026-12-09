# documents/workbook-model.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/documents.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 电子表格工作簿 {#api-ed5cbb8d6b1fee79916f}

源码：`src/stdlib/documents/workbook-model.el:5` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/documents/workbook-model.el#L5)

电子表格工作簿相关接口。

## CellValue {#api-fc76f3c1c0220723677a}

源码：`src/stdlib/documents/workbook-model.el:30` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/documents/workbook-model.el#L30)

单元格值的变体，包括空值、文本、数值、布尔值、日期时间文本和错误文本。

```el-signature
export data CellValue
```

### 示例：使用示例

```el
import { CellValue } from "el:documents/"
let value = CellValue.Numeric(72)
```

## XlsxSharedFormula {#api-8bfea3856b80a069b964}

源码：`src/stdlib/documents/workbook-model.el:45` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/documents/workbook-model.el#L45)

保存工作表内的共享组编号、主单元格坐标、范围及主表达式。跟随单元格的行列偏移由本单元格坐标减去主坐标得到。

```el-signature
export @assign(mode: "shared") class XlsxSharedFormula
```

### 示例：描述由 A1 到 A3 共享的公式组

```el
import { XlsxSharedFormula } from "el:documents/workbook-model.el"
let group = XlsxSharedFormula(0, 1, 1, "A1:A3", "B1+1")
```

## Worksheet {#api-2a2776a35e533aff0f87}

源码：`src/stdlib/documents/workbook-model.el:109` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/documents/workbook-model.el#L109)

按一基行列坐标保存稀疏单元格；缺失单元格读取为空值。

```el-signature
export @assign(mode: "shared") class Worksheet
```

### 示例：使用示例

```el
import { Worksheet, CellValue } from "el:documents/"
let sheet = Worksheet("Data")
sheet.set(1, 1, CellValue.Text("Name"))
let value = sheet.get(1, 1)
```

## readWorkbook {#api-e8cb9c9807cc460e703f}

源码：`src/stdlib/documents/workbook-model.el:503` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/documents/workbook-model.el#L503)

读取 XLSX 或 ODS 文件并解析为工作簿。

```el-signature
export fn readWorkbook(path: Text, radix: Number | nil_t = nil): Workbook
```

**返回类型**：[`Workbook`](../../types.md#api-a3eabcfcfd35fc660af4)

**失败与异常**：文件读取、包格式或不支持的表格内容出错时传播错误。

### 示例：使用示例

```el
import { readWorkbook } from "el:documents/"
let workbook = readWorkbook("report.xlsx")
```
