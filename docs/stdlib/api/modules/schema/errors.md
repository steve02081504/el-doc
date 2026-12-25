# schema/errors.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/schema.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## Schema 错误 {#api-537bae279828eddd1689}

源码：`src/stdlib/schema/errors.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/schema/errors.el#L1)

区分 Schema 定义/配置/反射错误与输入数据字段校验错误。

## SchemaError {#api-0abf09047219779372f0}

源码：`src/stdlib/schema/errors.el:17` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/schema/errors.el#L17)

表示 Schema 声明推导、字段重命名、反射重建或结构投影的配置/定义期错误。
不继承 ParseError，因此不会被 validateAs 当作非法输入吞掉。

```el-signature
export @assign(mode: "copy") class SchemaError extends Error
```

### 示例：构造配置期 SchemaError

```el
import { SchemaError } from "el:schema/errors.el"
let error = SchemaError("Text", subject: "user.name")
console.stdout.writeLine(error.expected)
```

```text
Text
```

## FieldError {#api-ec28aa55f15469732448}

源码：`src/stdlib/schema/errors.el:52` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/schema/errors.el#L52)

字段校验错误。path 记录输入路径，actual 记录实际类别或失败原因，reason 标识结构化失败类别。
offset 和 expected 来自 ParseError。

```el-signature
export @assign(mode: "copy") class FieldError extends ParseError
```

### 示例：指出不符合约定的字段

```el
// @external error: FieldError
console.stderr.writeLine(error.path, " ", error.actual)
```
