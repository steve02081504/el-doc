# devices/ambient-light.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/devices.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 环境照度 {#api-ac401e49d627c010018a}

源码：`src/stdlib/devices/ambient-light.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/devices/ambient-light.el#L1)

返回传感器的勒克斯读数；没有受支持的传感器或没有有效样本时返回 nil。

## readAmbientIlluminance {#api-508f7aff24570f140502}

源码：`src/stdlib/devices/ambient-light.el:24` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/devices/ambient-light.el#L24)

读取实际环境照度。该接口不会开启相机，也不会用估计值伪装成传感器读数。

```el-signature
export fn readAmbientIlluminance(): Illuminance | nil_t
```

**返回类型**：[`Illuminance`](../units/photometry.md#api-5cb1e8d1bb54c14bbd75) | [`nil_t`](../language/values.md#api-86357ad50ef0535f6333)

**返回值**：有效的照度值；传感器不可用或没有有效样本时返回 nil。

### 示例：查询当前照度

```el
import { readAmbientIlluminance } from "el:devices/ambient-light.el"
const illuminance = readAmbientIlluminance()
if (illuminance is nil_t) console.stdout.writeLine("No illuminance sample")
```
