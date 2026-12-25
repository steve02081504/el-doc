# archives/binary.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/archives.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 归档二进制读写 {#api-550925e2c24e1e40dc0d}

源码：`src/stdlib/archives/binary.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/archives/binary.el#L1)



## part {#api-fae160acc3595c76e137}

源码：`src/stdlib/archives/binary.el:89` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/archives/binary.el#L89)

复制归档输入中的一段八位字节。偏移从零开始，指定范围必须在输入内。

```el-signature
export fn part(bytes: Buffer | BufferSlice, at: Number, count: Number): Buffer
```

**返回类型**：[`Buffer`](../streams/buffer.md#api-80af2b4a017fc9c8d506)

### 示例：从第二个字节起取两个字节

```el
import { Buffer } from "el:streams/"
import { part } from "el:archives/binary.el"
let bytes = Buffer.from(@[10, 20, 30, 40])
let middle = part(bytes, 1, 2)
```
