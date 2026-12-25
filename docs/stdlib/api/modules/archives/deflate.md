# archives/deflate.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/archives.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 成员总览

- [DeflateReader.remainingBytesHint](#api-fc51c8d140570e95eb57)

## 原始 DEFLATE 流 {#api-3a5149c1f10d0830d980}

源码：`src/stdlib/archives/deflate.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/archives/deflate.el#L1)

读取和生成 RFC 1951 压缩数据。

## DeflateReader {#api-32798aa64241a88061c1}

源码：`src/stdlib/archives/deflate.el:91` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/archives/deflate.el#L91)

按需解压原始 DEFLATE，在多次读取之间保留解压窗口。输入回调以偏移和数量取得压缩字节。

```el-signature
export @assign(mode: "shared") class DeflateReader
```

### 示例：按块读取原始 DEFLATE

```el
import { DeflateReader, deflate } from "el:archives/deflate.el"
import { part } from "el:archives/binary.el"
let packed = deflate(@[10, 11, 12])
let reader = DeflateReader((offset, count) => part(packed, offset, count), Number(packed.count))
let first = reader.read(2)
let rest = reader.read(2)
```

## DeflateReader.remainingBytesHint {#api-fc51c8d140570e95eb57}

源码：`src/stdlib/archives/deflate.el:212` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/archives/deflate.el#L212)

剩余解压八位字节。声明大小只提供上界，结束后才确认精确为零。

```el-signature
fn remainingBytesHint(): RemainingCountHint | nil_t
```

**返回类型**：[`RemainingCountHint`](../collections/sequences/remaining-count.md#api-c44d294d4afb4c41d7c7) | [`nil_t`](../language/values.md#api-86357ad50ef0535f6333)

### 示例：限长解压前查看上界

```el
import { Buffer } from "el:streams/"
import { DeflateReader, deflate } from "el:archives/deflate.el"
import { part } from "el:archives/binary.el"
let packed = deflate(Buffer.from(@[10, 11, 12]))
let reader = DeflateReader((offset, count) => part(packed, offset, count), Number(packed.count), expectedSize: 8)
let hint = reader.remainingBytesHint()
if (hint isnot nil_t) console.stdout.writeLine(hint.upper)
```

## deflate {#api-732966a388928fea5590}

源码：`src/stdlib/archives/deflate.el:301` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/archives/deflate.el#L301)

将八位字节缓冲区压缩为原始 DEFLATE 流。不写入 zlib 或 gzip 封装。

```el-signature
export fn deflate(bytes: Buffer | BufferSlice): Buffer
```

**返回类型**：[`Buffer`](../streams/buffer.md#api-80af2b4a017fc9c8d506)

### 示例：压缩三个字节

```el
import { Buffer } from "el:streams/"
import { deflate } from "el:archives/deflate.el"
let bytes = Buffer.from(@[10, 11, 12])
let packed = deflate(bytes)
```
