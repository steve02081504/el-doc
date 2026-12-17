# text/encoding/hex.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/text.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 十六进制编码 {#api-a4e9f08b0cb74ccebf1f}

源码：`src/stdlib/text/encoding/hex.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/encoding/hex.el#L1)

单个八位组对应两个十六进制字符。

## hex_of {#api-975da127782d4897dfeb}

源码：`src/stdlib/text/encoding/hex.el:18` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/encoding/hex.el#L18)

将字节数组编码为小写十六进制文本。

```el-signature
export fn hex_of(bytes: Number[]): Text
```

**返回类型**：[`Text`](../text.md#api-6116e54b075df026a90a)

**失败与异常**：输入包含无效字节时抛出 BinaryError。

### 示例：使用示例

```el
import { hex_of } from "el:text/encoding/hex.el"
let encoded = hex_of(@[0, 255])
```

## hex_bytes {#api-56dd94f4a57641f15696}

源码：`src/stdlib/text/encoding/hex.el:42` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/encoding/hex.el#L42)

将偶数长度的十六进制文本解码为字节数组。

```el-signature
export fn hex_bytes(text: Text): Number[]
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)[]

**失败与异常**：文本长度为奇数或包含非十六进制字符时抛出 EncodingError。

### 示例：使用示例

```el
import { hex_bytes } from "el:text/encoding/hex.el"
let bytes = hex_bytes("00ff")
```
