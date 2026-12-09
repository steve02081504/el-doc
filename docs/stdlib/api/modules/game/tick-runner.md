# game/tick-runner.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/game.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 成员总览

- [GameRunner.frame](#api-301c16cce4595bc29ab3)
- [GameRunner.compareReplay](#api-fdc7c6b3ec6eac5750d1)
- [GameRunner.deliverOne](#api-dbd567433efbe3a04bb2)

## 游戏固定步进 {#api-c396b806af9571e95bc0}

源码：`src/stdlib/game/tick-runner.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/tick-runner.el#L1)

运行固定步长的游戏逻辑并记录可回放的提交。

## GameRunner {#api-1140191ac02e3a70c511}

源码：`src/stdlib/game/tick-runner.el:53` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/tick-runner.el#L53)

建立游戏步进器的类型。步进器串行调用步进函数，并保存每次提交的记录。

```el-signature
export fn GameRunner(state: type, action: type, effect: type): type
```

**返回类型**：[`type`](../../../../reference/language/types.md)

### 示例：指定状态、动作和效果类型

```el
import { GameRunner } from "el:game/step.el"
let Runner: type = GameRunner(Text, Text, Text)
```

## GameRunner.frame {#api-301c16cce4595bc29ab3}

源码：`src/stdlib/game/tick-runner.el:133` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/tick-runner.el#L133)

从独立的提交快照生成一帧。绘制回调可以接收窗口或离屏目标。

```el-signature
fn frame(request, draw)
```

### 示例：从现有步进器生成窗口帧

```el
// @external exampleMakeRunner: fn(): GameRunner<state: Text, action: Text, effect: Text>
import { GameRunner } from "el:game/step.el"
let runner: GameRunner<state: Text, action: Text, effect: Text> = exampleMakeRunner()
let frame = runner.frame("window", (state: Text, target: Text) => state + target)
```

## GameRunner.compareReplay {#api-fdc7c6b3ec6eac5750d1}

源码：`src/stdlib/game/tick-runner.el:250` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/tick-runner.el#L250)

重放已记录的输入并比较结果。重放期间不会调用效果接收器。

```el-signature
fn compareReplay(candidate: fn(state, Input[], GameTick): StepResult, initial: state): GameReplayDifference | nil_t
```

**返回类型**：[`GameReplayDifference`](../../types.md#api-2e1ae9000467fae668ae) | [`nil_t`](../language/values.md#api-86357ad50ef0535f6333)

### 示例：用候选步进函数核对已有记录

```el
// @external exampleMakeRunner: fn(): GameRunner<state: Text, action: Text, effect: Text>
// @external exampleStep: fn(Text, TimedGameInput<Text>[], GameTick): GameStepResult<Text, Text>
import { GameRunner } from "el:game/step.el"
let runner: GameRunner<state: Text, action: Text, effect: Text> = exampleMakeRunner()
let difference = runner.compareReplay(exampleStep, "")
```

## GameRunner.deliverOne {#api-dbd567433efbe3a04bb2}

源码：`src/stdlib/game/tick-runner.el:283` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/tick-runner.el#L283)

尝试交付一项效果。接收器抛错或未确认时保留该效果，等调用方显式协调。

```el-signature
fn deliverOne(send: fn(GameEffectId, effect): Bool): GameDeliveryReceipt
```

**返回类型**：[`GameDeliveryReceipt`](../../types.md#api-97c4ba4f9f347c56f244)

### 示例：尝试交付下一项已提交效果

```el
// @external exampleMakeRunner: fn(): GameRunner<state: Text, action: Text, effect: Text>
// @external exampleSend: fn(GameEffectId, Text): Bool
import { GameRunner } from "el:game/step.el"
let runner: GameRunner<state: Text, action: Text, effect: Text> = exampleMakeRunner()
let receipt = runner.deliverOne(exampleSend)
```
