# language/contracts.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/language.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 语言合同属性 {#api-3d44080cdfa13dcb6627}

源码：`src/stdlib/language/contracts.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/language/contracts.el#L1)

语言合同属性相关接口。

## assign {#api-7df99f92d8ed036a4e2a}

源码：`src/stdlib/language/contracts.el:15` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/language/contracts.el#L15)

声明类型的赋值与所有权模式；这是编译器识别的属性声明，不是运行期函数。

```el-signature
export @builtin:khaz:attribute:assign fn assign()
```

### 示例：用法

```el
import { assign } from "el:language/contracts.el"
@assign(mode: "copy")
class Point { let x: Number = 0 }
```

## sync {#api-dedb92c7de9674b67da2}

源码：`src/stdlib/language/contracts.el:31` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/language/contracts.el#L31)

声明可调用值的同步合同；这是编译器识别的属性声明。

```el-signature
export @builtin:khaz:attribute:sync fn sync()
```

### 示例：用法

```el
import { sync } from "el:language/contracts.el"
@sync fn identity(value: Number): Number { return value }
```

## logicalModel {#api-4c08eae56d43b160f0d7}

源码：`src/stdlib/language/contracts.el:104` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/language/contracts.el#L104)

声明类型的受检数学逻辑模型投影（K 层）；这是编译器识别的属性声明。

```el-signature
export @builtin:qeth:attribute:logical:model fn logicalModel()
```

### 示例：在关闭默认环境的模块中显式引入模型属性

```el
import { logicalModel } from "el:language/contracts.el"
```

## factRule {#api-d136c89442b06c3d5b68}

源码：`src/stdlib/language/contracts.el:112` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/language/contracts.el#L112)

用 .Logical、.Bridged 或 .Runtime 声明事实推导规则所属的层。

```el-signature
export @builtin:qeth:attribute:fact:rule fn factRule()
```

### 示例：为规则声明同时引入属性和分层类型

```el
import { factRule } from "el:language/contracts.el"
import { FactLayer } from "el:language/representation-plan.el"
let runtimeLayer: FactLayer = .Runtime
```

## representationPlan {#api-4e8a2d44e4b509166166}

源码：`src/stdlib/language/contracts.el:119` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/language/contracts.el#L119)

登记类型的库级表示规划提供者（KHAZ 固定协议）；这是编译器识别的属性声明。

```el-signature
export @builtin:khaz:provider:representation:plan fn representationPlan()
```

### 示例：分别引入注册属性和数值规划器

```el
import { representationPlan } from "el:language/contracts.el"
import { planNumber } from "el:number/representation-plan.el"
```
