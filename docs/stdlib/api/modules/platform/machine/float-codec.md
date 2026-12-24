# platform/machine/float-codec.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/platform.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 目标原生浮点载体 {#api-8aab127d25505dc30c8e}

源码：`src/stdlib/platform/machine/float-codec.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/platform/machine/float-codec.el#L1)

声明目标相关的浮点存储载体和可选编解码器描述接口。

## NativeComputeFloat {#api-77d57da240b0550691a4}

源码：`src/stdlib/platform/machine/float-codec.el:13` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/platform/machine/float-codec.el#L13)

用于普通主机计算及精确数值的紧凑存储候选。

```el-signature
export { Float5Repr as NativeComputeFloat } from "file:../../number/internal/native-float.el"
```

### 示例：选择主机计算载体

```el
let Carrier: type = NativeComputeFloat
```

## NativeAccumulationFloat {#api-62867ef04f262ea82a56}

源码：`src/stdlib/platform/machine/float-codec.el:20` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/platform/machine/float-codec.el#L20)

用于较宽的主机累加和主模型存储。使用前核对目标精度和范围。

```el-signature
export { Float6Repr as NativeAccumulationFloat } from "file:../../number/internal/native-float.el"
```

### 示例：选择累加载体

```el
import { NativeAccumulationFloat } from "el:platform/machine/float-codec.el"
let Carrier: type = NativeAccumulationFloat
```
