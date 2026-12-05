# game/chip-memory.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/game.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 成员总览

- [PagedMemory.snapshot](#api-0a703c59219b03b60f58)
- [PagedMemory.writeBytes](#api-27a70f8227013f0d6019)

## 稀疏芯片存储 {#api-cdcd61d5b8b0190ff79c}

源码：`src/stdlib/game/chip-memory.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/chip-memory.el#L1)

提供精确的逻辑字节地址、页级写时复制和内存快照。

## PagedMemory {#api-88c193a077805bfc0809}

源码：`src/stdlib/game/chip-memory.el:113` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/chip-memory.el#L113)

字节寻址的稀疏内存。调用者按器件的时序串行访问同一实例。

```el-signature
export @assign(mode: "shared") class PagedMemory
```

### 示例：读取尚未写过的地址

```el
import { PagedMemory } from "el:game/chip-memory.el"
let memory = PagedMemory(16, 173)
let initialByte = memory.read(4)
```

## PagedMemory.snapshot {#api-0a703c59219b03b60f58}

源码：`src/stdlib/game/chip-memory.el:147` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/chip-memory.el#L147)

保留当前页表根，两个实例可各自继续写入。

```el-signature
fn snapshot(): PagedMemory
```

**返回类型**：[`PagedMemory`](chip-memory.md#api-88c193a077805bfc0809)

### 示例：保留写入前的页表

```el
import { PagedMemory } from "el:game/chip-memory.el"
let memory = PagedMemory(16, 173)
let before = memory.snapshot()
memory.writeBytes(4, @[65])
let original = before.read(4)
```

## PagedMemory.writeBytes {#api-27a70f8227013f0d6019}

源码：`src/stdlib/game/chip-memory.el:193` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/chip-memory.el#L193)

先构造候选根，成功后一次发布全部写入。

```el-signature
fn writeBytes(address: Number, borrow values: Number[])
```

### 示例：连续写入两个地址

```el
import { PagedMemory } from "el:game/chip-memory.el"
let memory = PagedMemory(16, 173)
memory.writeBytes(4, @[65, 66])
let bytes = memory.readBytes(4, 2)
```

## ClockedMemoryWrite {#api-d0f7e8001fe8577ef21a}

源码：`src/stdlib/game/chip-memory.el:234` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/chip-memory.el#L234)

一次边沿采样的写请求。字节下标零对应最低地址。

```el-signature
export @assign(mode: "shared") class ClockedMemoryWrite
```

### 示例：只写入低地址字节

```el
import { ClockedMemoryWrite } from "el:game/chip-memory.el"
let request = ClockedMemoryWrite(4, @[65, 66], @[t, f])
```

## ClockedPagedMemory {#api-560698af58b41d1c8860}

源码：`src/stdlib/game/chip-memory.el:290` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/chip-memory.el#L290)

单所有者的同步存储器。采样边沿读取提交前页表，成功后一次发布读回、写入和时钟。

```el-signature
export @assign(mode: "shared") class ClockedPagedMemory
```

### 示例：创建双字节宽的同步存储器

```el
import { PagedMemory, ClockedPagedMemory } from "el:game/chip-memory.el"
let device = ClockedPagedMemory(PagedMemory(16, 0), 2)
```

## ClockedCircuitMemory {#api-0de08e61f7a705256047}

源码：`src/stdlib/game/chip-memory.el:367` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/chip-memory.el#L367)

两个设备采样调用方提供的端口，并在单一串行所有者下共同发布。

```el-signature
export @assign(mode: "shared") class ClockedCircuitMemory
```

### 示例：连接调用方传入的总线计划

```el
// @external busPlan: ClockedBusCircuit, initialLines: Bool[][]
import { ClockedCircuitMemory, PagedMemory } from "el:game/chip-memory.el"
import { ClockedBusCircuit } from "el:game/circuit-buses.el"
let device = ClockedCircuitMemory(busPlan, initialLines, PagedMemory(16, 0), 2)
```
