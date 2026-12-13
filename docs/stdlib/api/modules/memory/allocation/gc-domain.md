# memory/allocation/gc-domain.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/memory.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 隔离收集域 {#api-dea2a2733c55070d8c8f}

源码：`src/stdlib/memory/allocation/gc-domain.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/allocation/gc-domain.el#L1)

一个控制句柄可为多个分配资源选择同一组根和回收策略。

## collect_allocation_domains {#api-c9ac6845374990d14fee}

源码：`src/stdlib/memory/allocation/gc-domain.el:93` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/allocation/gc-domain.el#L93)

请求默认域及所有已登记域的全量收集，每个域返回一份本轮回执。

```el-signature
export fn collect_allocation_domains(): DynamicArray<element: CollectionReport>
```

**返回类型**：[`DynamicArray`](../../collections/arrays/dynamic.md#api-1d30e7929db536315a31)<element: [`CollectionReport`](../../../types.md#api-3f53b9f472d4ef9e5d17)>

### 示例：收集已登记的域

```el
import { collect_allocation_domains } from "el:memory/allocation/gc-domain.el"
let reports = collect_allocation_domains()
```

## AllocationGcDomain {#api-93184d11934fffeeeaad}

源码：`src/stdlib/memory/allocation/gc-domain.el:114` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/allocation/gc-domain.el#L114)

共享句柄管理一个域。绑定不转移原资源的关闭权。关闭受阻时先退役持有者，再重试。

```el-signature
export @assign(mode: "shared") class AllocationGcDomain
```

### 示例：使用地址稳定的独立域

```el
import { AllocationGcDomain, allocation_tracker, mark_sweep } from "el:memory/index.el"
let domain = AllocationGcDomain(collector: mark_sweep())
try {
	let resource = domain.bind(allocation_tracker())
	resource.run(() => nil)
	let report = domain.collect()
} finally { domain.close() }
```
