# physics/electricity.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/physics.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 电学 {#api-f96877bcc2b80a034637}

源码：`src/stdlib/physics/electricity.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/physics/electricity.el#L1)



## ohmicCurrent {#api-7a55e627944c1abe4c24}

源码：`src/stdlib/physics/electricity.el:26` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/physics/electricity.el#L26)

根据电压和电阻计算欧姆电流。

```el-signature
export fn ohmicCurrent(voltage, resistance)
```

**参数**：voltage 可转换为伏特的有限电压，可为负。

**参数**：resistance 可转换为欧姆的有限正电阻。

**返回值**：以安培表示的电流，符号随电压变化。

**失败与异常**：电压或电阻非有限、电阻非正或单位不兼容时抛出异常。

### 示例：计算负电流

```el
import { ohm, volt } from "el:units/"
import /^operator / from "el:units/"
import { ohmicCurrent } from "el:physics/"
let current = ohmicCurrent(-12volt, 6ohm)
```
