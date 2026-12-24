# neural-networks/precision/index.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/neural-networks.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 混合精度训练与缩放 {#api-df3a3c2c2582926fbeb2}

源码：`src/stdlib/neural-networks/precision/index.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/neural-networks/precision/index.el#L1)

管理主机与计算精度的模型绑定、损失缩放器及张量精度转换策略。

## PrecisionPolicy {#api-d5d4cbd0046b25f173e7}

源码：`src/stdlib/neural-networks/precision/index.el:29` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/neural-networks/precision/index.el#L29)

描述混合精度训练中主参数、计算、累加与统计所采用的逻辑浮点格式。

```el-signature
export @assign(mode: "copy") class PrecisionPolicy
```

### 示例：创建默认混合精度策略

```el
import { PrecisionPolicy } from "el:neural-networks/index.el"
let policy = PrecisionPolicy()
```

## GradScaler {#api-a45c1b7b44c416e084fb}

源码：`src/stdlib/neural-networks/precision/index.el:86` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/neural-networks/precision/index.el#L86)

管理混合精度训练的动态损失缩放与非有限梯度跳过状态。

```el-signature
export @assign(mode: "copy") class GradScaler
```

### 示例：创建指定初始倍率的梯度缩放器

```el
import { GradScaler } from "el:neural-networks/index.el"
let scaler = GradScaler(scale: 4, growth: 2, backoff: 0.5, interval: 2)
```

## MixedPrecision {#api-6111898949d7e17475cd}

源码：`src/stdlib/neural-networks/precision/index.el:200` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/neural-networks/precision/index.el#L200)

为主机 Sequential 模型创建独占的计算副本。step 自动维护缩放状态，valueAndGrad 只计算未缩放的损失与梯度。

```el-signature
export fn MixedPrecision(master, optimizer, computeElement: type = nativeTensorElement(NativeComputeFloat), scaler: GradScaler = GradScaler())
```

**参数**：master 主机侧主参数模型（Sequential）。

**参数**：optimizer 用于提交主参数更新的优化器。

**参数**：computeElement 计算副本使用的元素类型，默认取目标原生计算浮点类型。

**参数**：scaler 控制损失缩放与步长恢复的 GradScaler 值。

**返回值**：绑定主模型与计算副本的混合精度训练会话。

### 示例：为主机模型创建混合精度训练会话

```el
import { DitFloat } from "el:number/index.el"
import { Sequential, Linear, SGD, MixedPrecision, GradScaler } from "el:neural-networks/index.el"
let Wide = DitFloat<fraction_dits: 52, exponent_dits: 11, exponent_bias: 1023>
let Compute = DitFloat<fraction_dits: 23, exponent_dits: 8, exponent_bias: 127>
let master = Sequential<element: Wide>(@[Linear(1, 1)])
let training = MixedPrecision(master, SGD(0.01), Compute, GradScaler(scale: 4))
```

## bindMixedPrecision {#api-1c76a57479af3ed008f2}

源码：`src/stdlib/neural-networks/precision/index.el:244` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/neural-networks/precision/index.el#L244)

显式绑定独占工作模型和 toCompute、toMaster 转换。传入 readStatus 时只读设备有限性标量，否则通过 readHost 检查梯度。

```el-signature
export fn bindMixedPrecision(master, optimizer, compute, policy: PrecisionPolicy, transfers, scaler: GradScaler = GradScaler(), accumulator = nil, toStatistics = nil, readHost = value => value, readStatus = nil)
```

**参数**：master 主机侧主参数模型。

**参数**：optimizer 用于提交主参数更新的优化器。

**参数**：compute 独占的计算工作模型，不能与 master 为同一实例。

**参数**：policy 描述主参数、计算、累加与统计精度的 PrecisionPolicy。

**参数**：transfers 提供 toCompute 与 toMaster 转换方法的对象。

**参数**：scaler 控制损失缩放与步长恢复的 GradScaler 值。

**参数**：accumulator 可选的宽精度梯度累加器。

**参数**：toStatistics 可选的统计缓冲区转换回调。

**参数**：readHost 将梯度读回主机以检查有限性的回调。

**参数**：readStatus 可选的设备侧有限性标量读取回调。

**返回值**：绑定主模型与自定义计算副本的混合精度训练会话。

### 示例：显式绑定自定义计算副本与传输对象

```el
import { DitFloat } from "el:number/index.el"
import { Sequential, Linear, SGD, PrecisionPolicy, castTensor, bindMixedPrecision } from "el:neural-networks/index.el"
let Wide = DitFloat<fraction_dits: 52, exponent_dits: 11, exponent_bias: 1023>
let Compute = DitFloat<fraction_dits: 23, exponent_dits: 8, exponent_bias: 127>
let master = Sequential<element: Wide>(@[Linear(1, 1)])
let compute = Sequential<element: Compute>(master.layers())
@assign(mode: "copy")
class Transfers {
	fn toCompute(value) { return castTensor(value, Compute) }
	fn toMaster(value) { return castTensor(value, Wide) }
}
let training = bindMixedPrecision(master, SGD(0.01), compute, PrecisionPolicy(), Transfers())
```
