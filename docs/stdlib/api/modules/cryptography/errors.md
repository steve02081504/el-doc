# cryptography/errors.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/cryptography.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 密码学错误 {#api-14978e0dcdb7bd6c74fc}

源码：`src/stdlib/cryptography/errors.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/cryptography/errors.el#L1)

定义密码学操作失败的专用错误类型，与存储损坏、传输错误分离。

## CryptoOperation {#api-542539ec63f6fb9df324}

源码：`src/stdlib/cryptography/errors.el:15` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/cryptography/errors.el#L15)

标识密码学操作所属的功能域。

```el-signature
export enum CryptoOperation
```

### 示例：按功能域匹配密码学操作

```el
import { CryptoOperation } from "el:cryptography/errors.el"
let operation = CryptoOperation.Hash
console.stdout.writeLine(operation == CryptoOperation.Hash)
```

```text
t
```

## CryptoErrorKind {#api-f0b23bca3e7a3d4fb660}

源码：`src/stdlib/cryptography/errors.el:40` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/cryptography/errors.el#L40)

标识密码学失败的语义类别，便于调用方进行结构化分支处理。

```el-signature
export enum CryptoErrorKind
```

### 示例：区分密码学错误类别

```el
import { CryptoErrorKind } from "el:cryptography/errors.el"
let kind = CryptoErrorKind.AuthenticationFailed
console.stdout.writeLine(kind == CryptoErrorKind.AuthenticationFailed)
```

```text
t
```

## CryptoError {#api-fe65c0ecd4b51b3d670d}

源码：`src/stdlib/cryptography/errors.el:104` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/cryptography/errors.el#L104)

表示密码学校验、认证、密钥管理或随机源失败；错误说明由诊断键按需本地化渲染。

```el-signature
@assign(mode: "copy")
export class CryptoError extends Error
```

### 示例：捕获密码学错误并检查操作域与失败类别

```el
import { CryptoError, CryptoOperation, CryptoErrorKind } from "el:cryptography/errors.el"
let error = CryptoError(.Aead, "cryptoAuthenticationFailed", kind: .AuthenticationFailed)
let ok = error.operation == CryptoOperation.Aead & error.kind == CryptoErrorKind.AuthenticationFailed
```
