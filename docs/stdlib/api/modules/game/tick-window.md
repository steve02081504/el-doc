# game/tick-window.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/game.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 成员总览

- [GameWindowTickInput.sample](#api-a30231b5c68d1fa08152)
- [GameWindowTickInput.rebase](#api-1333882ffc7056926b11)

## 窗口输入步进 {#api-d5c9f26b0fccd185a5b8}

源码：`src/stdlib/game/tick-window.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/tick-window.el#L1)

将窗口输入事件排入固定步长的输入队列。

## GameWindowTickInput {#api-a208846d364518a0b597}

源码：`src/stdlib/game/tick-window.el:31` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/tick-window.el#L31)

为窗口原生输入事件维持观察流身份和按键状态。

```el-signature
export @assign(mode: "shared") class GameWindowTickInput
```

### 示例：创建窗口的输入观察流

```el
import { GameWindowTickInput } from "el:game/tick-window.el"
let input = GameWindowTickInput("main-window")
```

## GameWindowTickInput.sample {#api-a30231b5c68d1fa08152}

源码：`src/stdlib/game/tick-window.el:67` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/tick-window.el#L67)

将窗口输入排入步进队列。没有来源时间戳的同批事件共用宿主观察时间，并保持到达顺序。

```el-signature
fn sample(at: TimeDiff, observed: WindowInputEvent[], queue: fn(TimeDiff, InputEvent): nil_t)
```

### 示例：向时间队列提交一批原生事件

```el
// @external exampleObserved: WindowInputEvent[], exampleQueue: fn(TimeDiff, InputEvent): nil_t
import { GameWindowTickInput } from "el:game/tick-window.el"
import { TimeDiff } from "el:time/diff.el"
let input = GameWindowTickInput("main-window")
input.sample(TimeDiff(0), exampleObserved, exampleQueue)
```

## GameWindowTickInput.rebase {#api-1333882ffc7056926b11}

源码：`src/stdlib/game/tick-window.el:93` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/tick-window.el#L93)

跳过步进后，将观察到的按键状态重新送入队列。已丢弃的移动事件不会重发。

```el-signature
fn rebase(at: TimeDiff, queue: fn(TimeDiff, InputEvent): nil_t)
```

### 示例：在一个步进边界重新同步按键

```el
// @external exampleQueue: fn(TimeDiff, InputEvent): nil_t
import { GameWindowTickInput } from "el:game/tick-window.el"
import { TimeDiff } from "el:time/diff.el"
let input = GameWindowTickInput("main-window")
input.rebase(TimeDiff(10), exampleQueue)
```
