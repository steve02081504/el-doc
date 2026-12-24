# multimedia/video/ebml.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/multimedia.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## EBML 编解码原语 {#api-6947de4dfaa043d6451a}

源码：`src/stdlib/multimedia/video/ebml.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/video/ebml.el#L1)

纯 EL 实现标准 EBML（RFC 8794）元素 ID、变长整数（VINT）、整数、IEEE 754 浮点与 UTF-8 文本编解码。

## EbmlVint {#api-911c673228070e358513}

源码：`src/stdlib/multimedia/video/ebml.el:68` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/video/ebml.el#L68)

表示解析后的 EBML 变长整数（VINT）及其字节长度和全 1 标志。

```el-signature
export @assign(mode: "copy") class EbmlVint
```

### 示例：读取变长整数的数值

```el
import { EbmlVint, encodeEbmlSize, readEbmlVint } from "el:multimedia/video/ebml.el"
let bytes = encodeEbmlSize(12)
let parsed: EbmlVint = readEbmlVint(bytes, 0, Number(bytes.count), t)
let result = parsed.value
```

## EbmlElement {#api-5a99e7aa110efb943b8a}

源码：`src/stdlib/multimedia/video/ebml.el:88` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/video/ebml.el#L88)

表示解析后的 EBML 元素头部及数据边界。

```el-signature
export @assign(mode: "copy") class EbmlElement
```

### 示例：读取元素标识

```el
import { EbmlElement, ebmlUintElement, readEbmlElement } from "el:multimedia/video/ebml.el"
let bytes = ebmlUintElement(0xD7, 1)
let parsed: EbmlElement = readEbmlElement(bytes, 0, Number(bytes.count))
let result = parsed.id
```

## encodeEbmlId {#api-7da951c498ebfa4fe2bd}

源码：`src/stdlib/multimedia/video/ebml.el:110` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/video/ebml.el#L110)

将 1 至 4 字节的合法 EBML Element ID 编码为大端八位组序列。

```el-signature
export fn encodeEbmlId(id: Number): Number[]
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)[]

### 示例：编码元素 ID

```el
import { encodeEbmlId } from "el:multimedia/video/ebml.el"
let bytes = encodeEbmlId(0xA3)
```

## encodeEbmlSize {#api-55f625217488e3b924eb}

源码：`src/stdlib/multimedia/video/ebml.el:129` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/video/ebml.el#L129)

将非负整数编码为最短的 EBML VINT Data Size 八位组序列。

```el-signature
export fn encodeEbmlSize(size: Number): Number[]
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)[]

### 示例：编码数据长度

```el
import { encodeEbmlSize } from "el:multimedia/video/ebml.el"
let bytes = encodeEbmlSize(12)
```

## encodeEbmlSizeFixed {#api-cbf887cb5e0ebd34dfd8}

源码：`src/stdlib/multimedia/video/ebml.el:152` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/video/ebml.el#L152)

将非负整数编码为指定字节宽度（1..8）的 EBML VINT Data Size。

```el-signature
export fn encodeEbmlSizeFixed(size: Number, width: Number): Number[]
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)[]

### 示例：编码三字节长度字段

```el
import { encodeEbmlSizeFixed } from "el:multimedia/video/ebml.el"
let bytes = encodeEbmlSizeFixed(12, 3)
```

## encodeEbmlUnknownSize {#api-b7c9e955eaa68c168f72}

源码：`src/stdlib/multimedia/video/ebml.el:169` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/video/ebml.el#L169)

生成指定字节宽度（1..8，默认 8）的 EBML 未知大小 VINT（全 1 数据位）。

```el-signature
export fn encodeEbmlUnknownSize(width: Number = 8): Number[]
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)[]

### 示例：编码未知长度标记

```el
import { encodeEbmlUnknownSize } from "el:multimedia/video/ebml.el"
let bytes = encodeEbmlUnknownSize(4)
```

## encodeEbmlUint {#api-ece997da50ca07185264}

源码：`src/stdlib/multimedia/video/ebml.el:184` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/video/ebml.el#L184)

将无符号整数编码为大端 EBML Unsigned Integer（1..8 字节）。

```el-signature
export fn encodeEbmlUint(value: Number): Number[]
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)[]

