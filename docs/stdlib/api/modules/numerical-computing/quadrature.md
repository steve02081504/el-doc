# numerical-computing/quadrature.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/numerical-computing.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 有限区间数值积分 {#api-00f10a26497b7783a38e}

源码：`src/stdlib/numerical-computing/quadrature.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/numerical-computing/quadrature.el#L1)

对有限区间自适应求积，报告积分估计、经验误差和未完成的子区间。

## integrateAdaptive {#api-7035d8c6f89cc522098b}

源码：`src/stdlib/numerical-computing/quadrature.el:158` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/numerical-computing/quadrature.el#L158)

在有限区间上应用 7/15 点 Gauss–Kronrod 求积，优先平分经验误差最大的区间。
容差判据为 max(absoluteTolerance, relativeTolerance * abs(estimate))。
evaluate 接收 WorkingFloat 节点并返回 WorkingFloat 样本。回调抛出的异常向上传播。
maxEvaluations 限制求值次数。cancel 在每次求值前接收已完成的次数，返回真时取消。
breakpoints 为互异的内部点，可以任意排序。正反向使用相同的采样次序，反向只改变总估计的符号。
未采样区间不计入总估计及经验误差。未完成的二分保留父区间已有的估计。
非收敛报告中的 unresolved 保存当前划分。largestErrorInterval 只比较已采样区间。
经验误差源自嵌入规则差和舍入尺度，可能漏报采样点之间的尖峰。

```el-signature
@bounded(sizes: {k: maxEvaluations, b: breakpoints.count}, time: O((k + b)^2), memory: O(k + b))
export fn integrateAdaptive(evaluate: fn(WorkingFloat): WorkingFloat, start: WorkingFloat, end: WorkingFloat, maxEvaluations: Number, absoluteTolerance: Number, relativeTolerance: Number, breakpoints: WorkingFloat[] = @[], cancel: fn(Number): Bool = fn(evaluations: Number): Bool { return f }): QuadratureReport
```

**返回类型**：[`QuadratureReport`](../../types.md#api-1d855034757e4d380b64)

**复杂度预算（声明值，未验证）**：时间 `O((k + b)^2)`；空间 `O(k + b)`

规模：`k = maxEvaluations`、`b = breakpoints.count`

### 示例：积分常函数并读取收敛报告

```el
import { WorkingFloat as QuadratureFloat } from "el:number/working-float.el"
fn constant(point: QuadratureFloat): QuadratureFloat { return QuadratureFloat(3) }
let report = integrateAdaptive(constant, QuadratureFloat(0), QuadratureFloat(2), 15, 0.0000000001, 0)
```
