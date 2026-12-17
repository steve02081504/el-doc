# projects/telemetry.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/projects.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 发行地区的可选遥测预设 {#api-f29d3a2df51b8a81ecc5}

源码：`src/stdlib/projects/telemetry.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/projects/telemetry.el#L1)



## requiresTelemetryConsent {#api-4baffc3d90574521a2d5}

源码：`src/stdlib/projects/telemetry.el:11` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/projects/telemetry.el#L11)

查询产品预设是否要求为可选遥测取得同意。无效地区代码抛出 `RangeError`。返回值不表示用户已同意，拒绝和撤回状态由调用方检查。

```el-signature
export fn requiresTelemetryConsent(target: Text): Bool
```

**返回类型**：[`Bool`](../language/values.md#api-3f0af31783849ef30c6e)

### 示例：用法

```el
import { requiresTelemetryConsent } from "el:projects/telemetry.el"
console.stdout.writeLine(requiresTelemetryConsent("DE"))
```
