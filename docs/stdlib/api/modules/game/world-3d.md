# game/world-3d.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/game.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 成员总览

- [WorldSnapshot.raycast](#api-64304298c3f07f72a68f)
- [WorldSnapshot.overlapSphere](#api-09c8f7b524c23ea242a8)
- [WorldSnapshot.overlapBox](#api-23d3c6dbec6e33777c13)
- [World.restore](#api-7e050334fbff28e97bf4)

## 三维场景与世界 {#api-2c77a250976d2cbb4964}

源码：`src/stdlib/game/world-3d.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/world-3d.el#L1)

编译位姿层级与只读网格资产，通过固定步进发布场景快照。

## SceneConnection {#api-8889b5751b67a093ff79}

源码：`src/stdlib/game/world-3d.el:170` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/world-3d.el#L170)

命名帧，其位姿相对于由 node 标识的场景节点。

```el-signature
export @assign(mode: "copy") class SceneConnection
```

### 示例：定义相对于底座节点的挂点

```el
import { Pose, Vec3 } from "el:game/geometry-3d.el"
import { SceneConnection } from "el:game/world-3d.el"
let connection = SceneConnection("mount", "base", Pose(Vec3(0, 1, 0)))
```

## SceneTemplate {#api-4cacd23b71bdf5390e6e}

源码：`src/stdlib/game/world-3d.el:195` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/world-3d.el#L195)

从场景描述、资产目录及嵌套实例编译可复用的场景模板，解析节点层级、网格资产和连接点。

```el-signature
export @assign(mode: "shared") class SceneTemplate
```

### 示例：用调用方的场景描述和资产目录建立模板

```el
// @external levelDescription: SceneDescription, levelAssets: AssetCatalog
import { SceneTemplate } from "el:game/world-3d.el"
let levelTemplate = SceneTemplate(levelDescription, levelAssets)
```

## SceneInstance {#api-65e323cd4b86954427ab}

源码：`src/stdlib/game/world-3d.el:310` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/world-3d.el#L310)

把编译后的模板放到一个名为 key 的新节点下，该节点只承载变换。
每个内部键都以 key 后接“/”为前缀。parent 引用结果场景中的一个键。
parentConnection 则指定结果场景中的一个连接，并把 pose 放在该连接的帧中。

```el-signature
export @assign(mode: "copy") class SceneInstance
```

### 示例：实例化调用方已有的场景模板

```el
// @external vehicleTemplate: SceneTemplate
import { Pose, Vec3 } from "el:game/geometry-3d.el"
import { SceneTemplate, SceneInstance } from "el:game/world-3d.el"
let placed = SceneInstance("vehicle", vehicleTemplate, Pose(Vec3(1, 0, 0)))
```

## QueryFilter {#api-aad94b3fa3f176d817ab}

源码：`src/stdlib/game/world-3d.el:374` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/world-3d.el#L374)

限定查询距离、碰撞层及对触发器、背面和初始重叠的处理。空层列表表示查询所有层。

```el-signature
export @assign(mode: "shared") class QueryFilter
```

### 示例：在五个世界单位内查询指定层并包含触发器

```el
import { QueryFilter } from "el:game/world-3d.el"
let hitFilter = QueryFilter(5, layers: @[2, 4], includeTriggers: t)
```

## WorldSnapshot {#api-db90523e1d6796eafb2e}

源码：`src/stdlib/game/world-3d.el:1468` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/world-3d.el#L1468)

保留一次世界修订，可用于读取该修订中的实体与姿态或执行碰撞查询。关闭后不能再读取该快照。

```el-signature
export @assign(mode: "shared") class WorldSnapshot
```

### 示例：保留并读取当前模拟步

```el
// @external runningWorld: World
let saved = runningWorld.snapshot()
let savedTick = saved.tick
```

## WorldSnapshot.raycast {#api-64304298c3f07f72a68f}

源码：`src/stdlib/game/world-3d.el:1500` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/world-3d.el#L1500)

查询快照固定的生成网格。返回的法线遵循网格绕序。

```el-signature
fn raycast(ray: Ray, filter: QueryFilter): Hit | nil_t
```

**返回类型**：[`Hit`](../../types.md#api-debd903c01f61803f7fc) | [`nil_t`](../language/values.md#api-86357ad50ef0535f6333)

### 示例：在调用方的快照上执行一次射线查询

```el
// @external sceneSnapshot: WorldSnapshot, pickRay: Ray, hitFilter: QueryFilter
import { Ray } from "el:game/geometry-3d.el"
import { WorldSnapshot, QueryFilter } from "el:game/world-3d.el"
let hit = sceneSnapshot.raycast(pickRay, hitFilter)
```

## WorldSnapshot.overlapSphere {#api-09c8f7b524c23ea242a8}

源码：`src/stdlib/game/world-3d.el:1514` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/world-3d.el#L1514)

返回闭合世界空间球内最近的生成三角形表面。
默认情况下，实体网格碰撞体的两侧都参与。
显式过滤器可以进一步限制中心到表面的距离，并排除零距离命中。
命中的法线遵循网格绕序。
正面包含位于面平面上的中心。

```el-signature
fn overlapSphere(center: Vec3, radius: Number, filter: QueryFilter | nil_t = nil): Hit | nil_t
```

**返回类型**：[`Hit`](../../types.md#api-debd903c01f61803f7fc) | [`nil_t`](../language/values.md#api-86357ad50ef0535f6333)

### 示例：查询调用方快照中与单位球重叠的最近表面

```el
// @external sceneSnapshot: WorldSnapshot
import { Vec3 } from "el:game/geometry-3d.el"
import { WorldSnapshot } from "el:game/world-3d.el"
let hit = sceneSnapshot.overlapSphere(Vec3(0, 0, 0), 1)
```

## WorldSnapshot.overlapBox {#api-23d3c6dbec6e33777c13}

源码：`src/stdlib/game/world-3d.el:1525` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/world-3d.el#L1525)

返回生成三角形在闭合的世界轴对齐盒内的最近点。
半轴长为 0 表示沿该轴退化为闭合的点、线或平面。

```el-signature
fn overlapBox(center: Vec3, halfExtents: Vec3, filter: QueryFilter | nil_t = nil): Hit | nil_t
```

**返回类型**：[`Hit`](../../types.md#api-debd903c01f61803f7fc) | [`nil_t`](../language/values.md#api-86357ad50ef0535f6333)

### 示例：查询调用方快照中与给定盒重叠的最近表面

```el
// @external sceneSnapshot: WorldSnapshot
import { Vec3 } from "el:game/geometry-3d.el"
import { WorldSnapshot } from "el:game/world-3d.el"
let hit = sceneSnapshot.overlapBox(Vec3(0, 0, 0), Vec3(1, 1, 1))
```

## World {#api-6a7e17b88f2d29115073}

源码：`src/stdlib/game/world-3d.el:1577` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/world-3d.el#L1577)

持有可推进的模拟状态，可保存当前快照或恢复同一世界的旧快照。

```el-signature
export @assign(mode: "shared") class World
```

### 示例：用调用方的模板建立世界并保留初始快照

```el
// @external sceneTemplate: SceneTemplate
import { instantiate } from "el:game/world-3d.el"
let worldInstance = instantiate(sceneTemplate)
let initial = worldInstance.snapshot()
```

## World.restore {#api-7e050334fbff28e97bf4}

源码：`src/stdlib/game/world-3d.el:1614` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/world-3d.el#L1614)

从该世界发布一个保留快照，并为其活动实体签发新句柄。

```el-signature
fn restore(snapshot: WorldSnapshot): WorldSnapshot
```

**返回类型**：[`WorldSnapshot`](world-3d.md#api-db90523e1d6796eafb2e)

### 示例：恢复同一个世界保留的快照

```el
// @external sceneTemplate: SceneTemplate
import { SceneTemplate, World, instantiate } from "el:game/world-3d.el"
let worldInstance: World = instantiate(sceneTemplate)
try {
	let savedSnapshot = worldInstance.snapshot()
	// 在这里执行需要回退的模拟操作。
	let restored = worldInstance.restore(savedSnapshot)
} finally { worldInstance.close() }
```

## instantiate {#api-5330ef3d847b99c90c40}

源码：`src/stdlib/game/world-3d.el:1709` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/world-3d.el#L1709)

从场景模板创建独立的世界实例。省略配置时使用默认模拟配置。

```el-signature
export fn instantiate(template: SceneTemplate, config: SimulationConfig = SimulationConfig()): World
```

**返回类型**：[`World`](world-3d.md#api-6a7e17b88f2d29115073)

### 示例：从同一模板分别创建游戏世界和预览世界

```el
// @external sceneTemplate: SceneTemplate
import { instantiate } from "el:game/world-3d.el"
let gameWorld = instantiate(sceneTemplate)
let previewWorld = instantiate(sceneTemplate)
```
