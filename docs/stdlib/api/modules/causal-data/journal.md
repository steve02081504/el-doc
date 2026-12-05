# causal-data/journal.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/causal-data.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 因果日志 {#api-2bfee1afc4e6b9cec03c}

源码：`src/stdlib/causal-data/journal.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/causal-data/journal.el#L1)

按数据可用时点记录和回放事实。

## CausalStream {#api-838bee1535b0bf668f24}

源码：`src/stdlib/causal-data/journal.el:47` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/causal-data/journal.el#L47)

标识一个分区中的事件流及其代次。不同流实例各自维护序号。

```el-signature
export @assign(mode: "shared") @readonly(fields: t) class CausalStream
```

### 示例：标识流的第一代

```el
import { CausalStream } from "el:causal-data/journal.el"
let events = CausalStream("quotes", 1)
```

## CausalJournal {#api-61c168f531c22498f8fc}

源码：`src/stdlib/causal-data/journal.el:133` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/causal-data/journal.el#L133)

建立类型化的因果日志。`snapshot` 回调在写入和交付时复制可变载荷。

```el-signature
export fn CausalJournal(payload: type): type
```

**返回类型**：[`type`](../../../../reference/language/types.md)

### 示例：为数值载荷创建日志

```el
import { CausalJournal } from "el:causal-data/journal.el"
let Journal: type = CausalJournal(Number)
let journal = Journal((value: Number) => value)
```
