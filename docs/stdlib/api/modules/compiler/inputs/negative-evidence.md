# compiler/inputs/negative-evidence.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/compiler.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 负向证据回执 {#api-22757a491c43f1866876}

源码：`src/stdlib/compiler/inputs/negative-evidence.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/compiler/inputs/negative-evidence.el#L1)

记录工具与库搜索过程中在命中目标之前探测过的缺失候选路径，用于检测后续遮蔽并使缓存失效。

## NegativeEvidenceEntry {#api-11ca6c97a29f452cfa09}

源码：`src/stdlib/compiler/inputs/negative-evidence.el:18` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/compiler/inputs/negative-evidence.el#L18)

单条负向证据记录，保存探测时缺失的候选路径及缺失原因。

```el-signature
@assign(mode: "shared")
export class NegativeEvidenceEntry
```

### 示例：构造负向证据条目

```el
import { NegativeEvidenceEntry } from "el:compiler/inputs/negative-evidence.el"
let entry = NegativeEvidenceEntry("local/tool.el", "missing")
console.stdout.writeLine(entry.candidatePath)
```

## NegativeEvidenceReceipt {#api-84feb237ab38322e592c}

源码：`src/stdlib/compiler/inputs/negative-evidence.el:41` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/compiler/inputs/negative-evidence.el#L41)

工具或输入搜索的负向证据回执。
保留探测顺序并按候选路径去重；验证时若任意先前缺失的候选路径现已出现，则立即报告首个遮蔽路径。

```el-signature
@assign(mode: "shared")
export class NegativeEvidenceReceipt
```

### 示例：记录缺失路径并验证是否被遮蔽

```el
import { NegativeEvidenceReceipt } from "el:compiler/inputs/negative-evidence.el"
let receipt = NegativeEvidenceReceipt()
receipt.recordMiss("local/tool.el")
let shadowed = receipt.validateWith((path: Text): Bool => path == "local/tool.el")
console.stdout.writeLine(shadowed isnot nil_t)
```
