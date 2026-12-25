# formats/delimited-text/stream.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/formats.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 成员总览

- [CsvRowReader.iterator](#api-db09ed850806ae543dd9)
- [CsvRowReader.readBatch](#api-f1dc0dce1665c32a02e0)
- [CsvRowReader.remainingHint](#api-6f03d2fb84370efa99ad)
- [CsvRowReader.closed](#api-52e6001078443cebfb4c)
- [CsvRowReader.close](#api-9751d6d8787b1235df9c)
- [CsvRowWriter.writeBatch](#api-77a92018392ed62ab0a0)
- [CsvRowWriter.close](#api-eff325a88b01086ab201)

## 流式分隔文本读写 {#api-0620f11e3929da4a8f1f}

源码：`src/stdlib/formats/delimited-text/stream.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/delimited-text/stream.el#L1)

提供基于原生缓冲区的流式 CSV/分隔文本行读取器、行写入器以及带位置的诊断类型。

## CsvErrorKind {#api-64eb06a5578696bafd4c}

源码：`src/stdlib/formats/delimited-text/stream.el:46` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/delimited-text/stream.el#L46)

区分流式 CSV 读取与类型化导入中的故障类别。

```el-signature
export enum CsvErrorKind
```

### 示例：按类别判断 CSV 读取错误

```el
import { CsvErrorKind } from "el:formats/delimited-text/stream.el"
let kind = CsvErrorKind.Syntax
console.stdout.writeLine(kind == CsvErrorKind.Syntax)
```

```text
t
```

## CsvReadError {#api-17dde26f21ce364800da}

源码：`src/stdlib/formats/delimited-text/stream.el:60` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/delimited-text/stream.el#L60)

带逻辑记录、字段与物理行列位置的 CSV 读取错误。

```el-signature
export @assign(mode: "copy") class CsvReadError extends Error
```

### 示例：捕获流式 CSV 读取错误并检查行列位置

```el
import { CsvReadError, openCSVRows } from "el:formats/delimited-text/stream.el"
try {
	for (let row in openCSVRows("file:./readings.csv")) {
		console.stdout.writeLine(row.count)
	}
} catch (error: CsvReadError) {
	console.stdout.writeLine(error.line, ":", error.column)
}
```

## CsvReadPosition {#api-a30a6cdf7c45ab82d57e}

源码：`src/stdlib/formats/delimited-text/stream.el:82` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/delimited-text/stream.el#L82)

描述流式读取游标在输入中的逻辑记录号、字段号及 1 起始的物理行号与列号。

```el-signature
export @assign(mode: "copy") class CsvReadPosition
```

### 示例：构造一条 CSV 游标位置

```el
import { CsvReadPosition } from "el:formats/delimited-text/stream.el"
let pos = CsvReadPosition(2, 1, 2, 1)
console.stdout.writeLine(pos.record, pos.field)
```

```text
21
```

## CsvCancellationReceipt {#api-21e5b86ac2b4006217c9}

源码：`src/stdlib/formats/delimited-text/stream.el:104` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/delimited-text/stream.el#L104)

接收在途批量读取被取消时的游标位置回执；等待读取锁期间取消则保持为 nil。

```el-signature
export @assign(mode: "shared") class CsvCancellationReceipt
```

### 示例：创建取消回执用于批量读取

```el
import { CsvCancellationReceipt } from "el:formats/delimited-text/stream.el"
let receipt = CsvCancellationReceipt()
console.stdout.writeLine(receipt.position is nil_t)
```

```text
t
```

## CsvRowPosition {#api-11620e91f1d04de2ffdd}

源码：`src/stdlib/formats/delimited-text/stream.el:118` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/delimited-text/stream.el#L118)

记录一条完整 CSV 记录的起始位置及其每个字段的起始位置。

```el-signature
export @assign(mode: "copy") class CsvRowPosition
```

### 示例：构造包含首字段位置的记录位置

```el
import { CsvReadPosition, CsvRowPosition } from "el:formats/delimited-text/stream.el"
let start = CsvReadPosition(1, 1, 1, 1)
let rowPos = CsvRowPosition(start, @[start])
console.stdout.writeLine(rowPos.fields.count)
```

```text
1
```

## CsvRowBatch {#api-1b09d9c5227762bd78c8}

源码：`src/stdlib/formats/delimited-text/stream.el:137` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/delimited-text/stream.el#L137)

表示一次批量读取返回的完整记录、输入结束标志以及可选的逐行位置。

```el-signature
export @assign(mode: "copy") class CsvRowBatch
```

### 示例：构造空结束批次

```el
import { CsvRowBatch } from "el:formats/delimited-text/stream.el"
let batch = CsvRowBatch(@[], t)
console.stdout.writeLine(batch.end)
```

```text
t
```

## CsvRowReader {#api-d1a32b0db6f02835cc7e}

源码：`src/stdlib/formats/delimited-text/stream.el:286` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/delimited-text/stream.el#L286)

用一个已打开的文件读取器按分隔文本记录逐项读取。此对象拥有输入源，关闭时也清理该输入源。

```el-signature
export @assign(mode: "shared") class CsvRowReader
```

### 示例：从文件逐行读取 CSV 记录

```el
import { CsvRowReader } from "el:formats/delimited-text/stream.el"
import { openFileReader } from "el:filesystem/low-level.el"
let rows = CsvRowReader(openFileReader("file:./readings.csv"))
try { for (let row in rows) console.stdout.writeLine(row[0]) }
finally { rows.close() }
```

## CsvRowReader.iterator {#api-db09ed850806ae543dd9}

源码：`src/stdlib/formats/delimited-text/stream.el:310` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/delimited-text/stream.el#L310)

独占读取游标并返回顺序迭代器；迭代结束或提前退出时自动关闭读取器。

```el-signature
fn iterator(): CsvRowCursor
```

**返回类型**：[`CsvRowCursor`](../../../types.md#api-da0db4e4a78f727fc7b0)

### 示例：通过 for 顺序迭代 CSV 行

```el
import { openCSVRows } from "el:formats/delimited-text/stream.el"
let reader = openCSVRows("file:./readings.csv")
for (let row in reader) {
	console.stdout.writeLine(row[0])
}
```

## CsvRowReader.readBatch {#api-f1dc0dce1665c32a02e0}

源码：`src/stdlib/formats/delimited-text/stream.el:355` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/delimited-text/stream.el#L355)

最多读取指定条完整记录；若批中靠后记录出错，先返回已成功的前缀并在下次调用抛出该错误。

```el-signature
fn readBatch(maxRows: Number, cancellation: CsvCancellationReceipt | nil_t = nil, positions: Bool = f): CsvRowBatch
```

**返回类型**：[`CsvRowBatch`](stream.md#api-1b09d9c5227762bd78c8)

**参数**：maxRows 本批最多读取的记录数，必须为正整数。

**参数**：cancellation 可选的取消回执，用于记录取得锁后取消时的游标位置。

**参数**：positions 为真时一并收集每条记录及其字段的起始位置。

### 示例：逐批读取 CSV 记录并附带位置

```el
import { openCSVRows } from "el:formats/delimited-text/stream.el"
let reader = openCSVRows("file:./readings.csv")
try {
	let batch = reader.readBatch(64, positions: t)
	console.stdout.writeLine(batch.rows.count)
} finally { reader.close() }
```

## CsvRowReader.remainingHint {#api-6f03d2fb84370efa99ad}

源码：`src/stdlib/formats/delimited-text/stream.el:399` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/delimited-text/stream.el#L399)

以分隔文本记录（非物理行或字节）计。若已知输入单元上界，则以它给出保守上界；未知返回 nil。
不预读输入；另一读取操作正在推进时返回 nil。

```el-signature
fn remainingHint(): RemainingCountHint | nil_t
```

**返回类型**：[`RemainingCountHint`](../../collections/sequences/remaining-count.md#api-c44d294d4afb4c41d7c7) | [`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

### 示例：规划 CSV 批量读取，不用先读第一条记录

```el
import { CsvRowReader } from "el:formats/delimited-text/stream.el"
import { openFileReader } from "el:filesystem/low-level.el"
let rows = CsvRowReader(openFileReader("file:./readings.csv"))
try {
	let hint = rows.remainingHint()
	if (hint isnot nil_t) console.stdout.writeLine(hint.upper)
} finally { rows.close() }
```

## CsvRowReader.closed {#api-52e6001078443cebfb4c}

源码：`src/stdlib/formats/delimited-text/stream.el:417` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/delimited-text/stream.el#L417)

返回读取器是否已关闭。

```el-signature
fn closed(): Bool
```

**返回类型**：[`Bool`](../../language/values.md#api-3f0af31783849ef30c6e)

### 示例：检查 CSV 读取器是否已关闭

```el
import { openCSVRows } from "el:formats/delimited-text/stream.el"
let reader = openCSVRows("file:./readings.csv")
reader.close()
console.stdout.writeLine(reader.closed())
```

```text
t
```

## CsvRowReader.close {#api-9751d6d8787b1235df9c}

源码：`src/stdlib/formats/delimited-text/stream.el:432` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/delimited-text/stream.el#L432)

幂等关闭读取器及其拥有的底层文件输入和缓冲区。

```el-signature
fn close(): nil_t
```

**返回类型**：[`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

### 示例：在 finally 块中关闭 CSV 读取器

```el
import { openCSVRows } from "el:formats/delimited-text/stream.el"
let reader = openCSVRows("file:./readings.csv")
try {
	let batch = reader.readBatch(16)
	console.stdout.writeLine(batch.rows.count)
} finally { reader.close() }
```

## openCSVRows {#api-6f7101cca85917c43295}

源码：`src/stdlib/formats/delimited-text/stream.el:453` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/delimited-text/stream.el#L453)

打开 CSV 或自定义单字节分隔文本文件并返回顺序读取器，每行是 `Text[]`。

```el-signature
export fn openCSVRows(reference, delimiter: Text = ","): CsvRowReader
```

**返回类型**：[`CsvRowReader`](stream.md#api-d1a32b0db6f02835cc7e)

**参数**：reference 文件路径或可解析的位置引用。

**参数**：delimiter 字段分隔符，默认为逗号。

**注意**：`for` 从当前位置独占游标，退出循环时关闭文件。使用 `readBatch` 时由调用方关闭读取器。

### 示例：使用示例

```el
import { openCSVRows } from "el:formats/delimited-text/"
for (let row in openCSVRows("input.csv")) {
	if (row[0] == "wanted") break
}
```

## CsvRowWriter {#api-9b8054b5e1ed2e3655c2}

源码：`src/stdlib/formats/delimited-text/stream.el:466` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/delimited-text/stream.el#L466)

持有一个分隔文本输出流。每次写入按 UTF-8 追加一批完整的 CRLF 记录。

```el-signature
export @assign(mode: "shared") class CsvRowWriter
```

### 示例：逐批写入一条 CSV 记录

```el
import { openCSVWriter } from "el:formats/delimited-text/index.el"
let writer = openCSVWriter("output.csv")
writer.writeBatch(@[@["name", "Ada"]])
writer.close()
```

## CsvRowWriter.writeBatch {#api-77a92018392ed62ab0a0}

源码：`src/stdlib/formats/delimited-text/stream.el:486` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/delimited-text/stream.el#L486)

编码并写出一批记录。编码限制按批应用，批内编码成功后才开始写入。

```el-signature
fn writeBatch(rows: Text[][], limits: FormatLimits = FormatLimits()): nil_t
```

**返回类型**：[`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

**参数**：rows 文本字段组成的记录。

**参数**：limits 本批的输出字节数与编码资源限制。

**失败与异常**：编码、I/O 或写入状态错误；I/O 失败可能已写出字节前缀。

### 示例：写入一批 CSV 记录

```el
import { openCSVWriter } from "el:formats/delimited-text/index.el"
let writer = openCSVWriter("output.csv")
writer.writeBatch(@[@["name", "Ada"]])
writer.close()
```

## CsvRowWriter.close {#api-eff325a88b01086ab201}

源码：`src/stdlib/formats/delimited-text/stream.el:496` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/delimited-text/stream.el#L496)

幂等关闭底层文件写入器。

```el-signature
fn close(): nil_t
```

**返回类型**：[`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

### 示例：写入后关闭 CSV 写入器

```el
import { openCSVWriter } from "el:formats/delimited-text/stream.el"
let writer = openCSVWriter("file:./output.csv")
writer.close()
```

## openCSVWriter {#api-59ba7decf19e9abe0a4d}

源码：`src/stdlib/formats/delimited-text/stream.el:510` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/delimited-text/stream.el#L510)

创建或截断目标文件并打开 UTF-8 分隔文本写入器。调用方应在完成后关闭。

```el-signature
export fn openCSVWriter(reference, delimiter: Text = ","): CsvRowWriter
```

**返回类型**：[`CsvRowWriter`](stream.md#api-9b8054b5e1ed2e3655c2)

**参数**：reference 文件路径或可解析的位置引用。

**参数**：delimiter 字段分隔符，默认为逗号。

**返回值**：逐批写入记录的写入器。

### 示例：打开 CSV 文件并关闭写入器

```el
import { openCSVWriter } from "el:formats/delimited-text/index.el"
let writer = openCSVWriter("output.csv")
writer.close()
```
