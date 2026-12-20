# number/number.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/number.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 精确数值 {#api-d1da3697db06619147d9}

源码：`src/stdlib/number/number.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/number/number.el#L1)

定义标准数值基类与 Number 精确实数表示，提供算术、比较、转换、数值域传播及受约束数值类型构造。

<span id="api-c6e654c3ea9412c954c8"></span>

## Number~type {#api-3cc24d3ef702e8652fb4}

源码：`src/stdlib/number/number.el:73` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/number/number.el#L73)

表示精确实数或 unordered 状态。普通小整数的四则运算和余数优先用机器字，无法精确表示时使用任意精度分数。

```el-signature
@assign(mode: "copy")
@closedEquality
export class Number
```

### 示例：精确计算三分之一

```el
let third = Number(1) / Number(3)
console.stdout.writeLine(third * 3 == 1)
```
预期标准输出：
```text
t
```

## Number~constraints {#api-ad6f905ba12a9a7c223e}

源码：`src/stdlib/number/number.el:515` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/number/number.el#L515)

创建带精度约束的 Number 类型；epsilon 必须是 nil 或有限非负精确数值。
overflow 支持 ub 或 error。epsilon 表示允许的最大绝对误差。普通算术从操作数建立新结果域。
区间边界与整数约束请使用 `where { ... }` 精化类型（如 `Integer`、`Natural`），模环绕请使用 `WrappingInteger`。

```el-signature
export fn Number(epsilon = nil, overflow = "ub"): type
```

**返回类型**：[`type`](../../../../reference/language/types.md)

**参数**：epsilon 有限非负精确数值，或 nil 表示不限制精度。

**参数**：overflow 越界策略：ub 或 error，默认为 ub。

**返回值**：具有所给精度合同的 Number 类型。

**失败与异常**：NumberParameterError epsilon 不是有限非负值或 overflow 策略不受支持时。

**失败与异常**：RangeError 初始构造值不符合约束。

### 示例：创建精确数值类型

```el
let Exact = Number<epsilon: 0, overflow: "error">
let value = Exact(7)
console.stdout.writeLine(value + 1)
```
预期标准输出：
```text
8
```
