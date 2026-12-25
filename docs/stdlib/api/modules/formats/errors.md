# formats/errors.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/formats.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 格式写入错误 {#api-9154590cc644394d458a}

源码：`src/stdlib/formats/errors.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/errors.el#L1)

定义跨格式序列化共用的写入错误类型与分类。

## FormatWriteError {#api-bc657ba23820b56869f5}

源码：`src/stdlib/formats/errors.el:21` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/errors.el#L21)

表示值无法无损编码为所选格式，或输出超过格式字节限制。

```el-signature
export @assign(mode: "copy") class FormatWriteError extends Error
```

### 示例：捕获格式写入错误

```el
import { FormatWriteError, formats, serializeAs } from "el:formats/"
try { discard(serializeAs(formats.INI, @{ value: "two\nlines" })) }
catch (error: FormatWriteError) { console.error.value(error) }
```
