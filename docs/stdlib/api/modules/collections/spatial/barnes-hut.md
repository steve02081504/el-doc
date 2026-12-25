# collections/spatial/barnes-hut.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/collections.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 成员总览

- [BarnesHut3D.count](#api-b46b8f68317fe2766053)
- [BarnesHut3D.bounds](#api-45617ff507c0776b28f2)
- [BarnesHut3D.visit](#api-cc6c5fd6ba944baa9c2d)
- [BarnesHut3D.visitForParticle](#api-e452d2c6a497153c2fb0)

## Barnes–Hut 三维多极近似遍历 {#api-75ba505ab01fceaedf3a}

源码：`src/stdlib/collections/spatial/barnes-hut.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/spatial/barnes-hut.el#L1)



## BarnesHutParticle {#api-2bf86ba4610ccbbebe5b}

源码：`src/stdlib/collections/spatial/barnes-hut.el:17` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/spatial/barnes-hut.el#L17)

供三维近似遍历使用的不可变点与权重。权重必须为有限正数。

```el-signature
export @assign(mode: "copy") class BarnesHutParticle
```

### 示例：在原点放置权重为 2 的粒子

```el
import { BarnesHutParticle, Vec3 } from "el:collections/spatial/"
let particle = BarnesHutParticle(Vec3(0, 0, 0), 2)
console.stdout.writeLine(particle.weight)
```

## BarnesHut3D {#api-b9f90a3fae375dff6c93}

源码：`src/stdlib/collections/spatial/barnes-hut.el:66` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/spatial/barnes-hut.el#L66)

非周期三维点集快照。每格保存总权重和加权质心；用户提供实际相互作用。

```el-signature
export @assign(mode: "shared") class BarnesHut3D
```

### 示例：精确遍历指定粒子之外的源粒子

```el
import { Vec3, BarnesHut3D, BarnesHutParticle } from "el:collections/spatial/"
let particles: BarnesHutParticle[] = @[BarnesHutParticle(Vec3(0, 0, 0), 1), BarnesHutParticle(Vec3(2, 0, 0), 3)]
let tree = BarnesHut3D(particles)
tree.visitForParticle(0, 0, (point: Vec3, weight: Number, index: Number | nil_t): nil_t => {
	console.stdout.writeLine(weight)
	return nil
})
```

## BarnesHut3D.count {#api-b46b8f68317fe2766053}

源码：`src/stdlib/collections/spatial/barnes-hut.el:110` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/spatial/barnes-hut.el#L110)

返回快照中包含的粒子总数。

```el-signature
get count(): Number
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)

### 示例：查询快照中的粒子总数

```el
import { Vec3, BarnesHut3D, BarnesHutParticle } from "el:collections/spatial/"
let particles: BarnesHutParticle[] = @[BarnesHutParticle(Vec3(0, 0, 0), 1), BarnesHutParticle(Vec3(2, 0, 0), 3)]
let tree = BarnesHut3D(particles)
console.stdout.writeLine(tree.count)
```

## BarnesHut3D.bounds {#api-45617ff507c0776b28f2}

源码：`src/stdlib/collections/spatial/barnes-hut.el:120` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/spatial/barnes-hut.el#L120)

返回全体粒子的轴对齐包围盒；空树时返回 `nil`。

```el-signature
get bounds(): Aabb3D | nil_t
```

**返回类型**：[`Aabb3D`](../../geometry/aabb-3d.md#api-d56c3eb2cccec12ad88b) | [`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

### 示例：读取粒子集合的整体包围盒

```el
import { Vec3, BarnesHut3D, BarnesHutParticle } from "el:collections/spatial/"
let particles: BarnesHutParticle[] = @[BarnesHutParticle(Vec3(0, 0, 0), 1), BarnesHutParticle(Vec3(2, 0, 0), 3)]
let tree = BarnesHut3D(particles)
console.stdout.writeLine(tree.bounds isnot nil_t)
```

## BarnesHut3D.visit {#api-cc6c5fd6ba944baa9c2d}

源码：`src/stdlib/collections/spatial/barnes-hut.el:224` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/spatial/barnes-hut.el#L224)

尺度 / 质心距离小于 openness 才使用该格；0 禁用近似。
回调的第三个参数是原粒子编号，格近似时为 nil。

```el-signature
fn visit(target: Vec3, openness: Number where { it.finite() & it >= 0 }, consume: fn(Vec3, Number, Number | nil_t): nil_t)
```

### 示例：累加原点附近的精确源权重

```el
import { Vec3, BarnesHut3D, BarnesHutParticle } from "el:collections/spatial/"
let origin = Vec3(0, 0, 0)
let particles: BarnesHutParticle[] = @[BarnesHutParticle(origin, 2)]
let tree = BarnesHut3D(particles)
tree.visit(origin, 0, (point: Vec3, weight: Number, index: Number | nil_t): nil_t => {
	console.stdout.writeLine(weight)
	return nil
})
```

## BarnesHut3D.visitForParticle {#api-e452d2c6a497153c2fb0}

源码：`src/stdlib/collections/spatial/barnes-hut.el:239` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/spatial/barnes-hut.el#L239)

从粒子自身的位置遍历，不访问该编号，也不把它计入任何合并格。

```el-signature
fn visitForParticle(index: Natural, openness: Number where { it.finite() & it >= 0 }, consume: fn(Vec3, Number, Number | nil_t): nil_t)
```

### 示例：只访问另一个粒子的权重

```el
import { Vec3, BarnesHut3D, BarnesHutParticle } from "el:collections/spatial/"
let particles: BarnesHutParticle[] = @[BarnesHutParticle(Vec3(0, 0, 0), 1), BarnesHutParticle(Vec3(2, 0, 0), 3)]
let tree = BarnesHut3D(particles)
tree.visitForParticle(0, 0, (point: Vec3, weight: Number, index: Number | nil_t): nil_t => {
	console.stdout.writeLine(weight)
	return nil
})
```
