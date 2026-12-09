# neural-networks/text/adaptive-profile.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/neural-networks.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## ELM 数位配置 {#api-493f1041fcefb967f761}

源码：`src/stdlib/neural-networks/text/adaptive-profile.el:6` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/neural-networks/text/adaptive-profile.el#L6)



## AdaptiveRadixProfile {#api-d64c5887138f0f2b9bb5}

源码：`src/stdlib/neural-networks/text/adaptive-profile.el:16` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/neural-networks/text/adaptive-profile.el#L16)

设定 ELM 编解码的基数和每寻址单位的数位数，并计算相应的频率、范围编码和预测参数。

```el-signature
export @assign(mode: "shared") class AdaptiveRadixProfile
```

### 示例：查看二进制八位寻址单位的取值数

```el
import { AdaptiveRadixProfile } from "el:neural-networks/text/adaptive-profile.el"
let profile = AdaptiveRadixProfile(2, 8)
console.stdout.writeLine(profile.unitBase)
```
