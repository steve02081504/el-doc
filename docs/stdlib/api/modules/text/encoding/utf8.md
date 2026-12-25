# text/encoding/utf8.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/text.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## UTF-8 编解码 {#api-1ec11c199b33f8413726}

源码：`src/stdlib/text/encoding/utf8.el:2` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/encoding/utf8.el#L2)

在文本、缓冲区及逐字节回调之间转换，拒绝无效标量和不完整序列。

## encodeUtf8 {#api-c1f27de8163403b7c981}

源码：`src/stdlib/text/encoding/utf8.el:147` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/encoding/utf8.el#L147)

将文本编码为 UTF-8 字节缓冲区。

```el-signature
export fn encodeUtf8(text: Text): Buffer
```

**返回类型**：[`Buffer`](../../streams/buffer.md#api-80af2b4a017fc9c8d506)

**参数**：text 要编码的文本。

**返回值**：按 UTF-8 编码顺序排列的缓冲区。

### 示例：编码文本

```el
import { encodeUtf8 } from "el:text/encoding/utf8.el"
let bytes = encodeUtf8("hello")
```
