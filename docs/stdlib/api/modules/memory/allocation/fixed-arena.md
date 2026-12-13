# memory/allocation/fixed-arena.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/memory.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 成员总览

- [ArenaOctets.copy_into](#api-ee2dc381f799064dd730)
- [ArenaOctets.with_pinned_raw](#api-5fe8f23076fb7036ab23)
- [ArenaScope.with_raw](#api-80c9a54a47571f5f6925)
- [ArenaScope.with_octets](#api-c12c39911804397cef84)
- [FixedArena.run](#api-d70c5195a80e0abd15bf)
- [FixedArena.high_water](#api-4b6bae98a04627ed882a)
- [FixedArena.close](#api-df45031dca99802832ca)

## 固定容量 arena {#api-e1875d8958004f019eaf}

源码：`src/stdlib/memory/allocation/fixed-arena.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/allocation/fixed-arena.el#L1)

独占使用期内的托管分配与显式原生暂存共用固定容量。

## ArenaBusyError {#api-3cd6fa5d89fa1add4d6d}

源码：`src/stdlib/memory/allocation/fixed-arena.el:78` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/allocation/fixed-arena.el#L78)

arena 已在使用或仍在等待原生访问退役。

```el-signature
export @assign(mode: "copy") class ArenaBusyError extends AllocationResourceError
```

### 示例：处理使用期内重复进入

```el
import { ArenaBusyError, ArenaScope, fixed_arena } from "el:memory/allocation/fixed-arena.el"
import { NativeStorageSize as Size } from "el:runtime/native-types.el"
let arena = fixed_arena(Size(4096))
try {
	arena.run(fn(scratch: ArenaScope) {
		try { arena.run((inner) => nil) }
		catch (error: ArenaBusyError) { console.stdout.writeLine(error.name) }
	})
} finally { arena.close() }
```

## ArenaCapacityError {#api-0cd0410ce1f316e735a2}

源码：`src/stdlib/memory/allocation/fixed-arena.el:101` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/allocation/fixed-arena.el#L101)

固定后备容量不足。记录失败请求的原始大小和对齐。

```el-signature
export @assign(mode: "copy") class ArenaCapacityError extends AllocationResourceError
```

### 示例：记录放不进暂存区的请求

```el
import { ArenaCapacityError, ArenaScope, fixed_arena } from "el:memory/allocation/fixed-arena.el"
import { NativeStorageSize as Size } from "el:runtime/native-types.el"
let arena = fixed_arena(Size(4096))
try {
	arena.run(fn(scratch: ArenaScope) {
		scratch.with_octets(Size(8192), (octets) => nil)
	})
} catch (error: ArenaCapacityError) {
	console.stdout.writeLine(error.requested_size)
} finally { arena.close() }
```

## ArenaOctets {#api-7141ab0b7947f3bf04c2}

源码：`src/stdlib/memory/allocation/fixed-arena.el:129` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/allocation/fixed-arena.el#L129)

固定 arena 中的暂存八位组。回调退出后，保留的视图不能继续读写。

```el-signature
export @assign(mode: "shared") class ArenaOctets
```

### 示例：在借用期内写入并读回一个八位组

```el
import { ArenaOctets, ArenaScope, fixed_arena } from "el:memory/allocation/fixed-arena.el"
import { NativeStorageSize as Size } from "el:runtime/native-types.el"
let arena = fixed_arena(Size(4096))
try {
	arena.run(fn(scratch: ArenaScope) {
		scratch.with_octets(Size(8), fn(octets: ArenaOctets) {
			octets.write(Size(0), 72)
			console.stdout.writeLine(octets.read(Size(0)))
		})
	})
} finally { arena.close() }
```

## ArenaOctets.copy_into {#api-ee2dc381f799064dd730}

源码：`src/stdlib/memory/allocation/fixed-arena.el:181` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/allocation/fixed-arena.el#L181)

将八位组按顺序复制到指定资源的新数组。结果可在使用期结束后继续使用。
调用方应在复制期间协调写入。若借用在读取完成前撤销，复制失败。

```el-signature
fn copy_into(resource: AllocationResource): DynamicArray<element: Number>
```

**返回类型**：[`DynamicArray`](../../collections/arrays/dynamic.md#api-1d30e7929db536315a31)<element: [`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)>

### 示例：在借用期结束后继续使用独立副本

```el
import { ArenaOctets, ArenaScope, fixed_arena } from "el:memory/allocation/fixed-arena.el"
import { NativeStorageSize as Size } from "el:runtime/native-types.el"
import { allocation_tracker } from "el:memory/allocation/resources.el"
let destination = allocation_tracker()
let arena = fixed_arena(Size(4096))
try {
	let copied = arena.run(fn(scratch: ArenaScope) {
		return scratch.with_octets(Size(8), fn(octets: ArenaOctets) {
			octets.write(Size(0), 72)
			return octets.copy_into(destination)
		})
	})
	console.stdout.writeLine(copied[0])
} finally { arena.close() }
```

## ArenaOctets.with_pinned_raw {#api-5fe8f23076fb7036ab23}

源码：`src/stdlib/memory/allocation/fixed-arena.el:221` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/allocation/fixed-arena.el#L221)

借用八位组的原生存储，直至回调及其提交的访问全部退役。count 是八位组数。
调用方协调并发访问，在返回或抛错前完成原生访问，且不得把地址或释放权带出回调。

```el-signature
@unsafeCall fn with_pinned_raw(body)
```

### 示例：在借用回调内读取原生存储

```el
import { ArenaOctets, ArenaScope, fixed_arena } from "el:memory/allocation/fixed-arena.el"
import { NativeStorageSize as Size } from "el:runtime/native-types.el"
import { octet_load } from "el:memory/storage/octets.el"
let arena = fixed_arena(Size(4096))
try {
	arena.run(fn(scratch: ArenaScope) {
		scratch.with_octets(Size(8), fn(octets: ArenaOctets) {
			octets.write(Size(0), 72)
			unsafe {
				octets.with_pinned_raw(fn(block: ptr, count: Size) {
					console.stdout.writeLine(octet_load(block, Size(0)))
				})
			}
		})
	})
} finally { arena.close() }
```

## ArenaScope {#api-137949e7fe3aedb0745f}

源码：`src/stdlib/memory/allocation/fixed-arena.el:314` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/allocation/fixed-arena.el#L314)

一个经过身份检查的 arena 使用期。保存此句柄不会延长该使用期。

```el-signature
export @assign(mode: "shared") class ArenaScope
```

### 示例：在一次使用期里借用暂存区

```el
import { ArenaOctets, ArenaScope, fixed_arena } from "el:memory/allocation/fixed-arena.el"
import { NativeStorageSize as Size } from "el:runtime/native-types.el"
let arena = fixed_arena(Size(4096))
try {
	arena.run(fn(scratch: ArenaScope) {
		scratch.with_octets(Size(8), fn(octets: ArenaOctets) {
			octets.write(Size(0), 72)
			console.stdout.writeLine(octets.read(Size(0)))
		})
	})
} finally { arena.close() }
```

## ArenaScope.with_raw {#api-80c9a54a47571f5f6925}

源码：`src/stdlib/memory/allocation/fixed-arena.el:347` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/allocation/fixed-arena.el#L347)

在回调期间持有一块固定后备中的原生存储，回调退出时自动归还。
调用方须在回调退出前完成所有字节访问和异步退役，不能转交释放权或把地址带出回调。
容量不足抛出 ArenaCapacityError；使用期失效或请求无效抛出 AllocationResourceError。

```el-signature
@unsafeCall fn with_raw(size: Size, alignment: Size, body)
```

### 示例：在回调内写入并读取原生暂存字节

```el
import { ArenaScope, fixed_arena } from "el:memory/allocation/fixed-arena.el"
import { NativeStorageSize as Size } from "el:runtime/native-types.el"
import { byte_load, byte_store } from "el:memory/storage/raw.el"
let arena = fixed_arena(Size(4096))
try {
	arena.run(fn(scratch: ArenaScope) {
		unsafe {
			scratch.with_raw(Size(8), Size(8), fn(block: ptr) {
				byte_store(block, 0, 72)
				console.stdout.writeLine(byte_load(block, 0))
			})
		}
	})
} finally { arena.close() }
```

## ArenaScope.with_octets {#api-c12c39911804397cef84}

源码：`src/stdlib/memory/allocation/fixed-arena.el:366` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/allocation/fixed-arena.el#L366)

在固定后备中借用一段零初始化的八位组。读写受边界和借用期检查。

```el-signature
fn with_octets(count: Size, body)
```

### 示例：按八位组索引访问暂存内容

```el
import { ArenaOctets, ArenaScope, fixed_arena } from "el:memory/allocation/fixed-arena.el"
import { NativeStorageSize as Size } from "el:runtime/native-types.el"
let arena = fixed_arena(Size(4096))
try {
	arena.run(fn(scratch: ArenaScope) {
		scratch.with_octets(Size(8), fn(octets: ArenaOctets) {
			octets.write(Size(0), 72)
			console.stdout.writeLine(octets.read(Size(0)))
		})
	})
} finally { arena.close() }
```

## FixedArena {#api-19fe24fa481d40356e56}

源码：`src/stdlib/memory/allocation/fixed-arena.el:387` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/allocation/fixed-arena.el#L387)

持有固定后备的共享控制器。run 独占一个使用期，回调退出后重新使用游标。

```el-signature
export @assign(mode: "shared") class FixedArena
```

### 示例：使用并关闭固定后备

```el
import { ArenaOctets, ArenaScope, fixed_arena } from "el:memory/allocation/fixed-arena.el"
import { NativeStorageSize as Size } from "el:runtime/native-types.el"
let arena = fixed_arena(Size(4096))
try {
	arena.run(fn(scratch: ArenaScope) {
		scratch.with_octets(Size(8), fn(octets: ArenaOctets) {
			octets.write(Size(0), 72)
			console.stdout.writeLine(octets.read(Size(0)))
		})
	})
} finally { arena.close() }
```

## FixedArena.run {#api-d70c5195a80e0abd15bf}

源码：`src/stdlib/memory/allocation/fixed-arena.el:503` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/allocation/fixed-arena.el#L503)

独占一个使用期，调用 body 并返回其结果。在取消和异常路径同样关闭本期。

```el-signature
fn run(body)
```

### 示例：从一次独占使用期取回普通值

```el
import { ArenaOctets, ArenaScope, FixedArena, fixed_arena } from "el:memory/allocation/fixed-arena.el"
import { NativeStorageSize as Size } from "el:runtime/native-types.el"
let arena: FixedArena = fixed_arena(Size(4096))
try {
	let first = arena.run(fn(scratch: ArenaScope) {
		return scratch.with_octets(Size(8), fn(octets: ArenaOctets) { return octets.read(Size(0)) })
	})
	console.stdout.writeLine(first)
} finally { arena.close() }
```

## FixedArena.high_water {#api-4b6bae98a04627ed882a}

源码：`src/stdlib/memory/allocation/fixed-arena.el:600` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/allocation/fixed-arena.el#L600)

读取创建以来的历史最高用量，包括分配头和对齐填充。关闭后仍可读取。

```el-signature
fn high_water(): FileSize
```

**返回类型**：[`FileSize`](../../quantities/file-size.md#api-0b1508ed7adb8c7aa82f)

### 示例：关闭后读取仍保留的最高用量

```el
import { ArenaScope, FixedArena, fixed_arena } from "el:memory/allocation/fixed-arena.el"
import { NativeStorageSize as Size } from "el:runtime/native-types.el"
let arena: FixedArena = fixed_arena(Size(4096))
try {
	arena.run(fn(scratch: ArenaScope) { scratch.with_octets(Size(8), (octets) => nil) })
} finally { arena.close() }
console.stdout.writeLine(arena.high_water().totalAddressUnits)
```

## FixedArena.close {#api-df45031dca99802832ca}

源码：`src/stdlib/memory/allocation/fixed-arena.el:614` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/allocation/fixed-arena.el#L614)

归还后备。已关闭时可重复调用；使用期或退役工作仍活跃时抛出 ArenaBusyError。

```el-signature
fn close(): nil_t
```

**返回类型**：[`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

### 示例：在控制器退出作用域前主动归还后备

```el
import { FixedArena, fixed_arena } from "el:memory/allocation/fixed-arena.el"
import { NativeStorageSize as Size } from "el:runtime/native-types.el"
let arena: FixedArena = fixed_arena(Size(4096))
arena.close()
```

## fixed_arena {#api-f280fee801f223e7f586}

源码：`src/stdlib/memory/allocation/fixed-arena.el:644` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/allocation/fixed-arena.el#L644)

创建固定容量的 arena。默认使用当前分配资源作为后备来源。

```el-signature
export fn fixed_arena(capacity: FileSize | Size, upstream: AllocationResource | nil_t = nil): FixedArena
```

**返回类型**：[`FixedArena`](fixed-arena.md#api-19fe24fa481d40356e56)

### 示例：从当前资源创建固定后备

```el
import { fixed_arena } from "el:memory/allocation/fixed-arena.el"
import { NativeStorageSize as Size } from "el:runtime/native-types.el"
let arena = fixed_arena(Size(4096))
arena.close()
```
