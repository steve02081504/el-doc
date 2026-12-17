# errors/coded-failure.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/errors.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 带错误码的诊断 {#api-6a8928bc1745abec69b3}

源码：`src/stdlib/errors/coded-failure.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/errors/coded-failure.el#L1)



## CodedFailure {#api-7c85575004a18219284e}

源码：`src/stdlib/errors/coded-failure.el:12` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/errors/coded-failure.el#L12)

保存错误码和详情。未指定诊断键时，文本转换默认拼接错误码与详情。传入 `displayCode: f` 只显示详情。指定诊断键后，读取消息时按当前语言渲染。

```el-signature
export @assign(mode: "copy") class CodedFailure extends Error
```

### 示例：用法

```el
let failure = CodedFailure("InvalidOption", ": --size")
console.stdout.writeLine(failure.code)
```
