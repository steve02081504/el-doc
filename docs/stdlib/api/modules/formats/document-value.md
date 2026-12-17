# formats/document-value.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/formats.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 结构化文档值 {#api-c77065c465f93ee01f9e}

源码：`src/stdlib/formats/document-value.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/document-value.el#L1)



## DocumentValue {#api-74045a5bdca44d96bfa0}

源码：`src/stdlib/formats/document-value.el:20` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/document-value.el#L20)

结构化文档中的动态值。对象按文本键访问，数组按零基整数下标访问。
缺失字段和显式空值均得到 nil，数组越界抛出 RangeError；对不匹配的值使用下标会抛出 ParseError。

```el-signature
@runtimeChecked(index: lookupDocumentValue, iterate: nativeIterate)
export let DocumentValue: type = any
```

**类型**：[`type`](../../../../reference/language/types.md)

### 示例：从 JSON 文档读取字段

```el
import { DocumentValue, formats, parseAs } from "el:formats/"
const document = parseAs(formats.JSON, "{\"name\": \"Ada\"}")
const name: DocumentValue = document["name"]
```
