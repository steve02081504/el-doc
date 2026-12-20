# cryptography/hash.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/cryptography.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 基数原生密码学哈希 {#api-774d992d1fea04a4308a}

源码：`src/stdlib/cryptography/hash.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/cryptography/hash.el#L1)

`Hash<exponent: E>` 提供宽度为 `dit_radix() ^ E` 个 dit 的海绵（Sponge）哈希族：
- 二进制（R=2, E=8）：256-bit 摘要，底层用 32-bit 原生字 `Word5` + 硬件加法 + `dit.add.mod`（XOR）+ 旋转。
- 三进制（R=3, E=8）：6561-trit 摘要，底层用 243-trit 原生字 `Word5` + 原生加法 + `dit.add.mod`（逐 trit 模 3 加）+ 旋转。
- 同时支持显式传入 `radix` / `unitDits` 在任意宿主上运行对应进制的数学模型。

## Hash {#api-98f4e4ccf78448d089d8}

源码：`src/stdlib/cryptography/hash.el:75` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/cryptography/hash.el#L75)

基数原生海绵哈希类型工厂。默认 `exponent = 8`（二进制 256-bit，三进制 6561-trit）。

```el-signature
export @pure fn Hash(exponent: Number = 8, radix: Number | nil_t = nil, unitDits: Number | nil_t = nil): type
```

**返回类型**：[`type`](../../../../reference/language/types.md)

### 示例：计算文本的基数原生哈希摘要

```el
import { Hash } from "el:cryptography/hash.el"
let Hasher = Hash<exponent: 8>
let hasher = Hasher()
hasher.updateText("hello")
let hex = hasher.finishHex()
```
