# neural-networks/text/elm-predictor.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/neural-networks.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## ELM 定点词元嵌入与递推预测 {#api-68c1afe5ea28fa5a9d24}

源码：`src/stdlib/neural-networks/text/elm-predictor.el:8` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/neural-networks/text/elm-predictor.el#L8)



## elmZeroParameters {#api-f24740525f0c14166f20}

源码：`src/stdlib/neural-networks/text/elm-predictor.el:126` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/neural-networks/text/elm-predictor.el#L126)

为指定数位配置构造宽度为 1 的全零预测器参数，不包含组合词元。

```el-signature
export fn elmZeroParameters(profile: AdaptiveRadixProfile): ElmParameters
```

**返回类型**：[`ElmParameters`](../../../types.md#api-b68e416916c28abfe6a0)

### 示例：确认基线预测器使用零参数

```el
import { AdaptiveRadixProfile } from "el:neural-networks/text/adaptive-profile.el"
import { elmZeroParameters } from "el:neural-networks/text/elm-predictor.el"
let parameters = elmZeroParameters(AdaptiveRadixProfile(2, 8))
console.stdout.writeLine(parameters.zero())
```
