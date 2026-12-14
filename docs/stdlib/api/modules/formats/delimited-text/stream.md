# formats/delimited-text/stream.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/formats.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 成员总览

- [CsvRowReader.remainingHint](#api-6f03d2fb84370efa99ad)

## 流式 CSV 读取 {#api-0620f11e3929da4a8f1f}

源码：`src/stdlib/formats/delimited-text/stream.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/delimited-text/stream.el#L1)

流式 CSV 读取相关接口。

## CsvRowReader {#api-d1a32b0db6f02835cc7e}

源码：`src/stdlib/formats/delimited-text/stream.el:192` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/delimited-text/stream.el#L192)

用一个已打开的文件读取器按 CSV 记录逐项读取。此对象拥有输入源，关闭时也清理该输入源。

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

## CsvRowReader.remainingHint {#api-6f03d2fb84370efa99ad}

源码：`src/stdlib/formats/delimited-text/stream.el:275` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/delimited-text/stream.el#L275)

以 CSV 记录（非物理行或字节）计。若已知输入单元上界，则以它给出保守上界；未知返回 nil。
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

## openCSVRows {#api-6f7101cca85917c43295}

源码：`src/stdlib/formats/delimited-text/stream.el:309` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/delimited-text/stream.el#L309)

打开 CSV 文件并返回顺序读取器，每行是 `Text[]`。

```el-signature
export fn openCSVRows(path: Text): CsvRowReader
```

**返回类型**：[`CsvRowReader`](stream.md#api-d1a32b0db6f02835cc7e)

**注意**：`for` 从当前位置独占游标，退出循环时关闭文件。使用 `readBatch` 时由调用方关闭读取器。

### 示例：使用示例

```el
import { openCSVRows } from "el:formats/delimited-text/"
for (let row in openCSVRows("input.csv")) {
	if (row[0] == "wanted") break
}
```
