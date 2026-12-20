# tools/wiki/markdown-presentation.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/tools.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## Wiki Markdown 显示文本 {#api-f04e20147851a97385dd}

源码：`src/stdlib/tools/wiki/markdown-presentation.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/tools/wiki/markdown-presentation.el#L1)

从 Markdown 源码区间生成显示文本、链接和样式段。

## styledMarkdownParts {#api-fd59299fcd02ceb0b305}

源码：`src/stdlib/tools/wiki/markdown-presentation.el:102` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/tools/wiki/markdown-presentation.el#L102)

在把显示文本划分为散文与链接控件之前，先为源码区间设置样式。

```el-signature
export fn styledMarkdownParts(source: Text, first: Number, end: Number, links: Map<key: Number, value: WikiMarkdownSpan> | nil_t, tableCell: Bool = f, unescapePipe: Bool = f): WikiMarkdownDisplayPart[]
```

**返回类型**：[`WikiMarkdownDisplayPart`](../../../types.md#api-d81282fb69ffc2c88af4)[]

### 示例：将内联代码转换为带显示样式的片段

```el
import { styledMarkdownParts } from "el:tools/wiki/markdown-presentation.el"
let markdown = "Use `help`."
let parts = styledMarkdownParts(markdown, 0, Number(markdown.count), nil)
```

## styledMarkdownText {#api-57d6f1ee13088c13e79c}

源码：`src/stdlib/tools/wiki/markdown-presentation.el:160` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/tools/wiki/markdown-presentation.el#L160)

把源码标记转换为显示文本上互不重叠的样式段。

```el-signature
export fn styledMarkdownText(source: Text, first: Number, end: Number, styles: TextStyleSpan[], tableCell: Bool = f, unescapePipe: Bool = f, links: Map<key: Number, value: WikiMarkdownSpan> | nil_t = nil): Text
```

**返回类型**：[`Text`](../../text/text.md#api-6116e54b075df026a90a)

### 示例：收集显示文本的语义样式范围

```el
import { styledMarkdownText } from "el:tools/wiki/markdown-presentation.el"
import { TextStyleSpan } from "el:user-interface/"
let markdown = "Use `help`."
let styles: TextStyleSpan[] = @[]
let display = styledMarkdownText(markdown, 0, Number(markdown.count), styles)
```