### 示例：编码无符号整数

```el
import { encodeEbmlUint } from "el:multimedia/video/ebml.el"
let bytes = encodeEbmlUint(42)
```

## encodeEbmlSint {#api-7f971deed0fe0f8c88aa}

源码：`src/stdlib/multimedia/video/ebml.el:205` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/video/ebml.el#L205)

将有符号整数编码为大端二补码 EBML Signed Integer（1..8 字节）。

```el-signature
export fn encodeEbmlSint(value: Number): Number[]
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)[]

### 示例：编码有符号整数

```el
import { encodeEbmlSint } from "el:multimedia/video/ebml.el"
let bytes = encodeEbmlSint(-7)
```

## encodeEbmlFloat64 {#api-fe05aac668707c193150}

源码：`src/stdlib/multimedia/video/ebml.el:228` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/video/ebml.el#L228)

将数值编码为大端 8 字节 IEEE 754 binary64 浮点。

```el-signature
export fn encodeEbmlFloat64(value: Number): Number[]
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)[]

### 示例：编码浮点数

```el
import { encodeEbmlFloat64 } from "el:multimedia/video/ebml.el"
let bytes = encodeEbmlFloat64(1.5)
```

## encodeEbmlText {#api-402e3eb3c7941b7a8540}

源码：`src/stdlib/multimedia/video/ebml.el:288` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/video/ebml.el#L288)

将文本编码为 UTF-8 八位组序列。

```el-signature
export fn encodeEbmlText(text: Text): Number[]
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)[]

### 示例：编码文本

```el
import { encodeEbmlText } from "el:multimedia/video/ebml.el"
let bytes = encodeEbmlText("EL")
```

## ebmlElement {#api-506c3ada453ef45f483e}

源码：`src/stdlib/multimedia/video/ebml.el:298` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/video/ebml.el#L298)

构造完整的 EBML 元素（Element ID + VINT Size + Payload）。

```el-signature
export fn ebmlElement(id: Number, payload: Number[]): Number[]
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)[]

### 示例：封装元素载荷

```el
import { ebmlElement } from "el:multimedia/video/ebml.el"
let bytes = ebmlElement(0xA3, @[1, 2])
```

## ebmlUintElement {#api-50d6edb11496ac3e353c}

源码：`src/stdlib/multimedia/video/ebml.el:315` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/video/ebml.el#L315)

构造无符号整数类型的 EBML 元素。

```el-signature
export fn ebmlUintElement(id: Number, value: Number): Number[]
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)[]

### 示例：封装元素载荷

```el
import { ebmlUintElement } from "el:multimedia/video/ebml.el"
let bytes = ebmlUintElement(0xD7, 1)
```

## ebmlTextElement {#api-101ab61fb31dcc1fa4ad}

源码：`src/stdlib/multimedia/video/ebml.el:325` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/video/ebml.el#L325)

构造 UTF-8 文本类型的 EBML 元素。

```el-signature
export fn ebmlTextElement(id: Number, text: Text): Number[]
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)[]

### 示例：封装元素载荷

```el
import { ebmlTextElement } from "el:multimedia/video/ebml.el"
let bytes = ebmlTextElement(0x86, "V_VP9")
```

## ebmlFloatElement {#api-7b58c94c7e46c6900521}

源码：`src/stdlib/multimedia/video/ebml.el:335` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/video/ebml.el#L335)

构造 64 位浮点类型的 EBML 元素。

