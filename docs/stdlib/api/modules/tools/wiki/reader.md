# tools/wiki/reader.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/tools.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## Wiki 阅读视图 {#api-8b3fff792d355fcb0223}

源码：`src/stdlib/tools/wiki/reader.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/tools/wiki/reader.el#L1)

组合可见导航图、课程目录、附件清单、Markdown 索引与代码符号解析，向原生和浏览器阅读器提供统一只读查询接口。

## visibleWikiIds {#api-41a0a1e3ce0a181a969b}

源码：`src/stdlib/tools/wiki/reader.el:28` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/tools/wiki/reader.el#L28)

按阅读顺序收集 Wiki 快照中全部作者页面、模块文档页面与导出声明的身份标识。

```el-signature
export fn visibleWikiIds(wiki: Wiki): Text[]
```

**返回类型**：[`Text`](../../text/text.md#api-6116e54b075df026a90a)[]

### 示例：收集 Wiki 可见节点标识

```el
// @external wiki: Wiki
import { visibleWikiIds } from "el:tools/wiki/reader.el"

let ids = visibleWikiIds(wiki)
```
