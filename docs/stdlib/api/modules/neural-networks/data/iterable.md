# neural-networks/data/iterable.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/neural-networks.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 流式训练批次 {#api-a8deafd5e40b83f05d57}

源码：`src/stdlib/neural-networks/data/iterable.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/neural-networks/data/iterable.el#L1)

按供给顺序整理并关闭训练数据源。

## IterableDataLoader {#api-213ab192b8e4f1bad5f1}

源码：`src/stdlib/neural-networks/data/iterable.el:251` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/neural-networks/data/iterable.el#L251)

打开供给器的批次流。游标的 remainingHint 不提前读取数据：上游未知时返回 nil，探知永久结束后按未交付的缓冲样本计算。

```el-signature
export fn IterableDataLoader(sample: type, output: type, source: type): type
```

**返回类型**：[`type`](../../../../../reference/language/types.md)

### 示例：惰性供给器结束后才得到精确提示

```el
import { IterableDataLoader } from "el:neural-networks/data/iterable.el"
import { IterationStep } from "el:collections/sequences/iteration-step.el"
@assign(mode: "shared") class OneSample {
	let delivered: Bool = f
	fn next(): IterationStep<element: Number> {
	    if (this.delivered) return IterationStep<element: Number>()
	    this.delivered = t
	    return IterationStep<element: Number>(7)
	}
	fn close() {}
}
let loader = IterableDataLoader<sample: Number, output: Number[], source: OneSample>(OneSample(), values => values, 2)
let cursor = loader.batches().iterator()
console.stdout.writeLine(cursor.remainingHint() is nil_t)
let batch = cursor.next()
let remaining = cursor.remainingHint()
if (remaining isnot nil_t) console.stdout.writeLine(remaining.exact)
cursor.close()
```
