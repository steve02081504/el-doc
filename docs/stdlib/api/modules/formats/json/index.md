# formats/json/index.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/formats.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## JSON 解码 {#api-7ea00058a6d26927fcd0}

源码：`src/stdlib/formats/json/index.el:5` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/json/index.el#L5)

将严格 JSON 文本解析为 EL 的动态对象、数组、文本、数值与布尔/空值。

## JSONFormat {#api-3c46cb0001693b6cd57f}

源码：`src/stdlib/formats/json/index.el:50` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/json/index.el#L50)

按给定的 JsonLimits 创建 JSON 格式对象。默认保留重复键的最后一个值，检查时可要求拒绝重复键。

```el-signature
export fn JSONFormat(limits: FormatLimits = JsonLimits())
```

### 示例：拒绝重复键

```el
let json = JSONFormat(JsonLimits(@{rejectDuplicateKeys: t}))
let valid = validateAs(json, '{"id":1,"id":2}')
```
