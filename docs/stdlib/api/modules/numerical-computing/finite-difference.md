# numerical-computing/finite-difference.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/numerical-computing.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## N 维规则网格有限差分与算子分裂 {#api-27ffc401a0e62dc29412}

源码：`src/stdlib/numerical-computing/finite-difference.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/numerical-computing/finite-difference.el#L1)

提供维度无关的规则网格布局、周期/无通量边界、按轴累加的 N 维中心差分拉普拉斯算子、
自适应 CFL 显式扩散推进、Strang 算子分裂与带尾差保护的时间积分。

## RegularGridLayout {#api-4e15a5261d615f93bd0c}

源码：`src/stdlib/numerical-computing/finite-difference.el:61` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/numerical-computing/finite-difference.el#L61)

描述 N 维行主序规则网格的形状、步长与各轴间距，支持任意正维度与各向异性间距。

```el-signature
export @assign(mode: "copy") class RegularGridLayout
```

### 示例：创建等距一维网格

```el
import { RegularGridLayout } from "el:numerical-computing/finite-difference.el"
let layout = RegularGridLayout(@[3], 1)
```

## fillLaplacianND {#api-ec49f5fb25e42c303825}

源码：`src/stdlib/numerical-computing/finite-difference.el:181` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/numerical-computing/finite-difference.el#L181)

对交错平坦缓冲区（总长度 totalCells * components）按轴累加计算 N 维二阶中心差分拉普拉斯算子。

```el-signature
export fn fillLaplacianND(
	layout: RegularGridLayout,
	source: Number[],
	target: Number[],
	components: Natural,
	boundary: BoundaryCondition | BoundaryCondition[] = .NoFlux
)
```

### 示例：计算三个格点的离散拉普拉斯量

```el
import { fillLaplacianND, RegularGridLayout } from "el:numerical-computing/finite-difference.el"
let layout = RegularGridLayout(@[3], 1)
let result = @[0, 0, 0]
fillLaplacianND(layout, @[0, 1, 0], result, 1)
```

## stepExplicitDiffusion {#api-7f44fa15699b60efa30b}

源码：`src/stdlib/numerical-computing/finite-difference.el:236` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/numerical-computing/finite-difference.el#L236)

复用 scratch 缓冲区执行 N 维显式有限差分扩散，按各向异性 CFL 条件自动划分子步。

```el-signature
export fn stepExplicitDiffusion(
	layout: RegularGridLayout,
	state: Number[],
	scratch: Number[],
	diffusivities: Number[],
	dt: Number,
	boundary: BoundaryCondition | BoundaryCondition[] = .NoFlux,
	cflSafety: Number = defaultDiffusionCflSafety
)
```

### 示例：推进一次单组分扩散

```el
import { stepExplicitDiffusion, RegularGridLayout } from "el:numerical-computing/finite-difference.el"
let layout = RegularGridLayout(@[3], 1)
let state = @[0, 1, 0]
stepExplicitDiffusion(layout, state, @[0, 0, 0], @[0.1], 0.05)
```

## stepStrangSplitting {#api-37171640e8c11aab8f1c}

源码：`src/stdlib/numerical-computing/finite-difference.el:287` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/numerical-computing/finite-difference.el#L287)

执行二阶 Strang 算子分裂：半步第一算子 -> 整步第二算子 -> 半步第一算子。

```el-signature
export fn stepStrangSplitting(
	dt: Number,
	substeps: Number,
	halfOperatorA: fn(Number): nil_t,
	fullOperatorB: fn(Number): nil_t
)
```

### 示例：将一个时间步分成两个子步

```el
// @external diffuse: fn(Number): nil_t, react: fn(Number): nil_t
import { stepStrangSplitting } from "el:numerical-computing/finite-difference.el"
stepStrangSplitting(0.1, 2, diffuse, react)
```

## integrateTimeSpan {#api-4f80e143c7a76e91b7fb}

源码：`src/stdlib/numerical-computing/finite-difference.el:311` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/numerical-computing/finite-difference.el#L311)

以最大步长 dt 推进时间跨度 duration，带浮点尾差保护避免产生极小冗余尾步。

```el-signature
export fn integrateTimeSpan(
	duration: Number,
	dt: Number,
	advance: fn(Number): nil_t
)
```

### 示例：按步长推进并补齐最后一段

```el
// @external advance: fn(Number): nil_t
import { integrateTimeSpan } from "el:numerical-computing/finite-difference.el"
integrateTimeSpan(1, 0.3, advance)
```
