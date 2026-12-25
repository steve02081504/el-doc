# streams/dit-stream.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/streams.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 基数原生 Dit 流 {#api-36dd4ab7b717614e24b3}

源码：`src/stdlib/streams/dit-stream.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/streams/dit-stream.el#L1)

按目标基数 `dit_radix()` 与单元宽度 `address_unit_dits()` 把任意长度的 dit 序列紧凑打包进 `Buffer`。
二进制机器上即 bit 流；三进制机器上即充分利用全部 trit 的 trit 流。

## DitWriter {#api-5c4c114e1c952f5feb45}

源码：`src/stdlib/streams/dit-stream.el:21` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/streams/dit-stream.el#L21)

低位优先（LSD-first）把 dit 序列紧凑写入 `Buffer`。

```el-signature
export @assign(mode: "shared") class DitWriter
```

### 示例：按目标基数写入 dit 序列

```el
import { DitWriter } from "el:streams/dit-stream.el"

let writer = DitWriter()
writer.writeDits(5, 3)
let buffer = writer.finish()
buffer.close()
```

## DitReader {#api-827949fb9ec2fd6b2aa7}

源码：`src/stdlib/streams/dit-stream.el:100` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/streams/dit-stream.el#L100)

从 `Buffer` 或 `BufferSlice` 低位优先（LSD-first）读取任意长度的 dit 序列。

```el-signature
export @assign(mode: "shared") class DitReader
```

### 示例：从缓冲区读回打包的 dit 序列

```el
import { DitReader, DitWriter } from "el:streams/dit-stream.el"

let writer = DitWriter()
writer.writeDits(5, 3)
let buffer = writer.finish()
let reader = DitReader(buffer)
let value = reader.readDits(3)
buffer.close()
```
