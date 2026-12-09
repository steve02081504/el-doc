# numerical-computing/number-file.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/numerical-computing.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 精确数字文本读写 {#api-5b3ebef1963b1537253f}

源码：`src/stdlib/numerical-computing/number-file.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/numerical-computing/number-file.el#L1)

流式读取精确数值并写出可重新解析的文本。

## NumberFileParseError {#api-49aa8a5bc14ead4d1a59}

源码：`src/stdlib/numerical-computing/number-file.el:43` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/numerical-computing/number-file.el#L43)

数字文件中的无效 token。offset 是整个文件中该 token 起点的零基 UTF-8 字节偏移。

```el-signature
export @assign(mode: "copy") class NumberFileParseError extends Error
```

### 示例：报告数字文件中的非法 token 及其字节偏移

```el
import { NumberFileParseError, readNumbers } from "el:numerical-computing/number-file.el"
// 此输入文件含有非法数字，例如 1/0。
try {
	let values = readNumbers("invalid-numbers.txt")
	values.close()
} catch (error: NumberFileParseError) {
	console.stdout.writeLine(error.token)
	console.stdout.writeLine(error.offset)
}
```

## readNumbers {#api-d0a6c12ccc640be83b83}

源码：`src/stdlib/numerical-computing/number-file.el:145` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/numerical-computing/number-file.el#L145)

读取以 Unicode White_Space 分隔的 UTF-8 精确数值，允许文件开头的 BOM。

```el-signature
export fn readNumbers(path, lock: Bool = t, memoryBudget: FileSize | nil_t = nil): AdaptiveNumberArray
```

**返回类型**：[`AdaptiveNumberArray`](../../types.md#api-bfe810b9e21be02ff947)

**参数**：path 文件或 provider 的顺序输入位置。

**参数**：lock 默认尽力取得来源防写保护。

**参数**：memoryBudget 结果存储、UTF-8 输入块和 token 缓冲共用的显式内存预算。省略时沿用当前数组资源域。

普通 provider 的兼容读取、解析用的 Text 和精确数字计算仍使用其原有存储。

**返回值**：读至 EOF 并关闭原始来源后交付的自适应数组。

**注意**：另有带定宽 codec 和 parse 的受 unsafe 约束的重载。codec 须保值且不能保留存储地址，每个 token 只解析一次。

该重载在输入关闭且末页写入结清后交付保存 parse 结果的分页数组。

### 示例：读取一个已有的数字文本并关闭结果

```el
import { readNumbers } from "el:numerical-computing/number-file.el"
let values = readNumbers("measurements.txt")
try { console.stdout.writeLine(values.count) } finally { values.close() }
```

## writeNumbers {#api-752a16b3c662614ea4d5}

源码：`src/stdlib/numerical-computing/number-file.el:181` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/numerical-computing/number-file.el#L181)

顺序写出有限精确值，每值一行。分母为一时写出整数，否则写出精确分数。

```el-signature
export fn writeNumbers(path, values): Number
```

**返回类型**：[`Number`](../number/number.md#api-3cc24d3ef702e8652fb4)

**返回值**：成功原子发布的 UTF-8 字节数。

### 示例：发布两个精确数值，每行一个

```el
import { writeNumbers } from "el:numerical-computing/number-file.el"
discard(writeNumbers("measurements.txt", @[Number(1) / 3, Number(2)]))
```

## writeSortedNumbers {#api-84a5552761407bbb7aae}

源码：`src/stdlib/numerical-computing/number-file.el:193` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/numerical-computing/number-file.el#L193)

对数列创建稳定的排序副本，再按数字文本原子发布。

```el-signature
export fn writeSortedNumbers(path, values, less = (left, right) => left < right): Number
```

**返回类型**：[`Number`](../number/number.md#api-3cc24d3ef702e8652fb4)

**返回值**：成功原子发布的 UTF-8 字节数。

### 示例：把数值的升序副本写入文件

```el
import { writeSortedNumbers } from "el:numerical-computing/number-file.el"
discard(writeSortedNumbers("sorted.txt", @[Number(3), Number(1), Number(2)]))
```
