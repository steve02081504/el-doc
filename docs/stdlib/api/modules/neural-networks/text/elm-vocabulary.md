# neural-networks/text/elm-vocabulary.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/neural-networks.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 用原生地址单元更新 ELM 的持久组合词 {#api-f33d45534882ce2545b8}

源码：`src/stdlib/neural-networks/text/elm-vocabulary.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/neural-networks/text/elm-vocabulary.el#L1)



## elmRefreshVocabulary {#api-cd27be913de212021c28}

源码：`src/stdlib/neural-networks/text/elm-vocabulary.el:83` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/neural-networks/text/elm-vocabulary.el#L83)

全量刷新验算实际分词步数，增量更新只用新语料填充词表空位。

```el-signature
export fn elmRefreshVocabulary(initial: ElmParameters, borrow training: Number[][], capacity: Number, addedTokens: Number = 64, refresh: Bool = t): ElmParameters
```

**返回类型**：[`ElmParameters`](../../../types.md#api-b68e416916c28abfe6a0)

### 示例：给重复序列留一个组合词名额

```el
import { AdaptiveRadixProfile } from "el:neural-networks/text/adaptive-profile.el"
import { elmZeroParameters } from "el:neural-networks/text/elm-predictor.el"
import { elmRefreshVocabulary } from "el:neural-networks/text/elm-vocabulary.el"
let profile = AdaptiveRadixProfile(2, 1)
let row: Number[] = @[0, 1, 0, 1, 0, 1]
let updated = elmRefreshVocabulary(elmZeroParameters(profile), @[row, row], 1, addedTokens: 1)
console.stdout.writeLine(updated.baseCount() - profile.unitBase)
```
