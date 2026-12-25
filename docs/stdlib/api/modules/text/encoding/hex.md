# text/encoding/hex.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/text.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 十六进制编码 {#api-a4e9f08b0cb74ccebf1f}

源码：`src/stdlib/text/encoding/hex.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/encoding/hex.el#L1)

单个八位组对应两个十六进制字符。

## is_lower_hex {#api-d17f8da2721364f97183}

源码：`src/stdlib/text/encoding/hex.el:17` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/encoding/hex.el#L17)

判断文本是否为小写十六进制串；提供长度时同时要求字符数精确匹配。

```el-signature
export fn is_lower_hex(value: Text, length: Number | nil_t = nil): Bool
```

**返回类型**：[`Bool`](../../language/values.md#api-3f0af31783849ef30c6e)

### 示例：使用示例

```el
import { is_lower_hex } from "el:text/encoding/hex.el"
let ok = is_lower_hex("00ff", 4)
```

## hex_of {#api-975da127782d4897dfeb}

源码：`src/stdlib/text/encoding/hex.el:30` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/encoding/hex.el#L30)

将缓冲区编码为小写十六进制文本。

```el-signature
export fn hex_of(bytes: Buffer | BufferSlice): Text
```

**返回类型**：[`Text`](../text.md#api-6116e54b075df026a90a)

**失败与异常**：输入包含无效字节时抛出 BinaryError。

### 示例：使用示例

```el
import { hex_of } from "el:text/encoding/hex.el"
import { Buffer } from "el:streams/buffer.el"
let encoded = hex_of(Buffer.from(@[0, 255]))
```

## hex_bytes {#api-56dd94f4a57641f15696}

源码：`src/stdlib/text/encoding/hex.el:55` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/encoding/hex.el#L55)

将偶数长度的十六进制文本解码为缓冲区。

```el-signature
export fn hex_bytes(text: Text): Buffer
```

**返回类型**：[`Buffer`](../../streams/buffer.md#api-80af2b4a017fc9c8d506)

**失败与异常**：文本长度为奇数或包含非十六进制字符时抛出 EncodingError。

### 示例：使用示例

```el
import { hex_bytes } from "el:text/encoding/hex.el"
let bytes = hex_bytes("00ff")
```
