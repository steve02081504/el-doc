# collections/arrays/representation-plan.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/collections.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 数组库级表示规划 {#api-d3bba4b5d26e918772b4}

源码：`src/stdlib/collections/arrays/representation-plan.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/representation-plan.el#L1)

实现 `Array` 的 `@representationPlan` 规划器与内部候选载体（`BoundedInlineArray`、`FixedHeapSlice`），
严格分离声明可写元素类型、当前内容事实与物理拆箱资格，并保持 `capacity` 可观察契约。

## BoundedInlineArray {#api-2d685ad943880a562d27}

源码：`src/stdlib/collections/arrays/representation-plan.el:119` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/representation-plan.el#L119)

有界内联数组内部载体类型工厂：派生自 `Array<element: element>`，固定容量上限 `max_length`，在上限内零堆扩容，跟踪当前 `count` 并保持 `capacity` 契约。

```el-signature
export @assign(mode: "shared") class BoundedInlineArray<element: type = any, max_length: NativeStorageSize = 0> extends @shared MutableArray<element: element>, @shared Addressable<element: element>
```

### 示例：预留三个数值槽位

```el
import { BoundedInlineArray } from "el:collections/arrays/representation-plan.el"
let Samples = BoundedInlineArray<Number, 3>
let samples = Samples(@[4, 7])
```

## FixedHeapSlice {#api-c25226f236de41623368}

源码：`src/stdlib/collections/arrays/representation-plan.el:232` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/representation-plan.el#L232)

初始化后长度不可变的堆切片内部载体类型工厂：派生自 `Array<element: element>`，省略可变 `capacity` 扩容元数据开销。

```el-signature
export @assign(mode: "shared") class FixedHeapSlice<element: type = any, fixed_length: Natural | nil_t = nil> extends @shared MutableArray<element: element>, @shared Addressable<element: element>
```

### 示例：保存一对坐标

```el
import { FixedHeapSlice } from "el:collections/arrays/representation-plan.el"
let PairStorage = FixedHeapSlice<Number, 2>
let point = PairStorage(@[3, 4])
```

## ArrayPlanInput {#api-99a13c6fb85254d7b499}

源码：`src/stdlib/collections/arrays/representation-plan.el:285` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/representation-plan.el#L285)

数组表示规划输入：分离声明可写元素类型、物理拆箱资格、容量观察状态与内联上界。

```el-signature
@assign(mode: "copy")
export class ArrayPlanInput
```

### 示例：为可观察容量的数组记录规划条件

```el
import { ArrayPlanInput } from "el:collections/arrays/representation-plan.el"
let request = ArrayPlanInput("samples", "Number", f, t, 4, Number)
```

## planArray {#api-c9dfcb69b8d0c5d4f20c}

源码：`src/stdlib/collections/arrays/representation-plan.el:418` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/representation-plan.el#L418)

`Array` 的库级表示规划器：独立判定派生自 `Array<element: element>` 的容器内部载体
（`StaticArray`/`BoundedInlineArray`/`FixedHeapSlice`/`DynamicArray`）与元素物理存储编码（连续拆箱 vs 装箱覆盖）。

```el-signature
@representationPlan(for: Array)
export fn planArray(input: ArrayPlanInput, facts: FactQuery, element: type = any): RepresentationPlan
```

**返回类型**：[`RepresentationPlan`](../../language/representation-plan.md#api-fa6457ad3cb2a816995f)

### 示例：使用调用方的事实查询规划数组

```el
// @external sampleFacts: FactQuery
import { FactQuery } from "el:language/representation-plan.el"
import { ArrayPlanInput, planArray } from "el:collections/arrays/representation-plan.el"
let request = ArrayPlanInput("samples", "Number", f, t, 4, Number)
let plan = planArray(request, sampleFacts, Number)
```
