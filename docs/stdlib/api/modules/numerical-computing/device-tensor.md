# numerical-computing/device-tensor.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/numerical-computing.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 设备张量操作 {#api-1c00d19da8d93dca1521}

源码：`src/stdlib/numerical-computing/device-tensor.el:2` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/numerical-computing/device-tensor.el#L2)

设备张量操作相关接口。

## TensorDevice {#api-6352f607871fe7944c1e}

源码：`src/stdlib/numerical-computing/device-tensor.el:83` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/numerical-computing/device-tensor.el#L83)

precision 默认 .Native，使用元素的载体精度。.Compact 提供 10 位小数和 5 位指数，.WideRange 提供 7 位小数和 8 位指数。两种紧凑布局均要求计算载体为 binary32。
按元素类型和精度生成设备张量操作类型。设备资源和实际执行依赖所用设备上下文。

```el-signature
export fn TensorDevice<element: type, precision: DevicePrecision = .Native>: type
```

**返回类型**：[`type`](../../../../reference/language/types.md)

### 示例：用法

```el
import { TensorDevice } from "el:numerical-computing/device-tensor.el"
let FloatDevice = TensorDevice<element: Number>
```
