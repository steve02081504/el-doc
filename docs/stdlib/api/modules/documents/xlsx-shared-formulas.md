# documents/xlsx-shared-formulas.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/documents.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## XLSX 共享公式组与声明类型 {#api-da825554ec0289d89be1}

源码：`src/stdlib/documents/xlsx-shared-formulas.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/documents/xlsx-shared-formulas.el#L1)

校验共享公式主从关系、活跃窗口退役与主范围不重叠约束。

## XlsxSharedFormula {#api-298b754a023ebd895448}

源码：`src/stdlib/documents/xlsx-shared-formulas.el:32` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/documents/xlsx-shared-formulas.el#L32)

保存工作表内的共享组编号、主单元格坐标、范围及主表达式。跟随单元格的行列偏移由本单元格坐标减去主坐标得到。

```el-signature
export @assign(mode: "shared") class XlsxSharedFormula
```

### 示例：描述由 A1 到 A3 共享的公式组

```el
import { XlsxSharedFormula } from "el:documents/workbook-model.el"
let group = XlsxSharedFormula(0, 1, 1, "A1:A3", "B1+1")
```
