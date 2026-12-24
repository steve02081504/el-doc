# archives/tar.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/archives.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## TAR 归档 {#api-d460c3c003f6c27e3a37}

源码：`src/stdlib/archives/tar.el:2` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/archives/tar.el#L2)

按目标或调用方指定的基数存储归档条目。

## encodeDigitTar {#api-acf20ad21255d5f1aa06}

源码：`src/stdlib/archives/tar.el:13` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/archives/tar.el#L13)

编码不压缩的目标数位归档，缺省采用目标基数；options.radix 可指定较小基数。

```el-signature
export fn encodeDigitTar(entries: ArchiveEntry[], options: ArchiveOptions = ArchiveOptions()): Buffer
```

**返回类型**：[`Buffer`](../streams/buffer.md#api-80af2b4a017fc9c8d506)

### 示例：编码空归档

```el
import { encodeDigitTar } from "el:archives/"
let data = encodeDigitTar(@[])
```

## decodeDigitTar {#api-7df7cec27dcc8bf87fc9}

源码：`src/stdlib/archives/tar.el:23` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/archives/tar.el#L23)

解码与所选基数及地址单元宽度匹配的原生 TAR 归档。

```el-signature
export fn decodeDigitTar(data: Buffer | BufferSlice, options: ArchiveOptions = ArchiveOptions()): ArchiveEntry[]
```

**返回类型**：[`ArchiveEntry`](../../types.md#api-566266bfda7d84271278)[]

### 示例：读回空归档

```el
import { encodeDigitTar, decodeDigitTar } from "el:archives/"
let entries = decodeDigitTar(encodeDigitTar(@[]))
```
