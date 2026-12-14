# formats/parquet/pages.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/formats.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## Parquet 列块解码 {#api-13df8550301c1e279ff5}

源码：`src/stdlib/formats/parquet/pages.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/parquet/pages.el#L1)

支持单独校验、解析合法输入和校验时逐值交付。

## decodeParquetChunk {#api-7a2a75a3bad00a0ea7ca}

源码：`src/stdlib/formats/parquet/pages.el:188` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/parquet/pages.el#L188)

校验并逐值解码一个列块。后续页面无效时已交付的值不会撤回。调用方拥有输入字节，并负责分配与释放预算回调。

```el-signature
export fn decodeParquetChunk(bytes: Number[], chunk: ParquetChunk, field: ParquetField, accept: fn(any): nil_t, reserve: fn(Number): nil_t, release: fn(Number): nil_t)
```

### 示例：把列块逐值交给消费函数

```el
// @external exampleChunkBytes: Number[], exampleChunk: ParquetChunk, exampleField: ParquetField, exampleAccept: fn(any): nil_t, exampleReserve: fn(Number): nil_t, exampleRelease: fn(Number): nil_t
import { decodeParquetChunk } from "el:formats/parquet/pages.el"
decodeParquetChunk(exampleChunkBytes, exampleChunk, exampleField, exampleAccept, exampleReserve, exampleRelease)
```
