# neural-networks/data/pipeline.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/neural-networks.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 并行训练批次 {#api-5d56ac0b0d0808f8eeab}

源码：`src/stdlib/neural-networks/data/pipeline.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/neural-networks/data/pipeline.el#L1)

按索引并行预取并按序交付批次。

## ThreadSafeDataAccess {#api-b6212dc214c4282806ec}

源码：`src/stdlib/neural-networks/data/pipeline.el:23` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/neural-networks/data/pipeline.el#L23)

并行加载器的调用方凭据，声明数据读取、变换及它们的捕获状态可以在工作线程安全使用；不是编译器提供的证明。

```el-signature
export @assign(mode: "copy") class ThreadSafeDataAccess
```

### 示例：为无外部状态的并行加载创建凭据

```el
import { ThreadSafeDataAccess } from "el:neural-networks/data/pipeline.el"
let safety = ThreadSafeDataAccess()
```

## StreamDataset {#api-d6f5a5c59147d2b04190}

源码：`src/stdlib/neural-networks/data/pipeline.el:34` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/neural-networks/data/pipeline.el#L34)

按元素类型生成有固定长度的惰性数据集类型。访问位置时才调用读取器，同一位置必须可重现。

```el-signature
export fn StreamDataset(sample: type): type
```

**返回类型**：[`type`](../../../../../reference/language/types.md)

### 示例：从位置计算样本值

```el
import { StreamDataset } from "el:neural-networks/data/pipeline.el"
let data = StreamDataset<sample: Number>(3, index => index * 2)
console.stdout.writeLine(data.at(2))
```

## ParallelDataLoader {#api-1b577d4c92db601e8bbc}

源码：`src/stdlib/neural-networks/data/pipeline.el:275` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/neural-networks/data/pipeline.el#L275)

按序提交并行预取的批次。游标的 remainingHint 只看已提交位置，已预取但尚未交付的样本仍计入批数。

```el-signature
export fn ParallelDataLoader(input: type, output: type): type
```

**返回类型**：[`type`](../../../../../reference/language/types.md)

### 示例：计算五项数据分成两项一批时的剩余批数

```el
import { ParallelDataLoader, StreamDataset, ThreadSafeDataAccess } from "el:neural-networks/data/pipeline.el"
let data = StreamDataset<sample: Number>(5, index => index)
let loader = ParallelDataLoader<input: Number, output: Number>(data, value => value, "batch-count", 2, 4, ThreadSafeDataAccess())
let cursor = loader.batches().iterator()
let before = cursor.remainingHint()
if (before isnot nil_t) console.stdout.writeLine(before.exact)
let batch = cursor.next()
let after = cursor.remainingHint()
if (after isnot nil_t) console.stdout.writeLine(after.exact)
cursor.close()
```
