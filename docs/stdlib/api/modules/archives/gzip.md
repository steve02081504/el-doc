# archives/gzip.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/archives.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## gzip 成员 {#api-adf2f1ffc3861a564cf8}

源码：`src/stdlib/archives/gzip.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/archives/gzip.el#L1)

将原始八位组压缩为 gzip 成员，或解压并校验连接的成员。

## encodeGzip {#api-8700e5150807def58126}

源码：`src/stdlib/archives/gzip.el:44` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/archives/gzip.el#L44)

把八位组缓冲区包装为一个具有确定性头部字段的 gzip 成员。

```el-signature
export fn encodeGzip(bytes: Buffer | BufferSlice): Buffer
```

**返回类型**：[`Buffer`](../streams/buffer.md#api-80af2b4a017fc9c8d506)

### 示例：压缩两个八位组

```el
import { Buffer } from "el:streams/"
import { encodeGzip } from "el:archives/gzip.el"
let member = encodeGzip(Buffer.from(@[65, 66]))
```

## decodeGzip {#api-99549e4c1b4d7725c3ac}

源码：`src/stdlib/archives/gzip.el:60` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/archives/gzip.el#L60)

拼接已校验的 gzip 成员，允许末尾补零。

```el-signature
export fn decodeGzip(bytes: Buffer | BufferSlice, limits: ArchiveLimits = ArchiveLimits()): Buffer
```

**返回类型**：[`Buffer`](../streams/buffer.md#api-80af2b4a017fc9c8d506)

### 示例：解压刚压缩的两个八位组

```el
import { Buffer } from "el:streams/"
import { encodeGzip, decodeGzip } from "el:archives/gzip.el"
let bytes = decodeGzip(encodeGzip(Buffer.from(@[65, 66])))
```
