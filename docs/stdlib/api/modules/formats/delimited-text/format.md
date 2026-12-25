# formats/delimited-text/format.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/formats.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 分隔文本编解码与格式对象 {#api-a4dd8098e6908b448c81}

源码：`src/stdlib/formats/delimited-text/format.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/delimited-text/format.el#L1)

提供 RFC 4180 风格 CSV、TSV 与自定义分隔文本的解析、编码及格式对象构造。

## CSVFormat {#api-fcc8124032d5496325a9}

源码：`src/stdlib/formats/delimited-text/format.el:156` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/delimited-text/format.el#L156)

创建逗号分隔文本格式对象。单元格按原始文本读写，编码使用 CRLF 记录结束。

```el-signature
export fn CSVFormat(limits: FormatLimits = FormatLimits())
```

**参数**：limits 读写共用的字节与解析资源限制。

### 示例：使用自定义限制解析 CSV

```el
import { CSVFormat } from "el:formats/delimited-text/"
import { parseAs } from "el:formats/"
let rows = parseAs(CSVFormat(), "name,role\r\nAda,engineer\r\n")
```

## TSVFormat {#api-eaa4e553dca5784db543}

源码：`src/stdlib/formats/delimited-text/format.el:166` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/delimited-text/format.el#L166)

创建制表符分隔文本格式对象。单元格按原始文本读写，编码使用 CRLF 记录结束。

```el-signature
export fn TSVFormat(limits: FormatLimits = FormatLimits())
```

**参数**：limits 读写共用的字节与解析资源限制。

### 示例：解析制表符分隔文本

```el
import { TSVFormat } from "el:formats/delimited-text/"
import { parseAs } from "el:formats/"
let rows = parseAs(TSVFormat(), "name\trole\r\nAda\tengineer\r\n")
```

## DelimitedFormat {#api-9b522fe45816c842dd56}

源码：`src/stdlib/formats/delimited-text/format.el:177` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/delimited-text/format.el#L177)

创建自定义单字符分隔文本格式对象。分隔符不能为引号或换行字符。

```el-signature
export fn DelimitedFormat(delimiter: Text, limits: FormatLimits = FormatLimits())
```

**参数**：delimiter 单个非引号、非换行分隔字符。

**参数**：limits 读写共用的字节与解析资源限制。

### 示例：使用竖线作为分隔符解析表格

```el
import { DelimitedFormat } from "el:formats/delimited-text/"
import { parseAs } from "el:formats/"
let rows = parseAs(DelimitedFormat("|"), "a|b\r\n1|2\r\n")
```
