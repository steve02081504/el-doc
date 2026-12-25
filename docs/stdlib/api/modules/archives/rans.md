# archives/rans.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/archives.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 成员总览

- [RansModel.fromFrequencies](#api-4326ff501aaee75399bd)
- [RansModel.fromBuffer](#api-433055c02c88845c9496)
- [RansModel.frequency](#api-ff946f7dba9e62b483cd)
- [RansModel.cumulative](#api-c7df8d46190950e22ce7)
- [RansModel.lookup](#api-e9bad493cedcfbeee600)

## 进制原生 rANS 熵编解码 {#api-3d528b0efdca18912b37}

源码：`src/stdlib/archives/rans.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/archives/rans.el#L1)

提供与目标地址单元基数无关的 rANS（Range Asymmetric Numeral Systems）统计模型、流式编解码与自包含压缩/解压实现。
所有归一化与状态转移均按 `addressUnitBase()` 以精确整数乘除模完成，不假设二进制位宽。

## RansModel {#api-98661fdbc158867d2ee5}

源码：`src/stdlib/archives/rans.el:130` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/archives/rans.el#L130)

rANS 符号频次与累积分布模型。
维护归一化频次（每个活跃符号至少为 1，总和精确等于 `scale`）以及正向/逆向查表结构。

```el-signature
export @assign(mode: "shared") class RansModel
```

### 示例：构造归一化 rANS 模型

```el
import { RansModel } from "el:archives/rans.el"
let model = RansModel(2, 4, @[0, 1], @[3, 1])
console.stdout.writeLine(model.scale)
```

## RansModel.fromFrequencies {#api-4326ff501aaee75399bd}

源码：`src/stdlib/archives/rans.el:215` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/archives/rans.el#L215)

从原始频次数组构造归一化 rANS 模型；若请求缩放总量小于活跃符号数，则自动向上对齐至活跃符号数。

```el-signature
static fn fromFrequencies(frequencies: Number[] where { it.count >= 1 }, scale: PositiveInteger = 4096): RansModel
```

**返回类型**：[`RansModel`](rans.md#api-98661fdbc158867d2ee5)

### 示例：从频次数组构造模型

```el
import { RansModel } from "el:archives/rans.el"
let model = RansModel.fromFrequencies(@[3, 1], 16)
console.stdout.writeLine(model.frequency(0))
```

## RansModel.fromBuffer {#api-433055c02c88845c9496}

源码：`src/stdlib/archives/rans.el:244` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/archives/rans.el#L244)

统计输入 `Buffer` 中各目标地址单元（`Dyte`）的出现频次并构造归一化 rANS 模型。

```el-signature
static fn fromBuffer(data: Buffer, scale: PositiveInteger = 4096): RansModel
```

**返回类型**：[`RansModel`](rans.md#api-98661fdbc158867d2ee5)

### 示例：从缓冲区统计频次并构造模型

```el
import { Buffer } from "el:streams/buffer.el"
import { RansModel } from "el:archives/rans.el"
let data = Buffer.from(@[0, 0, 1, 0])
let model = RansModel.fromBuffer(data, 16)
console.stdout.writeLine(model.scale)
```

## RansModel.frequency {#api-ff946f7dba9e62b483cd}

源码：`src/stdlib/archives/rans.el:297` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/archives/rans.el#L297)

返回指定符号的归一化频次（未出现符号为 0）。

```el-signature
fn frequency(symbol: Natural): Number
```

**返回类型**：[`Number`](../number/number.md#api-3cc24d3ef702e8652fb4)

### 示例：查询符号的归一化频次

```el
import { RansModel } from "el:archives/rans.el"
let model = RansModel(2, 4, @[0, 1], @[3, 1])
console.stdout.writeLine(model.frequency(0))
```

## RansModel.cumulative {#api-c7df8d46190950e22ce7}

源码：`src/stdlib/archives/rans.el:311` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/archives/rans.el#L311)

返回指定符号之前的归一化累积频次。

```el-signature
fn cumulative(symbol: Natural): Number
```

**返回类型**：[`Number`](../number/number.md#api-3cc24d3ef702e8652fb4)

### 示例：查询符号的累积频次

```el
import { RansModel } from "el:archives/rans.el"
let model = RansModel(2, 4, @[0, 1], @[3, 1])
console.stdout.writeLine(model.cumulative(1))
```

## RansModel.lookup {#api-e9bad493cedcfbeee600}

源码：`src/stdlib/archives/rans.el:326` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/archives/rans.el#L326)

根据 `[0, scale)` 内的槽位值反查对应的符号。

```el-signature
fn lookup(slot: Natural): Number
```

**返回类型**：[`Number`](../number/number.md#api-3cc24d3ef702e8652fb4)

### 示例：根据槽位值反查符号

```el
import { RansModel } from "el:archives/rans.el"
let model = RansModel(2, 4, @[0, 1], @[3, 1])
console.stdout.writeLine(model.lookup(3))
```

## ransEncode {#api-e1da328427e2b0a0fac5}

源码：`src/stdlib/archives/rans.el:351` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/archives/rans.el#L351)

使用给定的 `RansModel` 对输入 `Buffer` 执行进制原生 rANS 熵编码。
逆序编码符号并在超界前刷出 `Dyte`，最终反转码流使解码端可正序流式解码。

```el-signature
export fn ransEncode(data: Buffer, model: RansModel): Buffer
```

**返回类型**：[`Buffer`](../streams/buffer.md#api-80af2b4a017fc9c8d506)

### 示例：使用统计模型编码缓冲区

```el
import { Buffer } from "el:streams/buffer.el"
import { RansModel, ransEncode } from "el:archives/rans.el"
let data = Buffer.from(@[0, 1, 0, 0])
let model = RansModel.fromBuffer(data, 16)
let encoded = ransEncode(data, model)
console.stdout.writeLine(encoded.count)
```

## ransDecode {#api-66476808b2cf17aa7d65}

源码：`src/stdlib/archives/rans.el:406` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/archives/rans.el#L406)

使用给定的 `RansModel` 从 rANS 码流正序解码 `outputLength` 个目标地址单元并还原为 `Buffer`。

```el-signature
export fn ransDecode(encoded: Buffer, outputLength: Natural, model: RansModel): Buffer
```

**返回类型**：[`Buffer`](../streams/buffer.md#api-80af2b4a017fc9c8d506)

### 示例：解码 rANS 码流还原数据

```el
import { Buffer } from "el:streams/buffer.el"
import { RansModel, ransEncode, ransDecode } from "el:archives/rans.el"
let data = Buffer.from(@[0, 1, 0, 0])
let model = RansModel.fromBuffer(data, 16)
let encoded = ransEncode(data, model)
let decoded = ransDecode(encoded, Number(data.count), model)
console.stdout.writeLine(decoded.count)
```

## ransCompress {#api-14a3c7e7f4edbfda9037}

源码：`src/stdlib/archives/rans.el:478` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/archives/rans.el#L478)

将任意 `Buffer` 压缩为自包含的进制原生 rANS 格式（含头部、稀疏归一化频次表与 rANS 码流）。

```el-signature
export fn ransCompress(data: Buffer): Buffer
```

**返回类型**：[`Buffer`](../streams/buffer.md#api-80af2b4a017fc9c8d506)

### 示例：压缩缓冲区为自包含 rANS 数据流

```el
import { Buffer } from "el:streams/buffer.el"
import { ransCompress } from "el:archives/rans.el"
let data = Buffer.from(@[0, 0, 1, 0, 0, 1])
let compressed = ransCompress(data)
console.stdout.writeLine(compressed.count)
```

## ransDecompress {#api-5a5d398c98d3dd992e7b}

源码：`src/stdlib/archives/rans.el:533` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/archives/rans.el#L533)

解压由 `ransCompress` 生成的自包含进制原生 rANS 数据流，精确还原原始 `Buffer`。

```el-signature
export fn ransDecompress(compressed: Buffer): Buffer
```

**返回类型**：[`Buffer`](../streams/buffer.md#api-80af2b4a017fc9c8d506)

### 示例：解压自包含 rANS 数据流

```el
import { Buffer } from "el:streams/buffer.el"
import { ransCompress, ransDecompress } from "el:archives/rans.el"
let data = Buffer.from(@[0, 0, 1, 0, 0, 1])
let restored = ransDecompress(ransCompress(data))
console.stdout.writeLine(restored.count)
```
