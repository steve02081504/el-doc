# documents/package.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/documents.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## Office 文档包 {#api-e8e525f24ff71ac11a24}

源码：`src/stdlib/documents/package.el:2` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/documents/package.el#L2)

读取、编辑和重新封装文档包部件。

## decodeOfficeDigitRecord {#api-180d0837a3adbd640394}

源码：`src/stdlib/documents/package.el:261` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/documents/package.el#L261)

读取使用目标或指定基数的 Office 包。

```el-signature
export fn decodeOfficeDigitRecord(data: Buffer | BufferSlice | Number[], radix: Number | nil_t = nil): OfficePackage
```

**返回类型**：[`OfficePackage`](../../types.md#api-7fca6822013b6b181832)

### 示例：读取 EL 写出的办公室文档

```el
import { decodeOfficeDigitRecord } from "el:documents/"
import { resolvePath } from "el:filesystem/paths.el"
import { readBytes } from "el:filesystem/low-level.el"
let package = decodeOfficeDigitRecord(readBytes(resolvePath("notes.record")))
```

## decodeOffice {#api-883cff65608e857e1b28}

源码：`src/stdlib/documents/package.el:273` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/documents/package.el#L273)

显式读取按固定 PK ZIP 协议编码的 OOXML 或 OpenDocument 包。

```el-signature
export fn decodeOffice(data: Buffer | BufferSlice | Number[]): OfficePackage
```

**返回类型**：[`OfficePackage`](../../types.md#api-7fca6822013b6b181832)

### 示例：读取固定协议的文档包

```el
import { decodeOffice } from "el:documents/"
import { resolvePath } from "el:filesystem/paths.el"
import { readBytes } from "el:filesystem/low-level.el"
let package = decodeOffice(readBytes(resolvePath("notes.docx")))
```
