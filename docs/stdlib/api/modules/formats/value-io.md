# formats/value-io.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/formats.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 格式值读写 {#api-af355377b4ec9c76f856}

源码：`src/stdlib/formats/value-io.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/value-io.el#L1)

按格式读写内存中的文本或字节。

## validateAndParseAs {#api-cf413d2c1ed35d48725a}

源码：`src/stdlib/formats/value-io.el:11` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/value-io.el#L11)

校验输入并取值。需要同时完成这两件事时直接调用，避免先 validateAs 再 parseAs。

```el-signature
export fn validateAndParseAs(format, source: Text)
```

### 示例：从已有的 JSON 文本读取值

```el
import { validateAndParseAs, formats } from "el:formats/"
let value = validateAndParseAs(formats.JSON, "{\"enabled\":true}")
```

## validateAs {#api-9b06b3ecbf0055c47ef0}

源码：`src/stdlib/formats/value-io.el:20` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/value-io.el#L20)

按所选格式和限制检查完整输入。校验成功不保证可变输入此后仍然有效。

```el-signature
export fn validateAs(format, source: Text): Bool
```

**返回类型**：[`Bool`](../language/values.md#api-3f0af31783849ef30c6e)

### 示例：检查 JSON 数组

```el
let valid = validateAs(formats.JSON, "[1, 2]")
```

## parseAs {#api-ea08b9e7893fb3fb521d}

源码：`src/stdlib/formats/value-io.el:29` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/value-io.el#L29)

只按约定取值。调用者保证输入符合所选格式、编码及配置。解析成功不能证明输入合法。

```el-signature
export fn parseAs(format, source: Text)
```

### 示例：读取已知合法的 JSON 数组

```el
let values = parseAs(formats.JSON, "[1, 2]")
```

## serializeAs {#api-f5c7b4e7bf5e8f2e2a57}

源码：`src/stdlib/formats/value-io.el:39` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/value-io.el#L39)

将值写入内存。文本格式返回 Text，二进制格式返回字节数组。

```el-signature
export fn serializeAs(format, value)
```

### 示例：把值写成 JSON 文本

```el
import { serializeAs, formats } from "el:formats/"
let source = serializeAs(formats.JSON, @{ enabled: t })
```
