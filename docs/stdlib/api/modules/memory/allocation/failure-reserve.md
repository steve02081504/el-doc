# memory/allocation/failure-reserve.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/memory.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 分配失败的应急存储 {#api-1c5843fbb29c83caf952}

源码：`src/stdlib/memory/allocation/failure-reserve.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/allocation/failure-reserve.el#L1)



## with_allocation_failure_reserve {#api-42722b3aa9c742cd1510}

源码：`src/stdlib/memory/allocation/failure-reserve.el:20` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/allocation/failure-reserve.el#L20)

在当前来源提前取得 capacity 个地址单元。普通分配继续用原来源，受检分配失败时才在储备内调用可见的失败值提供者。
存储包含对齐和块头开销。整个作用域与继承它的子任务共享同一页，容量耗尽无法保证继续恢复。

```el-signature
export fn with_allocation_failure_reserve(capacity: Size, body)
```

### 示例：为一次调用预留应急存储

```el
import { with_allocation_failure_reserve } from "el:memory/allocation/failure-reserve.el"
let result = with_allocation_failure_reserve(4096, () => 42)
```
