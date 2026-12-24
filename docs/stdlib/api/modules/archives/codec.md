# archives/codec.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/archives.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 数位归档接口 {#api-15b7cc98813fbbfc2b2e}

源码：`src/stdlib/archives/codec.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/archives/codec.el#L1)

按文件签名分派归档，并管理数位分卷。

## encodeDigitSevenZip {#api-8140fa86b181c9abb62d}

源码：`src/stdlib/archives/codec.el:61` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/archives/codec.el#L61)

以目标基数或 options.radix 指定的较小基数编码 .7z 数位归档。

```el-signature
export fn encodeDigitSevenZip(entries: ArchiveEntry[], options: ArchiveOptions = ArchiveOptions()): Buffer
```

**返回类型**：[`Buffer`](../streams/buffer.md#api-80af2b4a017fc9c8d506)

### 示例：写一个空归档

```el
import { encodeDigitSevenZip } from "el:archives/"
let units = encodeDigitSevenZip(@[])
```

## decodeDigitSevenZip {#api-f8d54eef8e2b70eb5549}

源码：`src/stdlib/archives/codec.el:70` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/archives/codec.el#L70)

读取与所选数位基数和地址单元宽度匹配的 .7z 数位归档。

```el-signature
export fn decodeDigitSevenZip(data: Buffer | BufferSlice, options: ArchiveOptions = ArchiveOptions()): ArchiveEntry[]
```

**返回类型**：[`ArchiveEntry`](../../types.md#api-566266bfda7d84271278)[]

### 示例：读回同一配置的归档

```el
import { encodeDigitSevenZip, decodeDigitSevenZip } from "el:archives/"
let entries = decodeDigitSevenZip(encodeDigitSevenZip(@[]))
```

## encodeDigitRar {#api-1e004844e258b21bd087}

源码：`src/stdlib/archives/codec.el:79` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/archives/codec.el#L79)

以目标基数或 options.radix 指定的较小基数编码 .rar 数位归档。

```el-signature
export fn encodeDigitRar(entries: ArchiveEntry[], options: ArchiveOptions = ArchiveOptions()): Buffer
```

**返回类型**：[`Buffer`](../streams/buffer.md#api-80af2b4a017fc9c8d506)

### 示例：按基数二写一个空归档

```el
import { ArchiveOptions, encodeDigitRar } from "el:archives/"
let units = encodeDigitRar(@[], ArchiveOptions(radix: 2))
```

## decodeDigitRar {#api-eb983c1cff9752ceacbd}

源码：`src/stdlib/archives/codec.el:88` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/archives/codec.el#L88)

读取与所选数位基数和地址单元宽度匹配的 .rar 数位归档。

```el-signature
export fn decodeDigitRar(data: Buffer | BufferSlice, options: ArchiveOptions = ArchiveOptions()): ArchiveEntry[]
```

**返回类型**：[`ArchiveEntry`](../../types.md#api-566266bfda7d84271278)[]

### 示例：读回同一配置的归档

```el
import { encodeDigitRar, decodeDigitRar } from "el:archives/"
let entries = decodeDigitRar(encodeDigitRar(@[]))
```
