# memory/allocation/paged-slab.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/memory.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 成员总览

- [SizeClassTable.fits](#api-50bb424935d931036a83)
- [SizeClassTable.classIndexFor](#api-cb908ee3d62944f9e9f8)
- [SizeClassTable.metrics](#api-2c4aca17f4956fdf4045)
- [SizeClassTable.slotUnitsFor](#api-e3ab861d990c0d4e62f9)
- [SizeClassTable.roundingWaste](#api-fa24a2eb5922e9d44397)
- [DerivedAllocationCounters.recordAllocation](#api-ac9bcded07f042e8d284)
- [DerivedAllocationCounters.recordRelease](#api-2880224b1ef8851f9136)
- [DerivedAllocationCounters.snapshot](#api-6f2875064f4ecba3712f)
- [DerivedAllocationCounters.reset](#api-f0a2ff8ebb3a4ff2b89b)
- [ByteIntervalSampler.observe](#api-a9065d7c30a8b5a1d641)
- [ByteIntervalSampler.reset](#api-0a1792e8c5923bbf67c8)
- [PagedSlabAllocator.allocate](#api-e5013f63e07386f5ddea)
- [PagedSlabAllocator.release](#api-1d8e5ea7c473818466a8)
- [PagedSlabAllocator.stats](#api-1a69ef9a752ee5ee99f2)
- [PagedSlabAllocator.close](#api-623074439fbc01b49cd9)

## 分页 Slab 分配器与零 RMW 派生分配遥测 {#api-8f8da690723b2596fd64}

源码：`src/stdlib/memory/allocation/paged-slab.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/allocation/paged-slab.el#L1)

提供进制原生的几何尺寸类表、零 RMW 派生分配计数器、按单位间隔采样器、可插拔页块后端及带即时按页去提交与大块旁路的分页 Slab 分配器。

## PagedSlabError {#api-7ccbb41fecda68456b86}

源码：`src/stdlib/memory/allocation/paged-slab.el:56` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/allocation/paged-slab.el#L56)

分页 Slab 分配器错误的基类。

```el-signature
export @assign(mode: "copy") class PagedSlabError extends AllocationResourceError
```

### 示例：捕获分页 Slab 错误

```el
import { PagedSlabAllocator, PagedSlabError } from "el:memory/allocation/paged-slab.el"
let allocator = PagedSlabAllocator()
allocator.close()
try { allocator.allocate(32) }
catch (error: PagedSlabError) { console.stdout.writeLine(error.message) }
```

## PagedSlabClosedError {#api-36441dd5c5f6de0011f3}

源码：`src/stdlib/memory/allocation/paged-slab.el:72` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/allocation/paged-slab.el#L72)

在已关闭的分页 Slab 分配器上执行分配或释放时抛出。

```el-signature
export @assign(mode: "copy") class PagedSlabClosedError extends PagedSlabError
```

### 示例：捕获已关闭分配器抛出的错误

```el
import { PagedSlabClosedError } from "el:memory/allocation/paged-slab.el"
let error = PagedSlabClosedError()
console.stdout.writeLine(error.name)
```

```text
PagedSlabClosedError
```

## PagedSlabChunkReserveError {#api-8084dc8d0d5ad19b9806}

源码：`src/stdlib/memory/allocation/paged-slab.el:88` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/allocation/paged-slab.el#L88)

页块后端无法保留新页块时抛出。

```el-signature
export @assign(mode: "copy") class PagedSlabChunkReserveError extends PagedSlabError
```

### 示例：构造页块保留失败错误

```el
import { PagedSlabChunkReserveError } from "el:memory/allocation/paged-slab.el"
let error = PagedSlabChunkReserveError()
console.stdout.writeLine(error.name)
```

```text
PagedSlabChunkReserveError
```

## PagedSlabPageCommitError {#api-b953b8c04585fca101e3}

源码：`src/stdlib/memory/allocation/paged-slab.el:104` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/allocation/paged-slab.el#L104)

页块后端无法提交页面时抛出。

```el-signature
export @assign(mode: "copy") class PagedSlabPageCommitError extends PagedSlabError
```

### 示例：构造页面提交失败错误

```el
import { PagedSlabPageCommitError } from "el:memory/allocation/paged-slab.el"
let error = PagedSlabPageCommitError()
console.stdout.writeLine(error.name)
```

```text
PagedSlabPageCommitError
```

## PagedSlabLargeAllocationError {#api-f7929074231bafbc3ab9}

源码：`src/stdlib/memory/allocation/paged-slab.el:120` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/allocation/paged-slab.el#L120)

页块后端无法分配大块时抛出。

```el-signature
export @assign(mode: "copy") class PagedSlabLargeAllocationError extends PagedSlabError
```

### 示例：构造大块分配失败错误

```el
import { PagedSlabLargeAllocationError } from "el:memory/allocation/paged-slab.el"
let error = PagedSlabLargeAllocationError()
console.stdout.writeLine(error.name)
```

```text
PagedSlabLargeAllocationError
```

## PagedSlabInvalidSizeClassError {#api-88314b4c6915755527c6}

源码：`src/stdlib/memory/allocation/paged-slab.el:136` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/allocation/paged-slab.el#L136)

无法为池化请求解析有效尺寸类时抛出。

```el-signature
export @assign(mode: "copy") class PagedSlabInvalidSizeClassError extends PagedSlabError
```

### 示例：构造无效尺寸类错误

```el
import { PagedSlabInvalidSizeClassError } from "el:memory/allocation/paged-slab.el"
let error = PagedSlabInvalidSizeClassError()
console.stdout.writeLine(error.name)
```

```text
PagedSlabInvalidSizeClassError
```

## PagedSlabInvalidReleaseError {#api-966e1ef30d6c16de58dc}

源码：`src/stdlib/memory/allocation/paged-slab.el:152` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/allocation/paged-slab.el#L152)

释放无效句柄或重复释放同一句柄时抛出。

```el-signature
export @assign(mode: "copy") class PagedSlabInvalidReleaseError extends PagedSlabError
```

### 示例：构造无效释放错误

```el
import { PagedSlabInvalidReleaseError } from "el:memory/allocation/paged-slab.el"
let error = PagedSlabInvalidReleaseError()
console.stdout.writeLine(error.name)
```

```text
PagedSlabInvalidReleaseError
```

## SizeClassMetrics {#api-a7f2ad1cf440c827aba7}

源码：`src/stdlib/memory/allocation/paged-slab.el:167` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/allocation/paged-slab.el#L167)

单个尺寸类的预计算几何指标，避免在分配和释放热路径上重复做除法。

```el-signature
export @assign(mode: "copy") class SizeClassMetrics
```

### 示例：读取尺寸类指标

```el
import { SizeClassTable } from "el:memory/allocation/paged-slab.el"
let table = SizeClassTable()
let first = table.metrics(0)
console.stdout.writeLine(first.slotUnits, first.pageCapacity)
```

## SizeClassTable {#api-1458f472b33fcc915aed}

源码：`src/stdlib/memory/allocation/paged-slab.el:203` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/allocation/paged-slab.el#L203)

进制原生的几何尺寸类表，按目标基数与对齐单位生成尺寸类并提供小尺寸 O(1) 查表。

```el-signature
export @assign(mode: "shared") class SizeClassTable
```

### 示例：查询请求大小对应的尺寸类

```el
import { SizeClassTable } from "el:memory/allocation/paged-slab.el"
let table = SizeClassTable()
let index = table.classIndexFor(40)
if (index isnot nil_t) console.stdout.writeLine(table.slotUnitsFor(index))
```

## SizeClassTable.fits {#api-50bb424935d931036a83}

源码：`src/stdlib/memory/allocation/paged-slab.el:335` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/allocation/paged-slab.el#L335)

判断请求单位数是否落在池化尺寸类范围内。

```el-signature
fn fits(units: Number): Bool
```

**返回类型**：[`Bool`](../../language/values.md#api-3f0af31783849ef30c6e)

### 示例：检查请求大小是否可池化

```el
import { SizeClassTable } from "el:memory/allocation/paged-slab.el"
let table = SizeClassTable()
let pooled = table.fits(64)
```

## SizeClassTable.classIndexFor {#api-cb908ee3d62944f9e9f8}

源码：`src/stdlib/memory/allocation/paged-slab.el:348` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/allocation/paged-slab.el#L348)

返回能容纳请求单位数的最小尺寸类下标；超出池化上限或非法时返回 nil。

```el-signature
fn classIndexFor(units: Number): Number | nil_t
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4) | [`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

### 示例：查询最小尺寸类下标

```el
import { SizeClassTable } from "el:memory/allocation/paged-slab.el"
let table = SizeClassTable()
let index = table.classIndexFor(40)
```

## SizeClassTable.metrics {#api-2c4aca17f4956fdf4045}

源码：`src/stdlib/memory/allocation/paged-slab.el:370` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/allocation/paged-slab.el#L370)

返回指定尺寸类下标的预计算指标。

```el-signature
fn metrics(classIndex: Number): SizeClassMetrics
```

**返回类型**：[`SizeClassMetrics`](paged-slab.md#api-a7f2ad1cf440c827aba7)

### 示例：读取指定尺寸类指标

```el
import { SizeClassTable } from "el:memory/allocation/paged-slab.el"
let table = SizeClassTable()
let info = table.metrics(0)
```

## SizeClassTable.slotUnitsFor {#api-e3ab861d990c0d4e62f9}

源码：`src/stdlib/memory/allocation/paged-slab.el:383` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/allocation/paged-slab.el#L383)

返回指定尺寸类的槽宽（以地址单位计）。

```el-signature
fn slotUnitsFor(classIndex: Number): Number
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)

### 示例：查询尺寸类槽宽

```el
import { SizeClassTable } from "el:memory/allocation/paged-slab.el"
let table = SizeClassTable()
let slot = table.slotUnitsFor(0)
```

## SizeClassTable.roundingWaste {#api-fa24a2eb5922e9d44397}

源码：`src/stdlib/memory/allocation/paged-slab.el:394` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/allocation/paged-slab.el#L394)

返回给定请求落入指定尺寸类后的向上取整浪费单位数。

```el-signature
fn roundingWaste(units: Number, classIndex: Number): Number
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)

### 示例：计算向上取整浪费量

```el
import { SizeClassTable } from "el:memory/allocation/paged-slab.el"
let table = SizeClassTable()
let waste = table.roundingWaste(10, 0)
```

## DerivedAllocationSnapshot {#api-bda43d8301d98bfc2656}

源码：`src/stdlib/memory/allocation/paged-slab.el:410` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/allocation/paged-slab.el#L410)

零 RMW 派生分配计数器的不可变快照。

```el-signature
export @assign(mode: "copy") class DerivedAllocationSnapshot
```

### 示例：获取派生分配计数快照

```el
import { DerivedAllocationCounters } from "el:memory/allocation/paged-slab.el"
let counters = DerivedAllocationCounters()
counters.recordAllocation(64)
let snap = counters.snapshot()
let live = snap.liveUnits
```

## DerivedAllocationCounters {#api-580775f2f746c44814b3}

源码：`src/stdlib/memory/allocation/paged-slab.el:453` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/allocation/paged-slab.el#L453)

零 RMW 派生分配计数器：只维护单调累加的分配与释放计数，存活量由饱和减法实时派生。

```el-signature
export @assign(mode: "shared") class DerivedAllocationCounters
```

### 示例：记录分配并读取存活与峰值

```el
import { DerivedAllocationCounters } from "el:memory/allocation/paged-slab.el"
let counters = DerivedAllocationCounters()
counters.recordAllocation(64)
counters.recordRelease(64)
console.stdout.writeLine(counters.liveUnits, counters.peakLiveUnits)
```

## DerivedAllocationCounters.recordAllocation {#api-ac9bcded07f042e8d284}

源码：`src/stdlib/memory/allocation/paged-slab.el:484` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/allocation/paged-slab.el#L484)

记录一次分配并更新存活峰值，返回最新的累计分配单位数。

```el-signature
fn recordAllocation(units: Number, overhead: Number = 0): Number
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)

### 示例：记录分配事件

```el
import { DerivedAllocationCounters } from "el:memory/allocation/paged-slab.el"
let counters = DerivedAllocationCounters()
let total = counters.recordAllocation(64, 8)
```

## DerivedAllocationCounters.recordRelease {#api-2880224b1ef8851f9136}

源码：`src/stdlib/memory/allocation/paged-slab.el:505` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/allocation/paged-slab.el#L505)

记录一次释放；存活单位与开销均使用饱和减法避免下溢。

```el-signature
fn recordRelease(units: Number, overhead: Number = 0)
```

### 示例：记录释放事件

```el
import { DerivedAllocationCounters } from "el:memory/allocation/paged-slab.el"
let counters = DerivedAllocationCounters()
counters.recordAllocation(64)
counters.recordRelease(64)
```

## DerivedAllocationCounters.snapshot {#api-6f2875064f4ecba3712f}

源码：`src/stdlib/memory/allocation/paged-slab.el:521` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/allocation/paged-slab.el#L521)

返回当前计数与派生指标的副本快照。

```el-signature
fn snapshot(): DerivedAllocationSnapshot
```

**返回类型**：[`DerivedAllocationSnapshot`](paged-slab.md#api-bda43d8301d98bfc2656)

### 示例：生成当前计数快照

```el
import { DerivedAllocationCounters } from "el:memory/allocation/paged-slab.el"
let counters = DerivedAllocationCounters()
counters.recordAllocation(32)
let snap = counters.snapshot()
```

## DerivedAllocationCounters.reset {#api-f0a2ff8ebb3a4ff2b89b}

源码：`src/stdlib/memory/allocation/paged-slab.el:543` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/allocation/paged-slab.el#L543)

将全部单调计数、派生峰值和开销清零。

```el-signature
fn reset()
```

### 示例：重置分配计数器

```el
import { DerivedAllocationCounters } from "el:memory/allocation/paged-slab.el"
let counters = DerivedAllocationCounters()
counters.recordAllocation(32)
counters.reset()
```

## ByteIntervalSampler {#api-7b59a205162f36c25be6}

源码：`src/stdlib/memory/allocation/paged-slab.el:564` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/allocation/paged-slab.el#L564)

按累计分配单位间隔触发采样的无热路径分配采样器。

```el-signature
export @assign(mode: "shared") class ByteIntervalSampler
```

### 示例：每累计 1024 单位触发一次采样

```el
import { ByteIntervalSampler } from "el:memory/allocation/paged-slab.el"
let hits = 0
let sampler = ByteIntervalSampler(1024, fn(total: Number, count: Number) { hits = count })
sampler.observe(512)
sampler.observe(1024)
console.stdout.writeLine(hits)
```

## ByteIntervalSampler.observe {#api-a9065d7c30a8b5a1d641}

源码：`src/stdlib/memory/allocation/paged-slab.el:591` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/allocation/paged-slab.el#L591)

观察当前累计分配单位数；未达阈值时零分配直接返回 f，达到阈值时推进下一次阈值并触发回调。

```el-signature
fn observe(totalAllocatedUnits: Number, callback = nil): Bool
```

**返回类型**：[`Bool`](../../language/values.md#api-3f0af31783849ef30c6e)

### 示例：观察累计分配量并触发采样

```el
import { ByteIntervalSampler } from "el:memory/allocation/paged-slab.el"
let sampler = ByteIntervalSampler(1024)
let triggered = sampler.observe(1024)
```

## ByteIntervalSampler.reset {#api-0a1792e8c5923bbf67c8}

源码：`src/stdlib/memory/allocation/paged-slab.el:610` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/allocation/paged-slab.el#L610)

重置采样阈值与计数。

```el-signature
fn reset()
```

### 示例：重置采样器状态

```el
import { ByteIntervalSampler } from "el:memory/allocation/paged-slab.el"
let sampler = ByteIntervalSampler(1024)
sampler.observe(1024)
sampler.reset()
```

## SlabPageBackend {#api-9737e04bfbb3e20799e7}

源码：`src/stdlib/memory/allocation/paged-slab.el:624` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/allocation/paged-slab.el#L624)

页块生命周期后端协议，可由原生虚拟内存后端或内存测试池实现。

```el-signature
export @assign(mode: "shared") class SlabPageBackend
```

### 示例：通过后端协议操作页块

```el
import { InMemoryPageBackend, SlabPageBackend } from "el:memory/allocation/paged-slab.el"
let backend: SlabPageBackend = InMemoryPageBackend()
let chunkId = backend.reserveChunk(4096, 1024)
```

## InMemoryPageBackendStats {#api-70863aeb4eb9841e8964}

源码：`src/stdlib/memory/allocation/paged-slab.el:641` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/allocation/paged-slab.el#L641)

内存页块后端的保留、提交、去提交和大块统计快照。

```el-signature
export @assign(mode: "copy") class InMemoryPageBackendStats
```

### 示例：读取内存页块后端统计

```el
import { InMemoryPageBackend } from "el:memory/allocation/paged-slab.el"
let backend = InMemoryPageBackend()
let stats = backend.stats()
let committed = stats.committedPages
```

## InMemoryPageBackend {#api-66cbda75f95ab3865c18}

源码：`src/stdlib/memory/allocation/paged-slab.el:727` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/allocation/paged-slab.el#L727)

精确追踪保留块、按页提交/去提交和大块分配的内存页块后端，适用于测试、画像和自定义池。

```el-signature
export @assign(mode: "shared") class InMemoryPageBackend extends @shared SlabPageBackend
```

### 示例：使用内存页块后端观察提交与去提交

```el
import { InMemoryPageBackend, PagedSlabAllocator } from "el:memory/allocation/paged-slab.el"
let backend = InMemoryPageBackend()
let allocator = PagedSlabAllocator(backend)
let handle = allocator.allocate(64)
allocator.release(handle)
console.stdout.writeLine(backend.stats().committedPages)
allocator.close()
```

## SlabHandle {#api-6d117fc5229caac4d7d5}

源码：`src/stdlib/memory/allocation/paged-slab.el:893` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/allocation/paged-slab.el#L893)

分页 Slab 分配器返回的逻辑分配句柄，包含尺寸类、块/页/槽位置或大块标识。

```el-signature
export @assign(mode: "copy") class SlabHandle
```

### 示例：检查分配句柄属性并释放

```el
import { PagedSlabAllocator } from "el:memory/allocation/paged-slab.el"
let allocator = PagedSlabAllocator()
let handle = allocator.allocate(64)
let units = handle.allocatedUnits
allocator.release(handle)
allocator.close()
```

## PagedSlabStats {#api-e0f2c29ebf39edbe4daa}

源码：`src/stdlib/memory/allocation/paged-slab.el:969` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/allocation/paged-slab.el#L969)

分页 Slab 分配器的综合遥测快照，包含派生分配计数、页提交/去提交及大块旁路统计。

```el-signature
export @assign(mode: "copy") class PagedSlabStats
```

### 示例：读取分页 Slab 综合统计

```el
import { PagedSlabAllocator } from "el:memory/allocation/paged-slab.el"
let allocator = PagedSlabAllocator()
let stats = allocator.stats()
let pages = stats.committedPages
allocator.close()
```

## PagedSlabAllocator {#api-ebd6084b99c75448d5fe}

源码：`src/stdlib/memory/allocation/paged-slab.el:1115` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/allocation/paged-slab.el#L1115)

分页 Slab 分配器：按需提交块内单页，空页立即去提交归还物理提交量，大块绕过小对象页直接归还后端。

```el-signature
export @assign(mode: "shared") class PagedSlabAllocator
```

### 示例：分配、读取统计并释放

```el
import { PagedSlabAllocator } from "el:memory/allocation/paged-slab.el"
let allocator = PagedSlabAllocator()
try {
	let small = allocator.allocate(48)
	let large = allocator.allocate(8192)
	allocator.release(small)
	allocator.release(large)
	console.stdout.writeLine(allocator.stats().counters.liveBlocks)
} finally { allocator.close() }
```

## PagedSlabAllocator.allocate {#api-e5013f63e07386f5ddea}

源码：`src/stdlib/memory/allocation/paged-slab.el:1261` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/allocation/paged-slab.el#L1261)

分配指定地址单位数的槽位或大块；优先复用已提交页空槽，满页后按需提交新页，大块直接走后端。

```el-signature
fn allocate(units: Number): SlabHandle
```

**返回类型**：[`SlabHandle`](paged-slab.md#api-6d117fc5229caac4d7d5)

### 示例：分配内存槽位

```el
import { PagedSlabAllocator } from "el:memory/allocation/paged-slab.el"
let allocator = PagedSlabAllocator()
let handle = allocator.allocate(64)
allocator.release(handle)
allocator.close()
```

## PagedSlabAllocator.release {#api-1d8e5ea7c473818466a8}

源码：`src/stdlib/memory/allocation/paged-slab.el:1366` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/allocation/paged-slab.el#L1366)

释放由本分配器分配的句柄；空非首页立即去提交，整块清空时立即释放块，大块直接归还后端。

```el-signature
fn release(handle: SlabHandle): nil_t
```

**返回类型**：[`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

### 示例：释放已分配句柄

```el
import { PagedSlabAllocator } from "el:memory/allocation/paged-slab.el"
let allocator = PagedSlabAllocator()
let handle = allocator.allocate(64)
allocator.release(handle)
allocator.close()
```

## PagedSlabAllocator.stats {#api-1a69ef9a752ee5ee99f2}

源码：`src/stdlib/memory/allocation/paged-slab.el:1447` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/allocation/paged-slab.el#L1447)

返回当前分页 Slab 分配器的完整统计快照。

```el-signature
fn stats(): PagedSlabStats
```

**返回类型**：[`PagedSlabStats`](paged-slab.md#api-e0f2c29ebf39edbe4daa)

### 示例：获取分配器统计快照

```el
import { PagedSlabAllocator } from "el:memory/allocation/paged-slab.el"
let allocator = PagedSlabAllocator()
let snap = allocator.stats()
allocator.close()
```

## PagedSlabAllocator.close {#api-623074439fbc01b49cd9}

源码：`src/stdlib/memory/allocation/paged-slab.el:1478` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/allocation/paged-slab.el#L1478)

关闭分配器并向后端归还所有仍持有的页块与大块；可幂等重复调用。

```el-signature
fn close(): nil_t
```

**返回类型**：[`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

### 示例：关闭分配器并释放所有块

```el
import { PagedSlabAllocator } from "el:memory/allocation/paged-slab.el"
let allocator = PagedSlabAllocator()
allocator.close()
```
