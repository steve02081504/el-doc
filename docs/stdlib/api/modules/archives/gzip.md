# archives/gzip.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/archives.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## gzip 成员 {#api-adf2f1ffc3861a564cf8}

源码：`src/stdlib/archives/gzip.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/archives/gzip.el#L1)

将原始八位组压缩为 gzip 成员，或解压并校验连接的成员。

## encodeGzip {#api-8700e5150807def58126}

源码：`src/stdlib/archives/gzip.el:40` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/archives/gzip.el#L40)

把八位组数组包装为一个具有确定性头部字段的 gzip 成员。

```el-signature
export fn encodeGzip(bytes: Number[]): Number[]
```

**返回类型**：[`Number`](../number/number.md#api-3cc24d3ef702e8652fb4)[]

### 示例：压缩两个八位组

```el
import { encodeGzip } from "el:archives/gzip.el"
let member = encodeGzip(@[65, 66])
```

## decodeGzip {#api-99549e4c1b4d7725c3ac}

源码：`src/stdlib/archives/gzip.el:56` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/archives/gzip.el#L56)

拼接已校验的 gzip 成员，允许末尾补零。

```el-signature
export fn decodeGzip(bytes: Number[], limits: ArchiveLimits = ArchiveLimits()): Number[]
```

**返回类型**：[`Number`](../number/number.md#api-3cc24d3ef702e8652fb4)[]

### 示例：解压刚压缩的两个八位组

```el
import { encodeGzip, decodeGzip } from "el:archives/gzip.el"
let bytes = decodeGzip(encodeGzip(@[65, 66]))
```
