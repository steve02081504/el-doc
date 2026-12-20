# streams/buffer.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/streams.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 目标存储单元缓冲区 {#api-ca201872cdd382f13f7d}

源码：`src/stdlib/streams/buffer.el:16` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/streams/buffer.el#L16)

提供基数原生、零装箱的连续 `StorageUnit` 缓冲区 `Buffer`、`BufferSlice` 与 `Dyte`。
在二进制机器上一个单元是 8-bit；在三进制机器上一个单元是完整的目标寻址单元（如 27-trit）。

## BufferSlice {#api-3a5c51873eb669d73ddf}

源码：`src/stdlib/streams/buffer.el:99` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/streams/buffer.el#L99)

`Buffer` 上的零拷贝只读视图，按目标 `StorageUnit` 偏移与长度借用底层连续内存。

```el-signature
export @assign(mode: "shared") class BufferSlice
```

### 示例：切分缓冲区的只读视图

```el
import { Buffer, BufferSlice } from "el:streams/buffer.el"

let buffer = Buffer.from(@[1, 2, 3, 4])
let view: BufferSlice = buffer.slice(1, 2)
let first = view[0]
buffer.close()
```

## Buffer {#api-80af2b4a017fc9c8d506}

源码：`src/stdlib/streams/buffer.el:186` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/streams/buffer.el#L186)

以连续原生 `StorageRegion` 紧凑保存目标寻址单元的可增长缓冲区。

```el-signature
export @assign(mode: "shared") class Buffer
```

### 示例：追加并读取目标存储单元

```el
import { Buffer } from "el:streams/buffer.el"

let buffer = Buffer()
buffer.push(1)
buffer.push(2)
let total = buffer.count
buffer.close()
```
