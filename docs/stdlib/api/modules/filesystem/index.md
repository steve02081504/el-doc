# filesystem/index.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/filesystem.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 文件系统 {#api-8338b2740fc177d87b85}

源码：`src/stdlib/filesystem/index.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/filesystem/index.el#L1)

按逻辑地址读写文件和发布内容。

## readFileAs {#api-cff0ea6ed476cb036085}

源码：`src/stdlib/filesystem/index.el:43` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/filesystem/index.el#L43)

读取文件字节并使用指定格式解码。

```el-signature
export fn readFileAs(format, reference, protection: ReadProtection = ReadProtection.Default, maximumSize: FileSize | nil_t = nil)
```

**参数**：format 提供 decode 方法的格式对象。

**参数**：reference 文件或 provider 位置引用。

**参数**：protection 默认按字节读取，.None 不请求保护，.Preferred 尽力防写，.Required 要求取得防写保护。

**参数**：maximumSize 可选的最大读取字节数，与格式自身的限制同时生效。

**返回值**：格式解码得到的值。

**失败与异常**：文件读取失败、超出字节限制或格式解码失败时抛出异常。

### 示例：读取 JSON 文件

```el
import { readFileAs } from "el:filesystem/"
import { formats } from "el:formats/"
let config = readFileAs(formats.JSON, "file:./config.json")
```

### 示例：在指定字节上限内读取 UTF-8 文本

```el
import { readFileAs } from "el:filesystem/"
import { formats } from "el:formats/"
let notes = readFileAs(formats.Text, "file:./notes.txt", maximumSize: 32kd)
```

## readOptionalFileAs {#api-1e9c0261ade2b51546c3}

源码：`src/stdlib/filesystem/index.el:61` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/filesystem/index.el#L61)

读取文件并使用指定格式解码。目标缺失时跳过解码并执行 onMissing，空文件照常解码。

```el-signature
export fn readOptionalFileAs(format, reference, protection: ReadProtection = ReadProtection.Default, maximumSize: FileSize | nil_t = nil, onMissing = () => nil)
```

**参数**：format 提供 inputSizeLimit 和 decode 方法的格式对象。

**参数**：reference 文件或 provider 位置引用。

**参数**：protection 默认按字节读取，.None 不请求保护，.Preferred 尽力防写，.Required 要求取得防写保护。

**参数**：maximumSize 可选的最大读取字节数，与格式自身的限制同时生效。

**参数**：onMissing 仅在取得目标时确认缺失才调用一次，默认返回 nil。

**返回值**：解码结果或缺失回调的结果，成功解码的 nil 不会触发回调。

**失败与异常**：位置解析、能力、访问、读取、格式、取消和关闭失败均会传播。

### 示例：尝试读取 JSON 配置

```el
import { readOptionalFileAs } from "el:filesystem/"
import { formats } from "el:formats/"
let config = readOptionalFileAs(formats.JSON, "file:./config.json")
```

## writeFileAs {#api-5ea2e001353e67ba555f}

源码：`src/stdlib/filesystem/index.el:77` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/filesystem/index.el#L77)

使用指定格式编码完整内容。provider 能安全比较时，只写变化的区间，必要时调整文件长度。

```el-signature
export fn writeFileAs(format, reference, value): Number
```

**返回类型**：[`Number`](../number/number.md#api-3cc24d3ef702e8652fb4)

**参数**：format 提供 encode 方法的格式对象。

**参数**：reference 目标文件或 provider 位置引用。

**参数**：value 要编码的值。

**返回值**：写入的原生地址单元数。

**失败与异常**：文件写入失败，或格式不提供编码器时抛出异常。

### 示例：写入纯文本文件

```el
import { writeFileAs } from "el:filesystem/"
import { formats } from "el:formats/"
writeFileAs(formats.Text, "file:./copy.txt", "already text")
```

## exists {#api-d5557a390b8cdcda4bc0}

源码：`src/stdlib/filesystem/index.el:94` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/filesystem/index.el#L94)

查询逻辑位置当前是否存在。与同一路径的单条 writeFileAs 搭配时，条件由只打开已有文件的结果决定。

```el-signature
@optimize(using: optimizeFileExists, contextual: t, data: @{ writer: writeFileAs, discard: discard, apply: writeFileIfExisting })
export fn exists(reference): Bool
```

**返回类型**：[`Bool`](../language/values.md#api-3f0af31783849ef30c6e)

**参数**：reference 文件或 provider 位置引用。

**返回值**：位置存在时为真。

**失败与异常**：位置解析、能力查询或原生检查失败时抛出异常。

### 示例：仅写入已存在的文件

```el
import { exists, writeFileAs } from "el:filesystem/"
import { formats } from "el:formats/"
let path = "file:./settings.txt"
if (exists(path)) { discard(writeFileAs(formats.Text, path, "updated")) }
```

## removeFile {#api-9fe2fe3278290a7205a1}

源码：`src/stdlib/filesystem/index.el:106` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/filesystem/index.el#L106)

删除指定文件。

```el-signature
export fn removeFile(reference, missingOk: Bool = f): nil_t
```

**返回类型**：[`nil_t`](../language/values.md#api-86357ad50ef0535f6333)

**参数**：reference 文件路径或位置引用。

**参数**：missingOk 仅在 provider 能区分缺失时，允许目标已经不存在。

**失败与异常**：目标不能删除或 provider 操作失败时抛出异常。

### 示例：删除临时文件

```el
import { removeFile } from "el:filesystem/"
removeFile("file:./temporary.txt")
```

## replaceFile {#api-801d5c08c7f9a46b97dd}

源码：`src/stdlib/filesystem/index.el:116` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/filesystem/index.el#L116)

将源文件原子替换到目标位置。

```el-signature
export fn replaceFile(source, target): nil_t
```

**返回类型**：[`nil_t`](../language/values.md#api-86357ad50ef0535f6333)

**参数**：source 已存在的源文件路径。

**参数**：target 替换目标路径。

**失败与异常**：provider 不支持替换或替换失败时抛出异常。

### 示例：发布生成文件

```el
import { replaceFile } from "el:filesystem/"
replaceFile("file:./report.tmp", "file:./report.txt")
```

## copyFile {#api-3600e50270be961b4bb9}

源码：`src/stdlib/filesystem/index.el:132` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/filesystem/index.el#L132)

将源文件内容复制到目标位置。同一 provider 支持 `copy-file` 时可分块复制。

```el-signature
export @discardable fn copyFile(source, target): Number
```

**返回类型**：[`Number`](../number/number.md#api-3cc24d3ef702e8652fb4)

**参数**：source 源文件路径。

**参数**：target 目标文件路径。

**返回值**：复制的字节数。

**失败与异常**：读取源或写入目标失败时抛出异常。

### 示例：复制文本文件

```el
import { copyFile } from "el:filesystem/"
let copied = copyFile("file:./source.txt", "file:./copy.txt")
console.stdout.writeLine(copied)
```

## publishFileAs {#api-9ade59f34a4d7ffcf8cd}

源码：`src/stdlib/filesystem/index.el:178` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/filesystem/index.el#L178)

编码并完整写入暂存文件，关闭成功后原子替换目标。

```el-signature
export fn publishFileAs(format, path, value, temporary = nil): Number
```

**返回类型**：[`Number`](../number/number.md#api-3cc24d3ef702e8652fb4)

**参数**：format 提供 encode 的文件格式。

**参数**：path 目标位置。

**参数**：value 要编码的值。

**参数**：temporary 可选的 .tmp 首选位置。省略时在目标旁使用完整目标文件名加随机段和 .tmp，例如 report.txt.<随机串>.tmp。指定名称发生碰撞时也在 .tmp 前添加随机段。

**返回值**：发布的字节数。

**失败与异常**：编码、暂存、关闭或替换失败时抛出异常。

### 示例：自动选择暂存文件并发布文本

```el
import { publishFileAs } from "el:filesystem/"
import { formats } from "el:formats/"
publishFileAs(formats.Text, "file:./report.txt", "hello")
```
