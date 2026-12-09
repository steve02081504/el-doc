# neural-networks/text/elm-training.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/neural-networks.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 确定性 ELM 量化参数训练与码长评估 {#api-a831b583cf04cefef8bf}

源码：`src/stdlib/neural-networks/text/elm-training.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/neural-networks/text/elm-training.el#L1)



## ElmTrainingOptions {#api-a1442d0c0bb18ab48cf3}

源码：`src/stdlib/neural-networks/text/elm-training.el:24` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/neural-networks/text/elm-training.el#L24)

设置 ELM 训练的候选提案数、可选步长、随机种子与词表额度；不指定基础词表额度时不刷新词表。

```el-signature
export @assign(mode: "shared") class ElmTrainingOptions
```

### 示例：为搜索设定提案数和可复现种子

```el
import { ElmTrainingOptions } from "el:neural-networks/text/elm-training.el"
let options = ElmTrainingOptions(8, seed: 2)
console.stdout.writeLine(options.proposals)
```

## elmEvaluate {#api-a9e1f3d5ec48e670605d}

源码：`src/stdlib/neural-networks/text/elm-training.el:148` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/neural-networks/text/elm-training.el#L148)

像独立的来源归档那样，用全新的自适应会话评估每条原始地址单元记录。
编码单元按实际 codec 载荷计数。

```el-signature
export fn elmEvaluate(profile: AdaptiveRadixProfile, parameters: ElmParameters | nil_t, borrow records: Number[][]): ElmCorpusScore
```

**返回类型**：[`ElmCorpusScore`](../../../types.md#api-ae80509bdb5c58d0810f)

### 示例：核对两段二进制地址单元的输入总数

```el
import { AdaptiveRadixProfile } from "el:neural-networks/text/adaptive-profile.el"
import { elmEvaluate } from "el:neural-networks/text/elm-training.el"
let records: Number[][] = @[@[0, 0, 1], @[1, 0]]
let score = elmEvaluate(AdaptiveRadixProfile(2, 1), nil, records)
console.stdout.writeLine(score.inputUnits)
```

## elmRankModels {#api-15f3f84092ae78571b4b}

源码：`src/stdlib/neural-networks/text/elm-training.el:199` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/neural-networks/text/elm-training.el#L199)

在同一份留出集上按编码载荷、估算码长依次排名，保留前三个不同模型。
调用方在训练语料更新时传入 corpusChanged。词表变更也会开始新一轮排名。

```el-signature
export fn elmRankModels(profile: AdaptiveRadixProfile, borrow current: ElmParameters[], candidate: ElmParameters, borrow heldOut: Number[][], corpusChanged: Bool = f): ElmParameters[]
```

**返回类型**：[`ElmParameters`](../../../types.md#api-b68e416916c28abfe6a0)[]

### 示例：只在同一留出集上比较两个候选

```el
import { AdaptiveRadixProfile } from "el:neural-networks/text/adaptive-profile.el"
import { elmZeroParameters } from "el:neural-networks/text/elm-predictor.el"
import { elmInitialize, elmRankModels } from "el:neural-networks/text/elm-training.el"
let profile = AdaptiveRadixProfile(2, 1)
let heldOut: Number[][] = @[@[0, 0, 1], @[1, 0]]
let ranked = elmRankModels(profile, @[elmZeroParameters(profile)], elmInitialize(profile, 1), heldOut)
console.stdout.writeLine(ranked.count)
```

## elmInitialize {#api-09c04b7152455a6dc29c}

源码：`src/stdlib/neural-networks/text/elm-training.el:254` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/neural-networks/text/elm-training.el#L254)

用于拟合的可复现非零初始化。
未拟合的 codec 可以独立选择零参数，用于冷启动通信。

```el-signature
export fn elmInitialize(profile: AdaptiveRadixProfile, width: Number, seed: Number = 1): ElmParameters
```

**返回类型**：[`ElmParameters`](../../../types.md#api-b68e416916c28abfe6a0)

### 示例：用确定的种子初始化两个状态分量

```el
import { AdaptiveRadixProfile } from "el:neural-networks/text/adaptive-profile.el"
import { elmInitialize } from "el:neural-networks/text/elm-training.el"
let parameters = elmInitialize(AdaptiveRadixProfile(3, 1), 2, seed: 13)
console.stdout.writeLine(parameters.embedding().count)
```

## elmTrain {#api-c6e3a30cf8a119cbbe36}

源码：`src/stdlib/neural-networks/text/elm-training.el:351` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/neural-networks/text/elm-training.el#L351)

拟合精确量化推断模型。
交替使用联合与单独扰动，使训练能离开零模型并精化参数。
只有训练记录参与选择参数。
在端点处为留出集评分。

```el-signature
export fn elmTrain(profile: AdaptiveRadixProfile, initial: ElmParameters, borrow training: Number[][], borrow heldOut: Number[][], options: ElmTrainingOptions): ElmTrainingResult
```

**返回类型**：[`ElmTrainingResult`](../../../types.md#api-039bf60d4fdfbb9b45ed)

### 示例：在一段记录上拟合并单独评估留出集

```el
import { AdaptiveRadixProfile } from "el:neural-networks/text/adaptive-profile.el"
import { elmZeroParameters } from "el:neural-networks/text/elm-predictor.el"
import { ElmTrainingOptions, elmTrain } from "el:neural-networks/text/elm-training.el"
let profile = AdaptiveRadixProfile(2, 1)
let training: Number[][] = @[@[0, 0, 0, 1]]
let heldOut: Number[][] = @[@[1, 0]]
let fit = elmTrain(profile, elmZeroParameters(profile), training, heldOut, ElmTrainingOptions(5, 2))
console.stdout.writeLine(fit.trainedHeldOut.inputUnits)
```

## elmTrainStages {#api-86b0bd655e337c135d54}

源码：`src/stdlib/neural-networks/text/elm-training.el:382` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/neural-networks/text/elm-training.el#L382)

按调用方给出的顺序接受前置层。
每一层从前一层的权重开始，并在自己独立的记录上为提议评分。
提议 seed 只影响参数搜索。
可选的整语料精化在最后一层之后进行。
报告完整的训练与留出集端点。

```el-signature
export fn elmTrainStages(profile: AdaptiveRadixProfile, initial: ElmParameters, borrow stages: Number[][][], borrow heldOut: Number[][], options: ElmTrainingOptions, refinement: ElmTrainingOptions | nil_t = nil): ElmTrainingResult
```

**返回类型**：[`ElmTrainingResult`](../../../types.md#api-039bf60d4fdfbb9b45ed)

### 示例：先拟合前置记录，再拟合依赖记录

```el
import { AdaptiveRadixProfile } from "el:neural-networks/text/adaptive-profile.el"
import { elmZeroParameters } from "el:neural-networks/text/elm-predictor.el"
import { ElmTrainingOptions, elmTrainStages } from "el:neural-networks/text/elm-training.el"
let profile = AdaptiveRadixProfile(2, 1)
let first: Number[] = @[0, 0, 0, 0]
let second: Number[] = @[0, 0, 0, 1]
let heldOut: Number[][] = @[@[1, 1, 0, 1]]
let fit = elmTrainStages(profile, elmZeroParameters(profile), @[@[first], @[second]], heldOut, ElmTrainingOptions(5, 2))
console.stdout.writeLine(fit.trainedTraining.inputUnits)
```
