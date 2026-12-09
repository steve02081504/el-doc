# formats/xml/events.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/formats.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 成员总览

- [XmlEventReader.remainingHint](#api-b601cd87a029d2475c68)

## XML 事件读取 {#api-6b4c18242de8e2d6a123}

源码：`src/stdlib/formats/xml/events.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/xml/events.el#L1)

逐项读取 XML 事件和校验文档边界。

## XmlEventReader {#api-9da77276f6b6713cc845}

源码：`src/stdlib/formats/xml/events.el:47` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/xml/events.el#L47)

逐项解析 XML 事件，并跟踪未闭合的元素。构造时可以传入一个标量读取器。

```el-signature
@assign(mode: "shared")
export class XmlEventReader
```

### 示例：读取一个空元素的事件

```el
import { XmlEventReader } from "el:formats/xml/events.el"
import { FormatReader } from "el:formats/internal/reader.el"
let events = XmlEventReader(FormatReader("<r/>"))
let first = events.next()
```

## XmlEventReader.remainingHint {#api-b601cd87a029d2475c68}

源码：`src/stdlib/formats/xml/events.el:337` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/xml/events.el#L337)

只用现有状态报告剩余 XML 事件数上界，不调用 pull。提示不代替读至 EOF 的文档校验。

```el-signature
fn remainingHint(): RemainingCountHint | nil_t
```

**返回类型**：[`RemainingCountHint`](../../collections/sequences/remaining-count.md#api-c44d294d4afb4c41d7c7) | [`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

### 示例：解析前查询一个短文档的事件数上界

```el
import { XmlEventReader } from "el:formats/xml/events.el"
import { FormatReader } from "el:formats/internal/reader.el"
let events = XmlEventReader(FormatReader("<r/>"))
let hint = events.remainingHint()
if (hint isnot nil_t) console.stdout.writeLine(hint.upper)
```
