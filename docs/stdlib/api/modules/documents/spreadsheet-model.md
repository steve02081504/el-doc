# documents/spreadsheet-model.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/documents.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 电子表格核心模型 {#api-c218e8a6376c5aac338e}

源码：`src/stdlib/documents/spreadsheet-model.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/documents/spreadsheet-model.el#L1)

定义单元格值、稀疏单元格、工作表以及通用编码校验辅助。

## CellValue {#api-7eb56ad650e33d04f164}

源码：`src/stdlib/documents/spreadsheet-model.el:20` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/documents/spreadsheet-model.el#L20)

单元格值的变体，包括空值、文本、数值、布尔值、日期时间文本和错误文本。

```el-signature
export data CellValue
```

### 示例：使用示例

```el
import { CellValue } from "el:documents/"
let value = CellValue.Numeric(72)
```

## Worksheet {#api-bc62243866620181112f}

源码：`src/stdlib/documents/spreadsheet-model.el:58` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/documents/spreadsheet-model.el#L58)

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
