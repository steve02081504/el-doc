# tools/wiki/embedded.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/tools.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## Wiki 嵌入式 EOD 编解码 {#api-9e96c119e6a6b651004c}

源码：`src/stdlib/tools/wiki/embedded.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/tools/wiki/embedded.el#L1)

将校验后的 Wiki 对象按目标（或显式指定的）EOD 数位配置编码为定宽十六进制单元字面量并还原，
单元宽度随 `EodDigitProfile.unitBase` 推导，不假设目标为二进制八位组。

## encodeEmbeddedWiki {#api-4cd73e900d123e02d923}

源码：`src/stdlib/tools/wiki/embedded.el:80` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/tools/wiki/embedded.el#L80)

按指定或当前目标的 EOD 数位配置编码内嵌 Wiki。

```el-signature
export fn encodeEmbeddedWiki(wiki: Wiki, profile: EodDigitProfile = targetEodDigitProfile()): Text
```

**返回类型**：[`Text`](../../text/text.md#api-6116e54b075df026a90a)

### 示例：编码内嵌 Wiki 文本

```el
// @external wiki: Wiki
import { encodeEmbeddedWiki } from "el:tools/wiki/embedded.el"

let encoded = encodeEmbeddedWiki(wiki)
```

## decodeEmbeddedWiki {#api-ba985cf2b3f6af22a459}

源码：`src/stdlib/tools/wiki/embedded.el:93` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/tools/wiki/embedded.el#L93)

按指定或当前目标的 EOD 数位配置解码内嵌 Wiki。

```el-signature
export fn decodeEmbeddedWiki(content: Text, profile: EodDigitProfile = targetEodDigitProfile()): Wiki
```

**返回类型**：[`Wiki`](../../../types.md#api-40294d080e89d56436a9)

### 示例：解码内嵌 Wiki 文本

```el
// @external wiki: Wiki
import { decodeEmbeddedWiki, encodeEmbeddedWiki } from "el:tools/wiki/embedded.el"

let encoded = encodeEmbeddedWiki(wiki)
let decoded = decodeEmbeddedWiki(encoded)
```
