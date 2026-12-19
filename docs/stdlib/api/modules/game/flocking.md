# game/flocking.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/game.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 群集运动 {#api-b1ae0bf584582df81c1e}

源码：`src/stdlib/game/flocking.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/flocking.el#L1)

在空间或表面上同步推进具有局部感知的个体。

## FlockAgent {#api-66495ecca6268787d28e}

源码：`src/stdlib/game/flocking.el:19` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/flocking.el#L19)

群集个体某一时刻的位置和速度；推进时用旧状态计算新状态。

```el-signature
export @assign(mode: "copy") @readonly(fields: t) class FlockAgent
```

### 示例：构造沿 x 方向运动的个体

```el
import { Vec3 } from "el:game/geometry-3d.el"
import { FlockAgent } from "el:game/flocking.el"
let agent = FlockAgent(Vec3(0, 0, 0), Vec3(1, 0, 0))
console.stdout.writeLine(agent.velocity.x)
```

## FlockRules {#api-6b8c5ef7c6c0cfd10b23}

源码：`src/stdlib/game/flocking.el:38` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/flocking.el#L38)

设定邻域半径、排斥／对齐／内聚强度和速度、加速度上限；各值必须有限且非负。

```el-signature
export @assign(mode: "copy") @readonly(fields: t) class FlockRules
```

### 示例：扩展默认感知半径

```el
import { FlockRules } from "el:game/flocking.el"
let rules = FlockRules(neighborRadius: 10)
console.stdout.writeLine(rules.neighborRadius)
```

## flockPlane {#api-3d42906b88a9d69b8b76}

源码：`src/stdlib/game/flocking.el:94` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/flocking.el#L94)

创建可传给 stepFlock 的无限平面投影。二维 XY 平面使用法向 (0, 0, 1)。

```el-signature
export fn flockPlane(origin: Vec3, normal: Vec3): fn(Number, Vec3, Vec3): FlockSurfacePoint
```

**返回类型**：`fn`([`Number`](../number/number.md#api-3cc24d3ef702e8652fb4), [`Vec3`](../geometry/vector-3d.md#api-eeac39eabda6a59469ff), [`Vec3`](../geometry/vector-3d.md#api-eeac39eabda6a59469ff)): [`FlockSurfacePoint`](../../types.md#api-ad8cec7a5e898931741a)

未解析：`fn`

### 示例：把群集的运动限制在 XY 平面

```el
import { Vec3 } from "el:game/geometry-3d.el"
import { FlockAgent, FlockRules, flockPlane, stepFlock } from "el:game/flocking.el"
let origin = Vec3(0, 0, 0)
let agents: FlockAgent[] = @[FlockAgent(origin, Vec3(1, 0, 2))]
let plane = flockPlane(origin, Vec3(0, 0, 1))
let moved = stepFlock(agents, FlockRules(), 1, surface: plane)
console.stdout.writeLine(moved[0].position.z)
```

## stepFlock {#api-c0509b3a497eb78cf98d}

源码：`src/stdlib/game/flocking.el:232` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/flocking.el#L232)

从同一份快照计算各个体的下一步，按原索引返回。
surface 接收个体索引、当前位置和候选位置，返回落点及该处法向。
steer 可按索引和当前个体提供额外加速度，和群集转向共用加速度上限。

```el-signature
export fn stepFlock(borrow agents: FlockAgent[], rules: FlockRules, seconds: Number, surface: (fn(Number, Vec3, Vec3): FlockSurfacePoint) | nil_t = nil, steer: (fn(Number, FlockAgent): Vec3) | nil_t = nil): FlockAgent[]
```

**返回类型**：[`FlockAgent`](flocking.md#api-66495ecca6268787d28e)[]

### 示例：不施加群集力，按原速度走一秒

```el
import { Vec3 } from "el:game/geometry-3d.el"
import { FlockAgent, FlockRules, stepFlock } from "el:game/flocking.el"
let input: FlockAgent[] = @[FlockAgent(Vec3(0, 0, 0), Vec3(1, 0, 0))]
let rules = FlockRules(separation: 0, alignment: 0, cohesion: 0)
let moved = stepFlock(input, rules, 1)
console.stdout.writeLine(moved[0].position.x)
```
