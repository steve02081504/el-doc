# archives/pkzip.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/archives.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 成员总览

- [PkZipEntryReader.remainingBytesHint](#api-41f507e16c15c2d85ffa)

## PKZIP 条目 {#api-2238242a9caf505df957}

源码：`src/stdlib/archives/pkzip.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/archives/pkzip.el#L1)

访问 ZIP 条目的元数据和解压流。

## PkZipEntryReader {#api-6b8130c0780e41b5f774}

源码：`src/stdlib/archives/pkzip.el:766` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/archives/pkzip.el#L766)

从一个 PKZIP 条目的数据源读取未压缩字节。读到终点时核对声明大小，以及调用方提供的 CRC。

```el-signature
export @assign(mode: "shared") class PkZipEntryReader
```

### 示例：分段读取未压缩的 ZIP 条目

```el
import { Buffer } from "el:streams/"
import { PkZipEntryReader } from "el:archives/pkzip.el"
import { part } from "el:archives/binary.el"
let payload = Buffer.from(@[10, 11, 12])
let reader = PkZipEntryReader((offset, count) => part(payload, offset, count), 0, 3, 3, nil)
let first = reader.read(2)
let rest = reader.read(2)
```

## PkZipEntryReader.remainingBytesHint {#api-41f507e16c15c2d85ffa}

源码：`src/stdlib/archives/pkzip.el:805` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/archives/pkzip.el#L805)

剩余未压缩八位字节数，不是剩余 read 调用次数。不会解压或验证内容。

```el-signature
fn remainingBytesHint(): RemainingCountHint | nil_t
```

**返回类型**：[`RemainingCountHint`](../collections/sequences/remaining-count.md#api-c44d294d4afb4c41d7c7) | [`nil_t`](../language/values.md#api-86357ad50ef0535f6333)

### 示例：检查未压缩 ZIP 条目的剩余长度

```el
import { Buffer } from "el:streams/"
import { PkZipEntryReader } from "el:archives/pkzip.el"
import { part } from "el:archives/binary.el"
let data = Buffer.from(@[10, 11, 12])
let reader = PkZipEntryReader((offset, count) => part(data, offset, count), 0, 3, 3, nil)
reader.read(2)
let hint = reader.remainingBytesHint()
if (hint isnot nil_t) console.stdout.writeLine(hint.exact)
```
