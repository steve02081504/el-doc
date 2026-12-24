# tools/wiki/digest.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/tools.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## Wiki 基数原生内容摘要 {#api-e0bc565391589276c86b}

源码：`src/stdlib/tools/wiki/digest.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/tools/wiki/digest.el#L1)

使用标准库基数原生 `DefaultHash` 计算 Wiki 文本与原始存储单元的十六进制摘要，
不假设目标机器为二进制或固定使用 SHA-256。

## wikiDigestText {#api-ff9a9f0e060d22ec222b}

源码：`src/stdlib/tools/wiki/digest.el:17` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/tools/wiki/digest.el#L17)

计算文本的基数原生十六进制摘要。

```el-signature
export fn wikiDigestText(text: Text): Text
```

**返回类型**：[`Text`](../../text/text.md#api-6116e54b075df026a90a)

### 示例：计算文本摘要

```el
import { wikiDigestText } from "el:tools/wiki/digest.el"

let digest = wikiDigestText("hello wiki")
```

## wikiDigestUnits {#api-245b57facd95e132d214}

源码：`src/stdlib/tools/wiki/digest.el:30` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/tools/wiki/digest.el#L30)

计算原始存储单元序列或缓冲区的基数原生十六进制摘要。

```el-signature
export fn wikiDigestUnits(units: Buffer | BufferSlice | Number[]): Text
```

**返回类型**：[`Text`](../../text/text.md#api-6116e54b075df026a90a)

### 示例：计算原始存储单元摘要

```el
import { wikiDigestUnits } from "el:tools/wiki/digest.el"

let digest = wikiDigestUnits(@[1, 2, 3])
```

## wikiDigestHexLength {#api-ad98decdaf0fb38d94ba}

源码：`src/stdlib/tools/wiki/digest.el:49` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/tools/wiki/digest.el#L49)

返回当前目标上 `wikiDigestText` / `wikiDigestUnits` 产生的十六进制摘要长度。

```el-signature
export fn wikiDigestHexLength(): Natural
```

**返回类型**：[`Natural`](../../number/integer-types.md#api-463502a3ebd53d95a880)

### 示例：查询摘要十六进制长度

```el
import { wikiDigestHexLength } from "el:tools/wiki/digest.el"

let length = wikiDigestHexLength()
```
