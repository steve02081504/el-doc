# schema/codec.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/schema.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 格式读取器与字段规则之间的投影 {#api-34928e1a0e86ba0b3c4e}

源码：`src/stdlib/schema/codec.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/schema/codec.el#L1)



## FieldError {#api-8c199ac7c6cc0bd40d3d}

源码：`src/stdlib/schema/codec.el:136` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/schema/codec.el#L136)

字段校验错误。path 记录输入路径，actual 记录实际类别或失败原因。offset 和 expected 来自 ParseError。

```el-signature
export @assign(mode: "copy") class FieldError extends ParseError
```

### 示例：指出不符合约定的字段

```el
// @external error: FieldError
console.stderr.writeLine(error.path, " ", error.actual)
```
