# tools/wiki/markdown/model.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../../categories/tools.md) · [模块索引](../../../../modules.md) · [符号索引](../../../../symbols.md)

## Wiki Markdown 数据模型与强类型枚举 {#api-4c49d676e2c7048285f3}

源码：`src/stdlib/tools/wiki/markdown/model.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/tools/wiki/markdown/model.el#L1)

定义 Markdown 解析结果、源码区间、表格对齐、教学容器类别与块行类型。

## wikiMarkdownTableAlignmentName {#api-08dc2898c8585336df86}

源码：`src/stdlib/tools/wiki/markdown/model.el:31` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/tools/wiki/markdown/model.el#L31)

返回表格对齐方式对应的 CSS / 协议字符串（默认对齐为空字符串）。

```el-signature
export fn wikiMarkdownTableAlignmentName(alignment: WikiMarkdownTableAlignment): Text
```

**返回类型**：[`Text`](../../../text/text.md#api-6116e54b075df026a90a)

### 示例：获取表格对齐名称

```el
import { wikiMarkdownTableAlignmentName } from "el:tools/wiki/markdown/model.el"

let name = wikiMarkdownTableAlignmentName(.Center)
```

## wikiMarkdownContainerMarker {#api-a13a06f14266ab3eaee6}

源码：`src/stdlib/tools/wiki/markdown/model.el:55` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/tools/wiki/markdown/model.el#L55)

返回教学容器类别对应的作者源码标记拼写。

```el-signature
export fn wikiMarkdownContainerMarker(kind: WikiMarkdownContainerKind): Text
```

**返回类型**：[`Text`](../../../text/text.md#api-6116e54b075df026a90a)

### 示例：获取教学容器源码标记

```el
import { wikiMarkdownContainerMarker } from "el:tools/wiki/markdown/model.el"

let marker = wikiMarkdownContainerMarker(.Admonition)
```
