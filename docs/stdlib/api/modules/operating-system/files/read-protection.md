# operating-system/files/read-protection.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/operating-system.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 文件读取保护 {#api-fffc011ce8679b333bed}

源码：`src/stdlib/operating-system/files/read-protection.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/operating-system/files/read-protection.el#L1)

选择格式读取策略，观察单次打开和关闭的保护状态。

## ReadProtection {#api-351e924d1734ee519315}

源码：`src/stdlib/operating-system/files/read-protection.el:16` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/operating-system/files/read-protection.el#L16)

选择按格式读取文件时是否请求防写保护。

```el-signature
export enum ReadProtection
```

**注意**：Default 直接读取字节。None 使用可用的读取器但不请求保护，Preferred 尽力取得保护。缺少相应读取器能力时，这两种模式都可退回字节读取。

**注意**：Required 要求读取器取得保护后才读取内容。可选读取仍允许文件缺失，取得保护失败会抛错。

### 示例：仅在取得保护后读取配置

```el
import { ReadProtection, readFileAs, formats } from "el:filesystem/"
let config = readFileAs(formats.JSON, "file:./config.json", ReadProtection.Required)
```

## ReadProtectionState {#api-5d30e09af7a96351e09a}

源码：`src/stdlib/operating-system/files/read-protection.el:29` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/operating-system/files/read-protection.el#L29)

记录打开读取器时的保护请求结果。Unsupported 表示不支持，Unavailable 表示支持但未取得，Acquired 表示打开时已取得。

```el-signature
export enum ReadProtectionState
```

### 示例：检查打开时是否取得保护

```el
// @external reader: FileReader
let acquired = reader.readProtection.state == ReadProtectionState.Acquired
```

## ReadProtectionKind {#api-6e07a8fad5a655c09173}

源码：`src/stdlib/operating-system/files/read-protection.el:36` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/operating-system/files/read-protection.el#L36)

区分无保护、需要写入方配合的保护和通过共享模式拒绝写入的保护。

```el-signature
export enum ReadProtectionKind
```

### 示例：判断是否使用协作式保护

```el
// @external reader: FileReader
let cooperative = reader.readProtection.kind == ReadProtectionKind.Cooperative
```

## ReadProtectionRelease {#api-80dd3aaf6cc0faafedf2}

源码：`src/stdlib/operating-system/files/read-protection.el:43` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/operating-system/files/read-protection.el#L43)

记录保护的持有与释放状态。关闭结果不明确时保留 Uncertain，不能据此认定已释放。

```el-signature
export enum ReadProtectionRelease
```

### 示例：检查释放是否已确认

```el
// @external protection: FileReadProtection
let released = protection.releaseState == ReadProtectionRelease.Released
```

## FileReadProtection {#api-1a62934cbb6440164d1c}

源码：`src/stdlib/operating-system/files/read-protection.el:55` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/operating-system/files/read-protection.el#L55)

观察一次打开的保护结果。state 记录取得结果，releaseState 跟踪后续释放，关闭后两者可以分别为 Acquired 和 Released。

```el-signature
export @assign(mode: "shared")
@defaults(options: @{text: disableDefault(EolCodec), binary: disableDefault(EodCodec)})
class FileReadProtection
```

**注意**：读取器负责释放保护。保留这份共享记录不会延长保护，也不会保存文件内容快照。

### 示例：在关闭后检查释放状态

```el
import { FileReadProtection, ReadProtectionRelease, openFileReader } from "el:filesystem/low-level.el"
let reader = openFileReader("file:./data.bin", .Preferred)
let protection: FileReadProtection = reader.readProtection
reader.close()
console.stdout.writeLine(protection.releaseState == ReadProtectionRelease.Released)
```
