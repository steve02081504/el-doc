# memory/owned-roots.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/memory.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 托管拥有值根 {#api-0b91741d3398e9b3bb2e}

源码：`src/stdlib/memory/owned-roots.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/owned-roots.el#L1)

为原生句柄保活托管对象及其精确租约，并提供退役、状态查询与清理排空入口。

## owned_root_create {#api-c87d3a51f0e4902f5d1e}

源码：`src/stdlib/memory/owned-roots.el:25` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/owned-roots.el#L25)

保留可准入的借用值及其确切租约，直到调用 `owned_root_retire` 退役。
返回空指针表示该值无法保留，或原生元数据分配失败。

```el-signature
export @builtin:vome:owned:root:create fn owned_root_create(borrow owner): ptr
```

**返回类型**：[`ptr`](../../../../reference/language/foreign.md)

### 示例：为托管值创建拥有值根句柄

```el
import { owned_root_create, owned_root_retire } from "el:memory/owned-roots.el"
let items = @[1, 2, 3]
let root = owned_root_create(items)
unsafe { owned_root_retire(root) }
```

## owned_root_retire {#api-a3400020aac3a953591b}

源码：`src/stdlib/memory/owned-roots.el:35` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/owned-roots.el#L35)

将先前由 `owned_root_create` 创建的句柄标记为退役，待后续受检清理边界释放。

```el-signature
export @unsafeCall fn owned_root_retire(root: ptr)
```

### 示例：退役已创建的拥有值根句柄

```el
import { owned_root_create, owned_root_retire } from "el:memory/owned-roots.el"
let items = @[1, 2, 3]
let root = owned_root_create(items)
unsafe { owned_root_retire(root) }
```

## owned_roots_pending {#api-c5362de97bfa62fca351}

源码：`src/stdlib/memory/owned-roots.el:44` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/owned-roots.el#L44)

查询当前是否存在已退役、尚未被排空释放的拥有值根。

```el-signature
export @unsafeCall fn owned_roots_pending(): Bool
```

**返回类型**：[`Bool`](../language/values.md#api-3f0af31783849ef30c6e)

### 示例：检查是否仍有待排空的拥有值根

```el
import { owned_roots_pending } from "el:memory/owned-roots.el"
let pending = unsafe { owned_roots_pending() }
console.stdout.writeLine(pending)
```

## owned_roots_drain {#api-434620e6409c26d6184f}

源码：`src/stdlib/memory/owned-roots.el:57` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/owned-roots.el#L57)

在常规的受检语言边界运行排队的源码清理，释放所有已退役的拥有值根。

```el-signature
export @unsafeCall fn owned_roots_drain()
```

### 示例：排空所有已退役的拥有值根

```el
import { owned_roots_drain } from "el:memory/owned-roots.el"
unsafe { owned_roots_drain() }
```
