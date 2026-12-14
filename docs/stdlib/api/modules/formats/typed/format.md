# formats/typed/format.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/formats.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 成员总览

- [BoundFormat.into](#api-3a79192ed4507a8e5b78)

## 把数据声明绑定到格式读取器 {#api-75c738d4582d6eabb208}

源码：`src/stdlib/formats/typed/format.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/typed/format.el#L1)



## field {#api-0d0d8821a80007064cbc}

源码：`src/stdlib/formats/typed/format.el:40` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/typed/format.el#L40)

指定输入中的键名，结果字段名由 fields 中的本地名称决定。

```el-signature
export fn field(source: Text, target: type)
```

### 示例：把外部键映射为 name

```el
let profile = fields(@{name: field("display_name", Text)})
```

## optional {#api-b73ce7ed1ae3af79e2aa}

源码：`src/stdlib/formats/typed/format.el:47` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/typed/format.el#L47)

允许键缺失。缺失时使用 fallback 或 nil，显式 null 仍须满足原规则。

```el-signature
export fn optional(target: type)
```

### 示例：允许省略备注

```el
let item = fields(@{note: optional(Text)})
```

## where {#api-e9973cf962418edaa31c}

源码：`src/stdlib/formats/typed/format.el:55` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/typed/format.el#L55)

校验时对选中的最终值执行纯谓词，直接解析跳过此谓词。

```el-signature
export fn where(target: type, predicate)
```

### 示例：要求名字非空

```el
let name = where(Text, value => value.count > 0)
```

## arrayOf {#api-cac7e92aa0fda9954537}

源码：`src/stdlib/formats/typed/format.el:62` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/typed/format.el#L62)

将元素规则组合为数组规则。

```el-signature
export fn arrayOf(target: type)
```

### 示例：约定每个数组元素都是文本

```el
let tags = formats.JSON.of(arrayOf(Text))
```

## BoundFormat.into {#api-3a79192ed4507a8e5b78}

源码：`src/stdlib/formats/typed/format.el:152` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/typed/format.el#L152)

把绑定结果交给显式工厂。只做布尔校验时不会调用工厂。

```el-signature
fn into(result: type, factory: fn(output): result)
```

### 示例：读取文本并返回长度

```el
let BoundFormat = typeof(formats.JSON.of(Text))
let text: BoundFormat = formats.JSON.of(Text)
let lengths = text.into(Number, value => value.count)
let count = validateAndParseAs(lengths, '"Ada"')
```
