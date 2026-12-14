# formats/xml/binding.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/formats.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## XML 输入绑定 {#api-ba8633b576d53e3fa03e}

源码：`src/stdlib/formats/xml/binding.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/xml/binding.el#L1)

以限定名匹配属性和直接子元素。未选中的子树只消费事件。

## XmlSource {#api-a15fcf6e047176def3ea}

源码：`src/stdlib/formats/xml/binding.el:15` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/xml/binding.el#L15)

指定成员取自属性、单个子元素、重复子元素或当前元素的直接文本。

```el-signature
export enum XmlSource
```

### 示例：选取子元素

```el
let source = XmlSource.Element
```

## XmlMember {#api-0c084a2964928683f756}

源码：`src/stdlib/formats/xml/binding.el:24` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/xml/binding.el#L24)

按限定名选择 XML 成员。key 指定输出键，可用于区分同名属性和子元素。

```el-signature
export @assign(mode: "copy") class XmlMember
```

### 示例：将属性转换为数值

```el
let id = XmlMember("id", .Attribute, text => Number(text))
```
