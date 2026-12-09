# network/evil/evfs-gc.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/network.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## evil EVFS 块回收 {#api-fce2e82ece670b9647fd}

源码：`src/stdlib/network/evil/evfs-gc.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/network/evil/evfs-gc.el#L1)

从保留的清单识别未引用的内容块，并由调用方批准和执行回收。

## mapEvilEvfsGarbage {#api-8c4ae952e008ee93346c}

源码：`src/stdlib/network/evil/evfs-gc.el:23` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/network/evil/evfs-gc.el#L23)

扫描块存储，找出保留清单未引用的内容块。

```el-signature
export fn mapEvilEvfsGarbage(root: Location, manifests: any[]): Text[]
```

**返回类型**：[`Text`](../../text/text.md#api-6116e54b075df026a90a)[]

**参数**：root EVFS 存储根目录。

**参数**：manifests 此存储范围内需要保留的全部清单。

**返回值**：按哈希排序的候选块列表。

**失败与异常**：无法读取或校验任一清单时停止扫描。

### 示例：查看无保留清单的存储中的候选块

```el
import { resolvePath } from "el:filesystem/paths.el"
import { mapEvilEvfsGarbage } from "el:network/evil/"
let candidates = mapEvilEvfsGarbage(resolvePath("./empty-store"), @[])
console.stdout.writeLine(candidates.count)
```

## reclaimEvilEvfsGarbage {#api-e12af37302643c4d5cfa}

源码：`src/stdlib/network/evil/evfs-gc.el:65` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/network/evil/evfs-gc.el#L65)

重新扫描保留清单，只对仍未被引用且已获批准的块调用回收函数。

```el-signature
export fn reclaimEvilEvfsGarbage(root: Location, manifests: any[], approved: Text[], reclaim: fn(Location): Bool): Text[]
```

**返回类型**：[`Text`](../../text/text.md#api-6116e54b075df026a90a)[]

**参数**：root EVFS 存储根目录。

**参数**：manifests 此存储范围内需要保留的全部清单。

**参数**：approved 本次批准回收的块哈希。

**参数**：reclaim 处理块位置并返回是否已回收的回调。调用方负责约束提供器上的实际删除路径。

**返回值**：回调确认已回收的块哈希。

**注意**：调用方在整个操作期间持有清单与块存储的写入租约。

### 示例：在独占的空存储上核对空批准列表

```el
import { resolvePath } from "el:filesystem/paths.el"
import { reclaimEvilEvfsGarbage } from "el:network/evil/"
let removed = reclaimEvilEvfsGarbage(resolvePath("./empty-store"), @[], @[], (location) => f)
console.stdout.writeLine(removed.count)
```
