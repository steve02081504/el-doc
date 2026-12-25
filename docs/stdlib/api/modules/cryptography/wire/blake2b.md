# cryptography/wire/blake2b.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/cryptography.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## BLAKE2b {#api-37b278a8eb42b03e3dd0}

源码：`src/stdlib/cryptography/wire/blake2b.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/cryptography/wire/blake2b.el#L1)

提供 RFC 7693 BLAKE2b 可变长（可选带密钥）流式与一次性摘要。
二进制 64 位目标走定宽字路径，其余目标自动回落到精确整数运算。

## blake2b {#api-b12313032466e1bcacda}

源码：`src/stdlib/cryptography/wire/blake2b.el:294` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/cryptography/wire/blake2b.el#L294)

计算输入缓冲区的 BLAKE2b 摘要，支持 1 到 64 字节摘要长度与可选密钥。

```el-signature
export fn blake2b(message: Buffer | BufferSlice, digestLength: Number = maximumBlake2bDigestBytes, key: Buffer | BufferSlice | nil_t = nil): Buffer
```

**返回类型**：[`Buffer`](../../streams/buffer.md#api-80af2b4a017fc9c8d506)

**参数**：message 输入缓冲区，每个单元必须是 0 到 255 的整数。

**参数**：digestLength 输出摘要字节数，范围为 1 到 64，默认 64。

**参数**：key 可选密钥缓冲区，长度范围为 0 到 64，默认无密钥。

**返回值**：指定长度的 BLAKE2b 摘要缓冲区。

**失败与异常**：摘要长度、密钥或输入字节无效，或消息超过 128 位字节计数器时抛出 CryptoError。

### 示例：计算 32 字节 BLAKE2b 摘要

```el
import { blake2b } from "el:cryptography/wire/blake2b.el"
import { Buffer } from "el:streams/buffer.el"
let digest = blake2b(Buffer.from(@[97, 98, 99]), 32)
```

## blake2bHex {#api-82d41e7f2101fc400b0a}

源码：`src/stdlib/cryptography/wire/blake2b.el:307` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/cryptography/wire/blake2b.el#L307)

计算输入缓冲区的 BLAKE2b 摘要并编码为小写十六进制文本。

```el-signature
export fn blake2bHex(message: Buffer | BufferSlice, digestLength: Number = maximumBlake2bDigestBytes, key: Buffer | BufferSlice | nil_t = nil): Text
```

**返回类型**：[`Text`](../../text/text.md#api-6116e54b075df026a90a)

### 示例：计算十六进制 BLAKE2b 摘要

```el
import { blake2bHex } from "el:cryptography/wire/blake2b.el"
import { Buffer } from "el:streams/buffer.el"
let hex = blake2bHex(Buffer.from(@[97, 98, 99]), 32)
```
