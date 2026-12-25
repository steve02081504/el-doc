# automation/desktop/pointer-policy.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/automation.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## desktop-automation/pointer-policy {#api-102c77a0d5d3dc2d1c14}

源码：`src/stdlib/automation/desktop/pointer-policy.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/automation/desktop/pointer-policy.el#L1)

桌面指针动作的任务局部策略。策略只规划时序，不获得注入事件的权限。

## PointerAction {#api-4a65d452f01c062a513a}

源码：`src/stdlib/automation/desktop/pointer-policy.el:21` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/automation/desktop/pointer-policy.el#L21)

供指针时序策略区分移动、点击与拖动。

```el-signature
export enum PointerAction
```

### 示例：选择移动动作

```el
import { PointerAction } from "el:automation/desktop/pointer-policy.el"
let action = PointerAction.Move
```

## ClickInterval {#api-dea369fe2190d5452a8a}

源码：`src/stdlib/automation/desktop/pointer-policy.el:30` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/automation/desktop/pointer-policy.el#L30)

重复点击之间的固定时长，或包含两个端点的固定时长范围。

```el-signature
@assign(mode: "copy")
export class ClickInterval
```

### 示例：生成固定 80 毫秒的点击间隔

```el
import { ClickInterval } from "el:automation/desktop/pointer-policy.el"
let interval = ClickInterval(80ms)
console.stdout.writeLine(interval.sample())
```

## PointerPolicy {#api-70fdcac3b7846d32e192}

源码：`src/stdlib/automation/desktop/pointer-policy.el:65` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/automation/desktop/pointer-policy.el#L65)

可复用的指针时序。省略 duration 时立即移动；提供 duration 时按 curve 插值。
curve 的结果须有限、单调不减且处于 0..1。

```el-signature
@assign(mode: "shared")
export class PointerPolicy
```

### 示例：构造适合测试的固定移动时长

```el
import { PointerPolicy, PointerAction } from "el:automation/desktop/pointer-policy.el"
import { DesktopPoint } from "el:operating-system/desktop/geometry.el"
let policy = PointerPolicy((start: DesktopPoint, target: DesktopPoint, action: PointerAction) => 40ms)
console.stdout.writeLine(policy.duration(DesktopPoint(0, 0), DesktopPoint(6, 8), PointerAction.Move))
```

## pointerPolicies {#api-1a06342ebee59b41d6bf}

源码：`src/stdlib/automation/desktop/pointer-policy.el:110` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/automation/desktop/pointer-policy.el#L110)

natural 用自然缓动；immediate 不插入等待，直接到位。

```el-signature
export const pointerPolicies = PointerPolicies()
```

**类型**：[`PointerPolicies`](../../../types.md#api-bb72c6281bb3a07263f6)

### 示例：区分有缓动和立即到位的默认策略

```el
import { pointerPolicies } from "el:automation/desktop/pointer-policy.el"
console.stdout.writeLine(pointerPolicies.natural.isImmediate)
console.stdout.writeLine(pointerPolicies.immediate.isImmediate)
```

## currentInputPolicy {#api-4788433be597e7fbc4a2}

源码：`src/stdlib/automation/desktop/pointer-policy.el:120` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/automation/desktop/pointer-policy.el#L120)

返回当前逻辑任务使用的指针策略。没有覆盖时返回平滑移动的默认策略。

```el-signature
export fn currentInputPolicy(): PointerPolicy
```

**返回类型**：[`PointerPolicy`](pointer-policy.md#api-70fdcac3b7846d32e192)

### 示例：检查当前策略是否立即移动

```el
import { currentInputPolicy } from "el:automation/desktop/pointer-policy.el"
console.stdout.writeLine(currentInputPolicy().isImmediate)
```

## withInputPolicy {#api-f65797874f6e2d727f89}

源码：`src/stdlib/automation/desktop/pointer-policy.el:132` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/automation/desktop/pointer-policy.el#L132)

在 work 的逻辑任务作用域内安装策略；返回或异常展开后恢复原策略。

```el-signature
export fn withInputPolicy(policy: PointerPolicy, work)
```

### 示例：只在一段测试操作期间覆盖策略

```el
import { currentInputPolicy, pointerPolicies, withInputPolicy } from "el:automation/desktop/pointer-policy.el"
let prior = currentInputPolicy()
withInputPolicy(pointerPolicies.immediate, () => {
	console.stdout.writeLine(currentInputPolicy().isImmediate)
})
console.stdout.writeLine(currentInputPolicy() === prior)
```