```el-signature
export fn ebmlFloatElement(id: Number, value: Number): Number[]
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)[]

### 示例：封装元素载荷

```el
import { ebmlFloatElement } from "el:multimedia/video/ebml.el"
let bytes = ebmlFloatElement(0xB5, 48000)
```

## readEbmlVint {#api-3c2f7b94b893cf27d937}

源码：`src/stdlib/multimedia/video/ebml.el:347` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/video/ebml.el#L347)

从八位组序列读取 EBML VINT；maskMarker 为真时掩去前导长度标记位（用于 Data Size 和 TrackNumber）。

```el-signature
export fn readEbmlVint(borrow bytes: Buffer | BufferSlice | Number[], at: Number, limit: Number, maskMarker: Bool): EbmlVint
```

**返回类型**：[`EbmlVint`](ebml.md#api-911c673228070e358513)

### 示例：读取变长整数的数值

```el
import { readEbmlVint, encodeEbmlSize, EbmlVint } from "el:multimedia/video/ebml.el"
let bytes = encodeEbmlSize(12)
let parsed: EbmlVint = readEbmlVint(bytes, 0, Number(bytes.count), t)
let result = parsed.value
```

## readEbmlElement {#api-f4ebfab252b27077d745}

源码：`src/stdlib/multimedia/video/ebml.el:378` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/video/ebml.el#L378)

从给定偏移解析一个 EBML 元素头部（ID 与 VINT Data Size），并做严格边界检查。

```el-signature
export fn readEbmlElement(borrow bytes: Buffer | BufferSlice | Number[], at: Number, limit: Number): EbmlElement
```

**返回类型**：[`EbmlElement`](ebml.md#api-5a99e7aa110efb943b8a)

### 示例：读取元素标识

```el
import { readEbmlElement, ebmlUintElement, EbmlElement } from "el:multimedia/video/ebml.el"
let bytes = ebmlUintElement(0xD7, 1)
let parsed: EbmlElement = readEbmlElement(bytes, 0, Number(bytes.count))
let result = parsed.id
```

## readEbmlUint {#api-bd7f4f4b2730e238c991}

源码：`src/stdlib/multimedia/video/ebml.el:402` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/video/ebml.el#L402)

读取 0..8 字节大端无符号整数（0 字节按 EBML 规范返回 0）。

```el-signature
export fn readEbmlUint(borrow bytes: Buffer | BufferSlice | Number[], start: Number, end: Number): Number
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)

### 示例：读回无符号整数

```el
import { readEbmlUint, encodeEbmlUint } from "el:multimedia/video/ebml.el"
let bytes = encodeEbmlUint(42)
let value = readEbmlUint(bytes, 0, Number(bytes.count))
```

## readEbmlSint {#api-f3a9a495b15eb9ce9608}

源码：`src/stdlib/multimedia/video/ebml.el:421` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/video/ebml.el#L421)

读取 0..8 字节大端有符号整数（0 字节按 EBML 规范返回 0）。

```el-signature
export fn readEbmlSint(borrow bytes: Buffer | BufferSlice | Number[], start: Number, end: Number): Number
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)

### 示例：读回有符号整数

```el
import { readEbmlSint, encodeEbmlSint } from "el:multimedia/video/ebml.el"
let bytes = encodeEbmlSint(-7)
let value = readEbmlSint(bytes, 0, Number(bytes.count))
```

## readEbmlFloat {#api-69287e76bcca275e17ef}

源码：`src/stdlib/multimedia/video/ebml.el:457` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/video/ebml.el#L457)

读取 0、4 或 8 字节大端 IEEE 754 浮点（0 字节返回 0）。

```el-signature
export fn readEbmlFloat(borrow bytes: Buffer | BufferSlice | Number[], start: Number, end: Number): Number
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)

### 示例：读回浮点数

```el
import { readEbmlFloat, encodeEbmlFloat64 } from "el:multimedia/video/ebml.el"
let bytes = encodeEbmlFloat64(1.5)
let value = readEbmlFloat(bytes, 0, Number(bytes.count))
```

## readEbmlText {#api-0d57653d536ed7c271c1}

源码：`src/stdlib/multimedia/video/ebml.el:474` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/video/ebml.el#L474)

读取 UTF-8/ASCII 文本元素，自动去除尾部 NUL 填充字节。

```el-signature
export fn readEbmlText(borrow bytes: Buffer | BufferSlice | Number[], start: Number, end: Number): Text
```

**返回类型**：[`Text`](../../text/text.md#api-6116e54b075df026a90a)

### 示例：读回文本

```el
import { readEbmlText, encodeEbmlText } from "el:multimedia/video/ebml.el"
let bytes = encodeEbmlText("EL")
let value = readEbmlText(bytes, 0, Number(bytes.count))
```
