# formats/typed/bind.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/formats.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 从选中的输入字段构造结果 {#api-39ed3603c1620b1beebc}

源码：`src/stdlib/formats/typed/bind.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/typed/bind.el#L1)



## FieldError {#api-ac447c9c026961cdc410}

源码：`src/stdlib/formats/typed/bind.el:14` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/typed/bind.el#L14)

字段校验错误。path 记录输入路径，actual 记录实际类别或失败原因。offset 和 expected 来自 ParseError。

```el-signature
export @assign(mode: "copy") class FieldError extends ParseError
```

### 示例：指出不符合约定的字段

```el
// @external error: FieldError
console.stderr.writeLine(error.path, " ", error.actual)
```
