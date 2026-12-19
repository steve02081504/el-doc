# cryptography/blake2b.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/cryptography.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## BLAKE2b {#api-c83eb88ce350f2011af3}

源码：`src/stdlib/cryptography/blake2b.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/cryptography/blake2b.el#L1)

提供 RFC 7693 BLAKE2b 可变长（可选带密钥）流式与一次性摘要。
二进制 64 位目标走定宽字路径，其余目标自动回落到精确整数运算。

## blake2b {#api-6518485a1567e33bea2d}

源码：`src/stdlib/cryptography/blake2b.el:284` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/cryptography/blake2b.el#L284)

计算输入字节数组的 BLAKE2b 摘要，支持 1 到 64 字节摘要长度与可选密钥。

```el-signature
export fn blake2b(input: Number[], length: Number = maximum_blake2b_digest_bytes, key: Number[] = @[]): Number[]
```

**返回类型**：[`Number`](../number/number.md#api-3cc24d3ef702e8652fb4)[]

**参数**：input 输入字节数组，每个元素必须是 0 到 255 的整数。

**参数**：length 输出摘要字节数，范围为 1 到 64，默认 64。

**参数**：key 可选密钥字节数组，长度范围为 0 到 64，默认无密钥。

**返回值**：指定长度的 BLAKE2b 摘要字节数组。

**失败与异常**：摘要长度、密钥或输入字节无效，或消息超过 128 位字节计数器时抛出 CryptoError。

### 示例：计算 32 字节 BLAKE2b 摘要

```el
import { blake2b } from "el:cryptography/blake2b.el"
let digest = blake2b(@[97, 98, 99], 32)
```

## blake2b_hex {#api-2569a7060ed991c4297a}

源码：`src/stdlib/cryptography/blake2b.el:297` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/cryptography/blake2b.el#L297)

计算输入字节数组的 BLAKE2b 摘要并编码为小写十六进制文本。

```el-signature
export fn blake2b_hex(input: Number[], length: Number = maximum_blake2b_digest_bytes, key: Number[] = @[]): Text
```

**返回类型**：[`Text`](../text/text.md#api-6116e54b075df026a90a)

### 示例：计算十六进制 BLAKE2b 摘要

```el
import { blake2b_hex } from "el:cryptography/blake2b.el"
let hex = blake2b_hex(@[97, 98, 99], 32)
```
