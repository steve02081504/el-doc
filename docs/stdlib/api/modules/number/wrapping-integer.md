# number/wrapping-integer.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/number.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 环绕整数 {#api-5fa32d4d20d83cfffe29}

源码：`src/stdlib/number/wrapping-integer.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/number/wrapping-integer.el#L1)

定义按给定周期、起点与步长进行模环绕的精确整数类型。

## WrappingInteger {#api-7e1905617a66a765e2ab}

源码：`src/stdlib/number/wrapping-integer.el:44` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/number/wrapping-integer.el#L44)

创建按整数周期、起点与步长进行模环绕的精确整数 Number 类型。
有效值为 `[origin, origin + period)` 内形如 `origin + k * step` 的整数。
直接构造要求输入在合法网格与区间内；算术运算结果与 `wrap` 会环绕回区间内。

```el-signature
export fn WrappingInteger(period, origin = 0, step = 1): type
```

**返回类型**：[`type`](../../../../reference/language/types.md)

**参数**：period 正整数环绕周期，必须能被 `step` 整除。

**参数**：origin 区间起点整数，默认为 `0`。

**参数**：step 正整数网格步长，默认为 `1`。

**返回值**：可实例化的环绕整数类型。

**失败与异常**：NumberParameterError 参数非有限整数、非正数或 `period % step != 0`。

**失败与异常**：RangeError 直接构造的值非有限整数、不在网格上或越出 `[origin, origin + period)`。

### 示例：十二小时制环绕整数

```el
let Clock = WrappingInteger<period: 12, origin: 1>
let hour: Clock = 11
console.stdout.writeLine(hour + 3)
```
预期标准输出：
```text
2
```
