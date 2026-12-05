# i18n/components.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/i18n.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 成员总览

- [I18n.locale](#api-e955a6b3337c03bf7666)
- [I18n.component](#api-89cce114011aeb3977e5)
- [I18n.updateComponent](#api-4f4f1282ce01926d79f4)

## 本地化组件 {#api-da444ef3500c4faf3bd0}

源码：`src/stdlib/i18n/components.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/i18n/components.el#L1)

从模块资源目录登记完整语言包。组件版本和语言选择一起发布，已有消息快照可继续读取原版本。

## I18n {#api-8e3c55212f41124e7e33}

源码：`src/stdlib/i18n/components.el:36` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/i18n/components.el#L36)

独立的本地化服务。省略初始语言时，从环境及宿主语言设置选择。

```el-signature
export @assign(mode: "shared") class I18n extends LocalizedMessageOwner
```

### 示例：创建独立服务

```el
import { I18n } from "el:i18n"
let messages = I18n()
```

## I18n.locale {#api-e955a6b3337c03bf7666}

源码：`src/stdlib/i18n/components.el:56` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/i18n/components.el#L56)

当前首选语言。应用提供语言选择时，可以给此属性赋值覆盖环境选择。

```el-signature
get locale(): Text
```

**返回类型**：[`Text`](../text/text.md#api-6116e54b075df026a90a)

### 示例：读取共享服务的语言偏好

```el
import { i18n } from "el:i18n"
let language = i18n.locale
```

## I18n.component {#api-89cce114011aeb3977e5}

源码：`src/stdlib/i18n/components.el:121` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/i18n/components.el#L121)

从目录加载并登记一组消息。每种语言由一份 `.eol` 或 `.eod` 文件提供。

```el-signature
@discardable fn component(name: Text, source: LocaleDirectory, fallback: Text = "en-US", schema: ComponentSchema | nil_t = nil): ResourceSnapshot
```

**返回类型**：[`ResourceSnapshot`](../../types.md#api-d2866d6ec39efc4417ff)

**参数**：name 组件名，也是消息键的首段。

**参数**：source 可直接传路径字符串。相对路径以提供实参的源码模块资源为基址，运行时确定的路径也可直接传入。

**参数**：fallback 首选语言缺失时使用的完整语言包。

**参数**：schema 可选的消息键、参数和内容槽合同。省略时取回退包的合同。

**返回值**：发布后的资源快照。仅登记时可省略接收返回值。

**失败与异常**：组件已登记、文件无法加载、语言包不符合合同或发布时发生版本冲突。

### 示例：登记与源码模块同目录的语言包

```el
import { i18n } from "el:i18n"
i18n.component("editor", "./locales")
```

参见：[i18n/components::I18n.updateComponent](components.md#api-4f4f1282ce01926d79f4)

## I18n.updateComponent {#api-4f4f1282ce01926d79f4}

源码：`src/stdlib/i18n/components.el:136` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/i18n/components.el#L136)

原子替换已登记组件的语言包。新包须与现有消息合同兼容。

```el-signature
@discardable fn updateComponent(name: Text, source: LocaleDirectory, fallback: Text | nil_t = nil, schema: ComponentSchema | nil_t = nil): ResourceSnapshot
```

**返回类型**：[`ResourceSnapshot`](../../types.md#api-d2866d6ec39efc4417ff)

**参数**：name 已登记的组件名。

**参数**：source 资源目录路径，沿用组件登记的解析规则。

**参数**：fallback 省略时沿用组件原有的回退语言。

**参数**：schema 省略时沿用组件原有的消息合同。

**返回值**：更新后的资源快照。

**失败与异常**：组件未登记、加载或合同校验失败、发布时发生版本冲突。订阅回调的失败携带已提交版本。

### 示例：从运行时选择的目录更新已登记组件

```el
import { i18n } from "el:i18n"
fn reloadEditor(directory: Text) { i18n.updateComponent("editor", directory) }
```

参见：[i18n/components::I18n.component](components.md#api-89cce114011aeb3977e5)

## i18n {#api-87b0de347b1fce77f774}

源码：`src/stdlib/i18n/components.el:186` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/i18n/components.el#L186)

默认的本地化服务，导入方共享组件和语言偏好。独立会话可以构造自己的 `I18n`。

```el-signature
export const i18n = I18n()
```

**类型**：[`I18n`](components.md#api-8e3c55212f41124e7e33)

### 示例：在模块中导入共享服务

```el
import { i18n } from "el:i18n"
```

参见：[i18n/components::I18n](components.md#api-8e3c55212f41124e7e33)
