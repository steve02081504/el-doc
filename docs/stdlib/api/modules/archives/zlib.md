# archives/zlib.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/archives.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## zlib 流 {#api-b31d22a18999e887a3ae}

源码：`src/stdlib/archives/zlib.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/archives/zlib.el#L1)

编解码 RFC 1950 流，校验 Adler-32 与可选预设字典。

## encodeZlib {#api-b545c6d6d73a9840f9a6}

源码：`src/stdlib/archives/zlib.el:36` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/archives/zlib.el#L36)

将八位组缓冲区包装为一个不带预设字典的 RFC 1950 流。

```el-signature
export fn encodeZlib(bytes: Buffer | BufferSlice): Buffer
```

**返回类型**：[`Buffer`](../streams/buffer.md#api-80af2b4a017fc9c8d506)

### 示例：压缩两个八位组

```el
import { Buffer } from "el:streams/"
import { encodeZlib } from "el:archives/zlib.el"
let compressed = encodeZlib(Buffer.from(@[65, 66]))
```

## decodeZlib {#api-8a24e66a24cb381ba0a2}

源码：`src/stdlib/archives/zlib.el:52` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/archives/zlib.el#L52)

解码一个完整的 zlib 流，校验其 Adler-32 及任何字典标识。

```el-signature
export fn decodeZlib(bytes: Buffer | BufferSlice, limits: ArchiveLimits = ArchiveLimits(), dictionary: Buffer | BufferSlice | nil_t = nil): Buffer
```

**返回类型**：[`Buffer`](../streams/buffer.md#api-80af2b4a017fc9c8d506)

### 示例：解压刚压缩的两个八位组

```el
import { Buffer } from "el:streams/"
import { encodeZlib, decodeZlib } from "el:archives/zlib.el"
let bytes = decodeZlib(encodeZlib(Buffer.from(@[65, 66])))
```
