# cryptography/mac.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/cryptography.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 基数原生认证加密、MAC、KDF 与常量时间原语 {#api-9b0c779b24085d0816a6}

源码：`src/stdlib/cryptography/mac.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/cryptography/mac.el#L1)

提供完全跟随目标基数与 `Buffer` 的 `Hmac`、`Hkdf`、`Aead`、`constantTimeEqual`、`zeroize`、`randomUnits` 与 `randomHex`。

## constantTimeEqual {#api-3b8b03c1abcce7510d4e}

源码：`src/stdlib/cryptography/mac.el:30` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/cryptography/mac.el#L30)

在恒定时间内比较两个 `Buffer` / `BufferSlice`，使用 EIR `dit.sub.mod` / `dit.max`，不假设 8-bit。

```el-signature
export fn constantTimeEqual(left: Buffer | BufferSlice, right: Buffer | BufferSlice): Bool
```

**返回类型**：[`Bool`](../language/values.md#api-3f0af31783849ef30c6e)

### 示例：常量时间比较两个缓冲区

```el
import { constantTimeEqual } from "el:cryptography/mac.el"
import { Buffer } from "el:streams/buffer.el"
let equal = constantTimeEqual(Buffer.from(@[1, 2, 3]), Buffer.from(@[1, 2, 3]))
```

## zeroize {#api-1eddf13bb108446ac850}

源码：`src/stdlib/cryptography/mac.el:48` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/cryptography/mac.el#L48)

原地清零 `Buffer` 的所有目标存储单元。

```el-signature
export fn zeroize(buffer: Buffer)
```

### 示例：清零敏感缓冲区

```el
import { zeroize } from "el:cryptography/mac.el"
import { Buffer } from "el:streams/buffer.el"
let secret = Buffer.from(@[1, 2, 3, 4])
zeroize(secret)
```

## randomUnits {#api-0682d90c75043476b5a8}

源码：`src/stdlib/cryptography/mac.el:61` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/cryptography/mac.el#L61)

从操作系统密码学熵源生成指定数量的目标存储单元（Dyte）`Buffer`。

```el-signature
export fn randomUnits(count: Number): Buffer
```

**返回类型**：[`Buffer`](../streams/buffer.md#api-80af2b4a017fc9c8d506)

### 示例：生成随机存储单元

```el
import { randomUnits } from "el:cryptography/mac.el"
let nonce = randomUnits(16)
```

## randomHex {#api-cab181987de50bae85bf}

源码：`src/stdlib/cryptography/mac.el:90` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/cryptography/mac.el#L90)

从操作系统密码学熵源生成指定数量的目标存储单元并编码为小写十六进制文本。

```el-signature
export fn randomHex(count: Number): Text
```

**返回类型**：[`Text`](../text/text.md#api-6116e54b075df026a90a)

### 示例：生成随机令牌文本

```el
import { randomHex } from "el:cryptography/mac.el"
let token = randomHex(16)
```

## Hmac {#api-cc7671deab309340aaa9}

源码：`src/stdlib/cryptography/mac.el:107` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/cryptography/mac.el#L107)

泛型基数原生 HMAC，默认绑定 `Hash<exponent: 8>`；传入外部哈希内核（如 `Sha256`、`Sha1`）时在二进制目标上严格符合 RFC 2104。

```el-signature
export @pure fn Hmac<hashType: type = DefaultHash>: type
```

**返回类型**：[`type`](../../../../reference/language/types.md)

### 示例：计算并验证消息认证码

```el
import { Hmac } from "el:cryptography/mac.el"
import { Buffer } from "el:streams/buffer.el"
let Mac = Hmac<>
let key = Buffer.from(@[1, 2, 3, 4])
let msg = Buffer.from(@[5, 6, 7, 8])
let tag = Mac.mac(key, msg)
let ok = Mac.verify(key, msg, tag)
```

## Hkdf {#api-5ad659e3174f4bffbf15}

源码：`src/stdlib/cryptography/mac.el:207` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/cryptography/mac.el#L207)

泛型基数原生 HKDF，默认绑定 `Hash<exponent: 8>`；传入 `Sha256` 时在二进制目标上严格符合 RFC 5869。

```el-signature
export @pure fn Hkdf<hashType: type = DefaultHash>: type
```

**返回类型**：[`type`](../../../../reference/language/types.md)

### 示例：派生密钥材料

```el
import { Hkdf } from "el:cryptography/mac.el"
import { Buffer } from "el:streams/buffer.el"
let Kdf = Hkdf<>
let derived = Kdf.derive(Buffer.from(@[1, 2]), Buffer.from(@[3, 4]), Buffer.from(@[5]), 16)
```

## Aead {#api-9c5cf4f81da568f0bba5}

源码：`src/stdlib/cryptography/mac.el:285` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/cryptography/mac.el#L285)

基数原生认证加密（从主密钥域分离出独立加密子密钥与认证子密钥，密钥与标签宽度随 `R^exponent` 缩放）。

```el-signature
export @pure fn Aead<exponent: Number = 8>: type
```

**返回类型**：[`type`](../../../../reference/language/types.md)

### 示例：加密并验证解密消息

```el
import { Aead } from "el:cryptography/mac.el"
import { Buffer } from "el:streams/buffer.el"
let Cipher = Aead<exponent: 8>
let key = Buffer.zeros(Cipher.keyUnitsCount())
let nonce = Buffer.from(@[1, 2, 3, 4])
let sealed = Cipher.seal(key, nonce, Buffer.from(@[9, 8, 7]))
let plain = Cipher.open(key, nonce, sealed)
```
