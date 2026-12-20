# game/deformable-contact.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/game.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 成员总览

- [DeformableImpact.apply](#api-00515eba52fadb604898)

## CPU 可变形网格接触 {#api-581ea474dcf1a13fc97c}

源码：`src/stdlib/game/deformable-contact.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/deformable-contact.el#L1)

处理可变形网格的初始重叠和接触响应。

## recoverInitialDeformableOverlap {#api-fb66fa3ccbc1571dc4de}

源码：`src/stdlib/game/deformable-contact.el:705` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/deformable-contact.el#L705)

对闭合且单元保持定向的体积执行初始深重叠位置修正。没有适用接触时返回 nil。

```el-signature
export fn recoverInitialDeformableOverlap(shell: DeformableSpec, shellPositions: Vec3[], shellMasses: Number[], volume: DeformableSpec, volumePositions: Vec3[], volumeMasses: Number[], priorShell: Vec3[] | nil_t = nil, priorVolume: Vec3[] | nil_t = nil): DeformableContactResult | nil_t
```

**返回类型**：[`DeformableContactResult`](../../types.md#api-4b3665ea9030b88a20de) | [`nil_t`](../language/values.md#api-86357ad50ef0535f6333)

### 示例：校正调用方给出的初始深重叠

```el
// @external clothSpec: DeformableSpec, volumeSpec: DeformableSpec
// @external clothNext: Vec3[], volumeNext: Vec3[], clothWeights: Number[], volumeWeights: Number[]
import { recoverInitialDeformableOverlap } from "el:game/deformable-contact.el"
import { DeformableSpec } from "el:game/deformable.el"
import { Vec3 } from "el:game/geometry-3d.el"
let corrected = recoverInitialDeformableOverlap(clothSpec, clothNext, clothWeights, volumeSpec, volumeNext, volumeWeights)
```

## solveDeformableMaterial {#api-ea25f739302f387e9b64}

源码：`src/stdlib/game/deformable-contact.el:780` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/deformable-contact.el#L780)

对单个可变形网格的预测位置应用材料约束，返回独立的位置数组。

```el-signature
export fn solveDeformableMaterial(spec: DeformableSpec, prediction: Vec3[], inverseMasses: Number[], timeStep: Number, iterations: Number): Vec3[]
```

**返回类型**：[`Vec3`](../geometry/vector-3d.md#api-eeac39eabda6a59469ff)[]

### 示例：校正调用方预测的布料位置

```el
// @external clothSpec: DeformableSpec, clothNext: Vec3[], clothWeights: Number[]
import { solveDeformableMaterial } from "el:game/deformable-contact.el"
import { DeformableSpec } from "el:game/deformable.el"
import { Vec3 } from "el:game/geometry-3d.el"
let corrected = solveDeformableMaterial(clothSpec, clothNext, clothWeights, 1 / 60, 4)
```

## DeformableImpact {#api-4e959c6d229ee586b649}

源码：`src/stdlib/game/deformable-contact.el:874` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/deformable-contact.el#L874)

一对布料与体积软体在给定线性运动段上的首次刚性接触。

```el-signature
export @assign(mode: "shared") @readonly(fields: t) class DeformableImpact
```

### 示例：读取调用方查得的接触时刻

```el
// @external nextImpact: DeformableImpact
import { DeformableImpact } from "el:game/deformable-contact.el"
let arrival = nextImpact.time
```

## DeformableImpact.apply {#api-00515eba52fadb604898}

源码：`src/stdlib/game/deformable-contact.el:904` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/deformable-contact.el#L904)

用双方已有的等尺度运动量施加接触冲量，返回是否修改了运动。

```el-signature
fn apply(shellMotion: Vec3[], shellInverseMasses: Number[], volumeMotion: Vec3[], volumeInverseMasses: Number[], normalTolerance: Number = 0): Bool
```

**返回类型**：[`Bool`](../language/values.md#api-3f0af31783849ef30c6e)

### 示例：为双方施加查得的接触冲量

```el
// @external clothSpec: DeformableSpec, volumeSpec: DeformableSpec
// @external clothBefore: Vec3[], clothNext: Vec3[], volumeBefore: Vec3[], volumeNext: Vec3[]
// @external clothVelocity: Vec3[], volumeVelocity: Vec3[]
// @external clothWeights: Number[], volumeWeights: Number[]
import { DeformableImpact, findDeformableImpact } from "el:game/deformable-contact.el"
import { DeformableSpec } from "el:game/deformable.el"
import { Vec3 } from "el:game/geometry-3d.el"
let nextImpact = findDeformableImpact(
	clothSpec, clothBefore, clothNext, clothWeights, volumeSpec, volumeBefore, volumeNext, volumeWeights
)
if (nextImpact is DeformableImpact) {
	let impact: DeformableImpact = nextImpact
	let changed = impact.apply(clothVelocity, clothWeights, volumeVelocity, volumeWeights)
}
```

## findDeformableImpact {#api-e1645b9b2888419a68c9}

源码：`src/stdlib/game/deformable-contact.el:933` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/deformable-contact.el#L933)

查询首个可施加冲量的扫掠事件，预测位置和子步起点保持原值。
给出不确定区间集合时也检查厚度入口和终点，并登记未判定区间的归一化时间下界。
额外扫掠余量用于保守包围曲线轨迹与弦的偏差。

```el-signature
export fn findDeformableImpact(shell: DeformableSpec, shellPrevious: Vec3[], shellPrediction: Vec3[], shellInverseMasses: Number[], volume: DeformableSpec, volumePrevious: Vec3[], volumePrediction: Vec3[], volumeInverseMasses: Number[], uncertainTimes: Number[] | nil_t = nil, normalTolerance: Number = 0, sweepPadding: Number = 0): DeformableImpact | nil_t
```

**返回类型**：[`DeformableImpact`](deformable-contact.md#api-4e959c6d229ee586b649) | [`nil_t`](../language/values.md#api-86357ad50ef0535f6333)

### 示例：查询给定子步的首次接触

```el
// @external clothSpec: DeformableSpec, volumeSpec: DeformableSpec
// @external clothNext: Vec3[], volumeNext: Vec3[], clothWeights: Number[], volumeWeights: Number[]
// @external clothBefore: Vec3[], volumeBefore: Vec3[]
import { findDeformableImpact } from "el:game/deformable-contact.el"
import { DeformableSpec } from "el:game/deformable.el"
import { Vec3 } from "el:game/geometry-3d.el"
let impact = findDeformableImpact(clothSpec, clothBefore, clothNext, clothWeights, volumeSpec, volumeBefore, volumeNext, volumeWeights)
```

## DeformableContactState {#api-4c7966c659195c31dc9b}

源码：`src/stdlib/game/deformable-contact.el:966` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/deformable-contact.el#L966)

同一个网格在当前子步的输入。求解器只读这些数组，结果使用独立的位置数组。

```el-signature
export @assign(mode: "shared") class DeformableContactState
```

### 示例：为三个顶点提供预测位置和逆质量

```el
// @external shell: DeformableSpec, positions: Vec3[]
let state = DeformableContactState(shell, positions, @[1, 1, 1])
```

## solveDeformableContact {#api-7362a0c0ee49d777979d}

源码：`src/stdlib/game/deformable-contact.el:1017` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/deformable-contact.el#L1017)

对同一子步的世界坐标预测位置求解布料与体积软体接触。零逆质量固定顶点。
返回独立数组，保持各自静止网格的顶点顺序。接触柔度使用子步秒数换算。
可同时传入双方子步起点，保留布面侧向，检查线性顶点运动的点–面与边–边穿越，并用相对位移计算切向摩擦。
启用材料求解后，每轮先投影双方的材料约束，再投影接触。
刚性接触可在首个扫掠时刻修正剩余运动，并返回按完整子步计的等效位移。
关闭扫掠检测时，子步起点仍用于计算布面侧向与接触摩擦。
深重叠恢复仅对具有闭合拓扑边界及全体定向一致单元的体积启用。

```el-signature
export fn solveDeformableContact(shellState: DeformableContactState, volumeState: DeformableContactState, timeStep: Number, options: DeformableContactOptions = DeformableContactOptions()): DeformableContactResult
```

**返回类型**：[`DeformableContactResult`](../../types.md#api-4b3665ea9030b88a20de)

### 示例：求解调用方预测的布料与软体接触

```el
// @external clothSpec: DeformableSpec, volumeSpec: DeformableSpec
// @external clothNext: Vec3[], volumeNext: Vec3[], clothWeights: Number[], volumeWeights: Number[]
import { DeformableContactState, solveDeformableContact } from "el:game/deformable-contact.el"
import { DeformableSpec } from "el:game/deformable.el"
import { Vec3 } from "el:game/geometry-3d.el"
let cloth = DeformableContactState(clothSpec, clothNext, clothWeights)
let volume = DeformableContactState(volumeSpec, volumeNext, volumeWeights)
let solved = solveDeformableContact(cloth, volume, 1 / 60)
```
