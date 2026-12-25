# formats/typed/fields.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/formats.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 按字段选择输入 {#api-b4bbd3ff84c6d0aae3b0}

源码：`src/stdlib/formats/typed/fields.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/typed/fields.el#L1)



## fields {#api-12d05f7b066d4b2d55ce}

源码：`src/stdlib/formats/typed/fields.el:49` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/typed/fields.el#L49)

用字段表选择对象成员。字面量返回具名字段的记录规则，运行时表返回动态文档规则。

```el-signature
export syntax fields
```

### 示例：给远端字段起本地名称

```el
import { fields, field, formats, parseAs } from "el:formats/"
let profile = formats.JSON.of(fields(@{ name: field("display_name", Text) }))
let name: Text = parseAs(profile, '{"display_name":"Ada"}').name
```
