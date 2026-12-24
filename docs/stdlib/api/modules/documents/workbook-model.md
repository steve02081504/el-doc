# documents/workbook-model.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/documents.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 电子表格工作簿 {#api-ed5cbb8d6b1fee79916f}

源码：`src/stdlib/documents/workbook-model.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/documents/workbook-model.el#L1)

提供工作簿模型以及 XLSX 与 ODS 的统一编解码入口。

## readWorkbook {#api-e8cb9c9807cc460e703f}

源码：`src/stdlib/documents/workbook-model.el:51` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/documents/workbook-model.el#L51)

读取 XLSX 或 ODS 文件并解析为工作簿。

```el-signature
export fn readWorkbook(path, radix: Number | nil_t = nil): Workbook
```

**返回类型**：[`Workbook`](../../types.md#api-a3eabcfcfd35fc660af4)

**失败与异常**：文件读取、包格式或不支持的表格内容出错时传播错误。

### 示例：使用示例

```el
import { readWorkbook } from "el:documents/"
let workbook = readWorkbook("report.xlsx")
```
