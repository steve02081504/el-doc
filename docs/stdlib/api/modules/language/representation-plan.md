# language/representation-plan.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/language.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 表示规划与事实查询协议 {#api-49ffd5b1a9b847539a94}

源码：`src/stdlib/language/representation-plan.el:4` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/language/representation-plan.el#L4)

定义进制原生的只读事实查询接口（FactQuery）与受检库级表示规划记录（RepresentationPlan）。

## ProofStatus {#api-c4cfd14fbc7d22834f63}

源码：`src/stdlib/language/representation-plan.el:14` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/language/representation-plan.el#L14)

`FactQuery.proves` 的六态证明结果分类。

```el-signature
export enum ProofStatus
```

### 示例：识别已找到的反例

```el
// @external checkResult: ProofResult
import { ProofResult, ProofStatus } from "el:language/representation-plan.el"
let refuted = checkResult.status == ProofStatus.Counterexample
```

## BoundsStatus {#api-de155c05933179717989}

源码：`src/stdlib/language/representation-plan.el:30` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/language/representation-plan.el#L30)

`FactQuery.bounds` 的五态值域结果分类。

```el-signature
export enum BoundsStatus
```

### 示例：辨别无界与尚未确定的范围

```el
// @external rangeResult: BoundsResult
import { BoundsResult, BoundsStatus } from "el:language/representation-plan.el"
let unbounded = rangeResult.status == BoundsStatus.Unbounded
```

## FactLayer {#api-0aab48c883fa7bf922ad}

源码：`src/stdlib/language/representation-plan.el:44` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/language/representation-plan.el#L44)

`@factRule` 显式标注的事实分层：逻辑事实（Logical）、经受检桥接得到的事实（Bridged）和运行期事实（Runtime）。

```el-signature
export enum FactLayer
```

### 示例：选择经桥接运输的事实层

```el
import { FactLayer } from "el:language/representation-plan.el"
let layer: FactLayer = .Bridged
```

## UsageLocation {#api-f707bf72cdce69a0aac7}

源码：`src/stdlib/language/representation-plan.el:56` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/language/representation-plan.el#L56)

表示规划器可观察的存储与 ABI 位置分类。

```el-signature
export enum UsageLocation
```

### 示例：描述跨外部调用边界的值

```el
import { UsageLocation } from "el:language/representation-plan.el"
let location = UsageLocation.ForeignAbi
```

## UsageContext {#api-139c26b7767bc544f586}

源码：`src/stdlib/language/representation-plan.el:71` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/language/representation-plan.el#L71)

表示规划器可观察的上下文位置与用途分类。

```el-signature
@assign(mode: "copy")
export class UsageContext
```

### 示例：判断数组元素是否属于紧凑存储位置

```el
import { UsageContext, UsageLocation } from "el:language/representation-plan.el"
let usage = UsageContext(UsageLocation.ArrayElement)
let compact = usage.isCompactStorage()
```

## ProofResult {#api-60926dc68b521b1ebfb4}

源码：`src/stdlib/language/representation-plan.el:115` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/language/representation-plan.el#L115)

携带证明状态与溯源/反例/取消说明的只读证明结果记录。

```el-signature
@assign(mode: "copy")
export class ProofResult
```

### 示例：保留无法证明的原因

```el
import { ProofResult, ProofStatus } from "el:language/representation-plan.el"
let result = ProofResult(ProofStatus.Unknown, reason: "missing lower bound")
```

## BoundsResult {#api-3fe77999c181c86548be}

源码：`src/stdlib/language/representation-plan.el:138` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/language/representation-plan.el#L138)

携带区间状态、端点闭开性与溯源说明的只读值域结果记录。

```el-signature
@assign(mode: "copy")
export class BoundsResult
```

### 示例：记录闭区间的两个端点

```el
import { BoundsResult, BoundsStatus } from "el:language/representation-plan.el"
let interval = BoundsResult(BoundsStatus.Bounded, -3, 5, t, t)
```

## AffineDecomposition {#api-2aae7e99506eb13603d5}

源码：`src/stdlib/language/representation-plan.el:167` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/language/representation-plan.el#L167)

常量系数仿射编码 `x = a * scale + bias` 的商范围分解描述（不假设特定进制或位宽）。

```el-signature
@assign(mode: "copy")
export class AffineDecomposition
```

### 示例：描述从 1 到 9 的奇数序列

```el
import { AffineDecomposition } from "el:language/representation-plan.el"
let odds = AffineDecomposition(scale: 2, bias: 1, quotient_min: 0, quotient_max: 4)
```

## FactKind {#api-1372a59e87c688e05b9d}

源码：`src/stdlib/language/representation-plan.el:188` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/language/representation-plan.el#L188)

单个快照内的事实种类。请求的参数随事实传递，显示名不参与类型判定。

```el-signature
export enum FactKind
```

### 示例：选择针对所有写入的检查

```el
import { FactKind } from "el:language/representation-plan.el"
let predicate = FactKind.AllWritesSatisfy
```

## FactQuery {#api-599fae30004a46f844cd}

源码：`src/stdlib/language/representation-plan.el:248` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/language/representation-plan.el#L248)

带阶段与作用域限制的只读事实查询能力；不可逃逸、不可持久化、不可修改编译器状态。

```el-signature
export interface FactQuery
```

### 示例：查询给定颜色的红色通道范围

```el
import { FactQuery } from "el:language/representation-plan.el"
fn redBounds(query: FactQuery) { return query.bounds("color", "r") }
```

## RepresentationPlan {#api-fa6457ad3cb2a816995f}

源码：`src/stdlib/language/representation-plan.el:481` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/language/representation-plan.el#L481)

由 `@representationPlan` 提供者产出的受检表示规划协议记录，供编译器独立核验。
storageType、computationType、operationBridges 与其余说明文字用于展示，不授予转换或替换运算的权限。

```el-signature
@assign(mode: "shared")
export class RepresentationPlan
```

### 示例：分别指定语义类型和运算类型

```el
import { RepresentationPlan } from "el:language/representation-plan.el"
let plan = RepresentationPlan(semanticType: Number, computationType: Number)
```
