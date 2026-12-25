# formats/xml/index.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/formats.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## XML {#api-797d9c3d02dc77067666}

源码：`src/stdlib/formats/xml/index.el:9` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/xml/index.el#L9)

解析受限 XML 文档并保留节点结构。

## xmlRecord {#api-2073e4d18418138e3e48}

源码：`src/stdlib/formats/xml/index.el:255` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/xml/index.el#L255)

显式选择根元素、属性、直接文本、单个或重复子元素，再用 .of 绑定结果。

```el-signature
export fn xmlRecord(root: Text, members: XmlMember[], limits: FormatLimits = FormatLimits())
```

### 示例：读取直接子元素

```el
let user = xmlRecord("user", @[XmlMember("name", .Element)]).of(fields(@{name: Text}))
let row = validateAndParseAs(user, "<user><name>Ada</name></user>")
```
