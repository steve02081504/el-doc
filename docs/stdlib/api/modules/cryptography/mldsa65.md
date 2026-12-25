# cryptography/mldsa65.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/cryptography.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## ML-DSA-65 签名 {#api-d6d331d758e74501216e}

源码：`src/stdlib/cryptography/mldsa65.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/cryptography/mldsa65.el#L1)

纯 ML-DSA-65，签名者和验签方使用空上下文；不自带协议域分离。

## mldsa65Available {#api-6102c0228e7ffa8ee783}

源码：`src/stdlib/cryptography/mldsa65.el:26` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/cryptography/mldsa65.el#L26)

运行环境是否提供 ML-DSA-65；缺少实现不会回退到别的签名算法。

```el-signature
export fn mldsa65Available(): Bool
```

**返回类型**：[`Bool`](../language/values.md#api-3f0af31783849ef30c6e)

### 示例：在请求签名前检查宿主是否提供 ML-DSA-65

```el
import { mldsa65Available } from "el:cryptography/mldsa65.el"
if (!mldsa65Available()) console.stdout.writeLine("ML-DSA-65 不可用")
```

## Mldsa65SigningKey {#api-72ab4aad9e9bdcfbeb69}

源码：`src/stdlib/cryptography/mldsa65.el:40` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/cryptography/mldsa65.el#L40)

从 32 个八位组的私钥种子恢复签名密钥。publicKey 返回 1952 个八位组，sign 返回 3309 个八位组。

```el-signature
@assign(mode: "shared")
export class Mldsa65SigningKey
```

### 示例：对字节消息签名

```el
import { Mldsa65SigningKey, mldsa65Verify, randomUnits, zeroize } from "el:cryptography/"
import { Buffer } from "el:streams/buffer.el"
let seed = randomUnits(32)
let key: Mldsa65SigningKey
try { key = Mldsa65SigningKey(seed) }
finally { zeroize(seed) }
try { assert(mldsa65Verify(key.publicKey(), Buffer.from(@[7]), key.sign(Buffer.from(@[7])))) }
finally { key.close() }
```

## mldsa65Verify {#api-942e900893f2c6e51bd5}

源码：`src/stdlib/cryptography/mldsa65.el:57` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/cryptography/mldsa65.el#L57)

以纯 ML-DSA-65 核对原始消息，长度不合法或签名不匹配返回假；本机不支持时抛出 CryptoError。

```el-signature
export fn mldsa65Verify(publicKey: Buffer | BufferSlice, message: Buffer | BufferSlice, signature: Buffer | BufferSlice): Bool
```

**返回类型**：[`Bool`](../language/values.md#api-3f0af31783849ef30c6e)

### 示例：拒绝被截断的公钥和签名

```el
import { mldsa65Verify } from "el:cryptography/mldsa65.el"
import { Buffer } from "el:streams/buffer.el"
console.stdout.writeLine(mldsa65Verify(Buffer.from(@[1, 2]), Buffer.from(@[7]), Buffer.from(@[3])))
```
