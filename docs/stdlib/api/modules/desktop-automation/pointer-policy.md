# desktop-automation/pointer-policy.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/desktop-automation.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## desktop-automation/pointer-policy {#api-6a4ce5db344785f865df}

源码：`src/stdlib/desktop-automation/pointer-policy.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/desktop-automation/pointer-policy.el#L1)

桌面指针动作的任务局部策略。策略只规划时序，不获得注入事件的权限。

## PointerAction {#api-a61d955537e86b5f40ae}

源码：`src/stdlib/desktop-automation/pointer-policy.el:17` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/desktop-automation/pointer-policy.el#L17)

供指针时序策略区分移动、点击与拖动。

```el-signature
export enum PointerAction
```

### 示例：选择移动动作

```el
import { PointerAction } from "el:desktop-automation/pointer-policy.el"
let action = PointerAction.Move
```

## ClickInterval {#api-27d83d30d2423e7404dd}

源码：`src/stdlib/desktop-automation/pointer-policy.el:27` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/desktop-automation/pointer-policy.el#L27)

重复点击之间的固定时长，或包含两个端点的固定时长范围。

```el-signature
@assign(mode: "copy")
export class ClickInterval
```

### 示例：生成固定 80 毫秒间隔的纳秒值

```el
import { ClickInterval } from "el:desktop-automation/pointer-policy.el"
let interval = ClickInterval(80ms)
console.stdout.writeLine(interval.sample())
```

## PointerPolicy {#api-f4b54965ade23fdf2071}

源码：`src/stdlib/desktop-automation/pointer-policy.el:61` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/desktop-automation/pointer-policy.el#L61)

可复用的指针时序。省略 duration 时立即移动；提供 duration 时按 curve 插值。
curve 的结果须有限、单调不减且处于 0..1。

```el-signature
@assign(mode: "shared")
export class PointerPolicy
```

### 示例：构造适合测试的固定移动时长

```el
import { PointerPolicy, PointerAction } from "el:desktop-automation/pointer-policy.el"
import { DesktopPoint } from "el:desktop-automation/input-backend.el"
let policy = PointerPolicy((start: DesktopPoint, target: DesktopPoint, action: PointerAction) => 40ms)
console.stdout.writeLine(policy.duration(DesktopPoint(0, 0), DesktopPoint(6, 8), PointerAction.Move))
```

## pointerPolicies {#api-84826ca8eb03ad68a47a}

源码：`src/stdlib/desktop-automation/pointer-policy.el:110` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/desktop-automation/pointer-policy.el#L110)

natural 用自然缓动；immediate 不插入等待，直接到位。

```el-signature
export const pointerPolicies = PointerPolicies()
```

**类型**：[`PointerPolicies`](../../types.md#api-d5db85fe9b6c1c5ca07b)

### 示例：区分有缓动和立即到位的默认策略

```el
import { pointerPolicies } from "el:desktop-automation/pointer-policy.el"
console.stdout.writeLine(pointerPolicies.natural.isImmediate)
console.stdout.writeLine(pointerPolicies.immediate.isImmediate)
```

## currentInputPolicy {#api-149df0acfd73c1c35b8c}

源码：`src/stdlib/desktop-automation/pointer-policy.el:121` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/desktop-automation/pointer-policy.el#L121)

返回当前逻辑任务使用的指针策略。没有覆盖时返回平滑移动的默认策略。

```el-signature
export fn currentInputPolicy(): PointerPolicy
```

**返回类型**：[`PointerPolicy`](pointer-policy.md#api-f4b54965ade23fdf2071)

### 示例：检查当前策略是否立即移动

```el
import { currentInputPolicy } from "el:desktop-automation/pointer-policy.el"
console.stdout.writeLine(currentInputPolicy().isImmediate)
```

## withInputPolicy {#api-00b770e4cf45861efc24}

源码：`src/stdlib/desktop-automation/pointer-policy.el:134` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/desktop-automation/pointer-policy.el#L134)

在 work 的逻辑任务作用域内安装策略；返回或异常展开后恢复原策略。

```el-signature
export fn withInputPolicy(policy: PointerPolicy, work)
```

### 示例：只在一段测试操作期间覆盖策略

```el
import { currentInputPolicy, pointerPolicies, withInputPolicy } from "el:desktop-automation/pointer-policy.el"
let prior = currentInputPolicy()
withInputPolicy(pointerPolicies.immediate, () => {
	console.stdout.writeLine(currentInputPolicy().isImmediate)
})
console.stdout.writeLine(currentInputPolicy() === prior)
```
