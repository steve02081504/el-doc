# cryptography/errors.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/cryptography.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 密码学错误 {#api-14978e0dcdb7bd6c74fc}

源码：`src/stdlib/cryptography/errors.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/cryptography/errors.el#L1)

定义密码学操作失败的专用错误类型，与存储损坏、传输错误分离。

## CryptoError {#api-fe65c0ecd4b51b3d670d}

源码：`src/stdlib/cryptography/errors.el:15` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/cryptography/errors.el#L15)

表示密码学校验、认证、密钥管理或随机源失败；错误说明由诊断键按需本地化渲染。

```el-signature
@assign(mode: "copy")
export class CryptoError extends Error
```

### 示例：捕获密码学错误并检查诊断键

```el
import { CryptoError } from "el:cryptography/errors.el"
let error = CryptoError("aead", "cryptoAuthenticationFailed")
let key = error.diagnosticKey
```
