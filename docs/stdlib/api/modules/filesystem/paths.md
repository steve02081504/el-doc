# filesystem/paths.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/filesystem.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 逻辑路径操作 {#api-4b24c0741cb85cb57be4}

源码：`src/stdlib/filesystem/paths.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/filesystem/paths.el#L1)

在当前文件系统上下文中解析、查询和导航地址。

## resolvePath {#api-eec121378d761cf02bbc}

源码：`src/stdlib/filesystem/paths.el:17` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/filesystem/paths.el#L17)

将路径或 provider 引用解析为当前文件系统上下文中的逻辑位置。

```el-signature
export fn resolvePath(reference): Location
```

**返回类型**：[`Location`](../../types.md#api-547a9b261b17d994f444)

**参数**：reference 相对路径、绝对 file 引用或已注册 provider 的引用。

**返回值**：带有 provider 身份的 Location。

**失败与异常**：引用无法由当前上下文解析时抛出异常。

### 示例：解析配置文件位置

```el
import { resolvePath } from "el:filesystem/paths.el"
let config = resolvePath("file:./config.json")
```

## currentDirectory {#api-797dae5478733488cda5}

源码：`src/stdlib/filesystem/paths.el:27` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/filesystem/paths.el#L27)

返回当前逻辑文件系统上下文的位置。

```el-signature
export fn currentDirectory(): Location
```

**返回类型**：[`Location`](../../types.md#api-547a9b261b17d994f444)

**返回值**：当前工作目录的 Location。

### 示例：显示逻辑工作目录

```el
import { currentDirectory } from "el:filesystem/paths.el"
console.stdout.writeLine(currentDirectory().identifier)
```

## resolveFrom {#api-bcc49ab1012fe3de799a}

源码：`src/stdlib/filesystem/paths.el:38` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/filesystem/paths.el#L38)

先解析基准位置，再以该位置为上下文解析另一个引用。

```el-signature
export fn resolveFrom(base, reference): Location
```

**返回类型**：[`Location`](../../types.md#api-547a9b261b17d994f444)

**参数**：base 基准路径或位置。

**参数**：reference 相对于基准位置的引用。

**返回值**：解析后的 Location。

### 示例：从配置目录解析资源

```el
import { resolveFrom } from "el:filesystem/paths.el"
let resource = resolveFrom("file:./config", "assets/logo.png")
```

## fileName {#api-60932430a4bbf819b2f2}

源码：`src/stdlib/filesystem/paths.el:51` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/filesystem/paths.el#L51)

返回给定位置的末级名称。

```el-signature
export fn fileName(reference): Text
```

**返回类型**：[`Text`](../text/text.md#api-6116e54b075df026a90a)

**参数**：reference 路径或位置引用。

**返回值**：文件或目录名称。

### 示例：读取文件名

```el
import { fileName } from "el:filesystem/paths.el"
console.stdout.writeLine(fileName("file:./config.json"))
```

## directoryNames {#api-430c65115bc890b60d9a}

源码：`src/stdlib/filesystem/paths.el:63` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/filesystem/paths.el#L63)

列出逻辑目录中的名称。

```el-signature
export fn directoryNames(reference): Text[]
```

**返回类型**：[`Text`](../text/text.md#api-6116e54b075df026a90a)[]

**参数**：reference 目录路径或位置引用。

**返回值**：目录项名称数组。

**失败与异常**：位置不是可列举目录或 provider 不支持列举时抛出异常。

### 示例：列出目录

```el
import { directoryNames } from "el:filesystem/paths.el"
for (let name in directoryNames("file:./config")) console.stdout.writeLine(name)
```

## isDirectory {#api-6a013b01284325ed3fda}

源码：`src/stdlib/filesystem/paths.el:74` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/filesystem/paths.el#L74)

判断逻辑位置是否为目录。

```el-signature
export fn isDirectory(reference): Bool
```

**返回类型**：[`Bool`](../language/values.md#api-3f0af31783849ef30c6e)

**参数**：reference 路径或位置引用。

**返回值**：位置为目录时为真。

### 示例：检查父路径

```el
import { isDirectory, resolvePath } from "el:filesystem/paths.el"
console.stdout.writeLine(isDirectory(resolvePath("file:./config.json").parent))
```

## makeDirectories {#api-7c68c78f86e1f04f66a7}

源码：`src/stdlib/filesystem/paths.el:84` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/filesystem/paths.el#L84)

创建指定目录及其尚不存在的父目录。

```el-signature
export fn makeDirectories(reference): nil_t
```

**返回类型**：[`nil_t`](../language/values.md#api-86357ad50ef0535f6333)

**参数**：reference 目标目录路径或位置引用。

**失败与异常**：provider 不支持创建目录或操作失败时抛出异常。

### 示例：创建输出目录

```el
import { makeDirectories } from "el:filesystem/paths.el"
makeDirectories("file:./output/reports")
```
