# filesystem/reader.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/filesystem.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 成员总览

- [FileReader.position](#api-340aedfb9eaf3818fb08)
- [FileReader.remainingBytesHint](#api-0a090d0d54068f4b8136)
- [FileReader.read](#api-de5485f845b68f2bcf8a)
- [FileReader.close](#api-226f1d4ed93e75e92625)

## 文件读取器 {#api-6e76e3b3e1ee0eb46bc7}

源码：`src/stdlib/filesystem/reader.el:20` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/filesystem/reader.el#L20)

提供顺序及可选随机访问的逻辑位置读取器。

## FileReader {#api-3152ff28a38c0533af33}

源码：`src/stdlib/filesystem/reader.el:107` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/filesystem/reader.el#L107)

共享一个底层来源、顺序位置与关闭状态的文件读取器。可使用的位置读取能力由来源决定。

```el-signature
export @assign(mode: "shared")
@defaults(options: @{text: disableDefault(EolCodec), binary: disableDefault(EodCodec)})
class FileReader
```

### 示例：打开文件并读取一小段

```el
import { FileReader, openFileReader } from "el:filesystem/low-level.el"
let file: FileReader = openFileReader("file:./data.bin")
try { let prefix = file.read(FileSize.fromAddressUnits(16)) }
finally { file.close() }
```

## FileReader.position {#api-340aedfb9eaf3818fb08}

源码：`src/stdlib/filesystem/reader.el:143` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/filesystem/reader.el#L143)

从打开位置开始，顺序读取已经交付的字节数。定位读取、EOF 与底层预取都不推进它。

```el-signature
get position(): Number
```

**返回类型**：[`Number`](../number/number.md#api-3cc24d3ef702e8652fb4)

### 示例：读取文件头后保存下一字节偏移

```el
let reader = openFileReader("file:./data.bin")
let header = reader.read(FileSize.fromAddressUnits(16))
let offset = reader.position
reader.close()
```

## FileReader.remainingBytesHint {#api-0a090d0d54068f4b8136}

源码：`src/stdlib/filesystem/reader.el:156` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/filesystem/reader.el#L156)

下一次顺序读取起尚可交付的目标可寻址单元数，单位与 position 一致。
不执行 I/O；读取中、源未声明长度或失败时返回 nil；定位读取不改变该提示。

```el-signature
fn remainingBytesHint(): RemainingCountHint | nil_t
```

**返回类型**：[`RemainingCountHint`](../collections/sequences/remaining-count.md#api-c44d294d4afb4c41d7c7) | [`nil_t`](../language/values.md#api-86357ad50ef0535f6333)

### 示例：读取本地文件之前查看可用的字节提示

```el
import { FileReader, openFileReader } from "el:filesystem/low-level.el"
let reader: FileReader = openFileReader("file:./logo.png")
try {
	let hint = reader.remainingBytesHint()
	if (hint isnot nil_t) console.stdout.writeLine(hint.upper)
} finally { reader.close() }
```

## FileReader.read {#api-de5485f845b68f2bcf8a}

源码：`src/stdlib/filesystem/reader.el:194` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/filesystem/reader.el#L194)

从当前位置读取至多指定数量的原始字节。

```el-signature
fn read(maximumSize: FileSize): Number[]
```

**返回类型**：[`Number`](../number/number.md#api-3cc24d3ef702e8652fb4)[]

**参数**：maximumSize 本次最多读取的字节数。

**返回值**：实际读取的字节数组；到达末尾时可为空。

**失败与异常**：读取器关闭、失败或底层读取失败时抛出异常。

### 示例：读取一段二进制内容

```el
let reader = openFileReader("file:./payload.bin")
let bytes = reader.read(8kd)
reader.close()
```

## FileReader.close {#api-226f1d4ed93e75e92625}

源码：`src/stdlib/filesystem/reader.el:270` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/filesystem/reader.el#L270)

关闭读取器并结束其底层资源使用。

```el-signature
fn close(): nil_t
```

**返回类型**：[`nil_t`](../language/values.md#api-86357ad50ef0535f6333)

**失败与异常**：底层关闭失败时传播文件系统异常。

### 示例：关闭读取器

```el
let reader = openFileReader("file:./payload.bin")
reader.close()
```
