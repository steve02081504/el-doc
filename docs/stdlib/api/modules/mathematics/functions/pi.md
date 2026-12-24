# mathematics/functions/pi.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/mathematics.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 圆周率 {#api-1ab317cb5e6aec57e43a}

源码：`src/stdlib/mathematics/functions/pi.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/pi.el#L1)



## pi {#api-115d01e6779e5e638a66}

源码：`src/stdlib/mathematics/functions/pi.el:14` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/pi.el#L14)

圆周率的精确数值，直接参与运算。需要有理上下界时可使用 PiRefinement。

```el-signature
export let pi: PositiveDigital = exactPi()
```

**类型**：[`PositiveDigital`](../../../types.md#api-5138449db98240d11f42)

### 示例：求半径为三的圆的周长

```el
import { pi } from "el:mathematics/functions/pi.el"
let circumference = 2 * pi * 3
```
