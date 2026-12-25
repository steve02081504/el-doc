# user-interface/model.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/user-interface.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 成员总览

- [Definition.theme](#api-5faf0a2c3aefbf7d59fd)
- [Definition.textStyles](#api-17b4cb6f496ef3775518)
- [Definition.accessibilityName](#api-1a52e6beceb9104ba8b1)
- [Definition.textMask](#api-b3f8e6d993e4cc443109)

## 界面对象模型 {#api-df995c8f898cdfd44f5d}

源码：`src/stdlib/user-interface/model.el:27` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/model.el#L27)

以 Definition 与带键 Edge 组成可复用的界面对象图；布局、事件与绘制阶段读取这份模型。

## LayoutStyle {#api-531edebc70e3c82ee7a8}

源码：`src/stdlib/user-interface/model.el:58` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/model.el#L58)

描述节点的流向、间距、尺寸约束、权重、换行与滚动溢出策略；属性变更会发布变化通知。

```el-signature
@assign(mode: "shared")
export class LayoutStyle
```

### 示例：设置行布局和间距

```el
let style = LayoutStyle()
style.flow = .Row
style.gap = 8
```

## Definition {#api-92b8f0fb1d93b4e22dc2}

源码：`src/stdlib/user-interface/model.el:194` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/model.el#L194)

一个可观察的界面定义节点，保存元素种类、文本、标识、样式、主题、监听器和子边。

```el-signature
@assign(mode: "shared")
export class Definition
```

### 示例：创建并配置标签

```el
import { element } from "el:user-interface/index.el"
let title = element(.Label, "app.welcome", "title")
title.enabled = t
```

## Definition.theme {#api-5faf0a2c3aefbf7d59fd}

源码：`src/stdlib/user-interface/model.el:217` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/model.el#L217)

可选的局部语义 Theme，按当前出现位置参与父子主题解析。

```el-signature
let theme: Theme | nil_t
```

**类型**：[`Theme`](theme/model.md#api-4939dff60d04f5b1808b) | [`nil_t`](../language/values.md#api-86357ad50ef0535f6333)

### 示例：为根节点设置主色（需调用方提供对象或绑定）

```el
title.theme = Theme(@{primary: 0x80A7F0})
```

## Definition.textStyles {#api-17b4cb6f496ef3775518}

源码：`src/stdlib/user-interface/model.el:257` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/model.el#L257)

标签、按钮和未掩蔽输入框的语义颜色范围，使用当前定义文本的半开 Unicode 标量索引。修改文本会清除旧范围。

```el-signature
get textStyles(): TextStyleSpan[]
```

**返回类型**：[`TextStyleSpan`](text-style-span.md#api-dccbb4a2ddbad7e58592)[]

### 示例：标记标签中的代码片段

```el
import { Definition, TextStyleSpan, element } from "el:user-interface/"
let label: Definition = element(.Label, "app.help")
label.textStyles = @[TextStyleSpan(3, 7, "code")]
```

## Definition.accessibilityName {#api-1a52e6beceb9104ba8b1}

源码：`src/stdlib/user-interface/model.el:288` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/model.el#L288)

用 setAccessibilityName 设置名称，读取时返回当前译文。挂载后随语言更新。

```el-signature
get accessibilityName(): Text
```

**返回类型**：[`Text`](../text/text.md#api-6116e54b075df026a90a)

### 示例：给仅显示符号的按钮提供操作名称

```el
import { Definition, element } from "el:user-interface/"
let button: Definition = element(.Button, "app.plus")
button.setAccessibilityName("app.addItem")
```

## Definition.textMask {#api-b3f8e6d993e4cc443109}

源码：`src/stdlib/user-interface/model.el:315` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/model.el#L315)

用一个 Unicode 标量替代每个绘制的文本标量。设置后，输入框跳过热字符串匹配。

```el-signature
get textMask(): Text | nil_t
```

**返回类型**：[`Text`](../text/text.md#api-6116e54b075df026a90a) | [`nil_t`](../language/values.md#api-86357ad50ef0535f6333)

### 示例：掩蔽输入框的显示文本

```el
let password = element(.Input)
password.textMask = "•"
```

## GuiEvent {#api-d0161616ebcc781b1631}

源码：`src/stdlib/user-interface/model.el:413` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/model.el#L413)

一次 GUI 输入事件的可变传播状态与载荷；监听器可停止传播或阻止默认处理。

```el-signature
@assign(mode: "shared")
export class GuiEvent
```

### 示例：在监听器中阻止默认行为

```el
// @external sampleButton: Definition
on(sampleButton, .Click, (event: GuiEvent) => event.preventDefault())
```

## on {#api-bec5c16251ba4e97600c}

源码：`src/stdlib/user-interface/model.el:483` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/model.el#L483)

为定义节点注册指定类型的事件监听器，可选择在捕获阶段运行。

```el-signature
export fn on(element: Definition, kind: GuiEventKind, action: fn(GuiEvent): nil_t, capture: Bool = f)
```

**参数**：element 接收事件的界面定义。

**参数**：kind 事件类型，例如 `.Click`、`.Input` 或 `.ItemActivate`。

**参数**：action 接收 GuiEvent 的回调。

**参数**：capture 为真时在捕获阶段调用。

### 示例：注册按钮点击处理

```el
// @external sampleButton: Definition, status: Definition
on(sampleButton, .Click, (event: GuiEvent) => status.setText("app.clicked"))
```

## element {#api-8fd177f7546412758246}

源码：`src/stdlib/user-interface/model.el:497` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/model.el#L497)

创建布局容器或文本控件。图标、矢量图和位图由各自的构造器提供资源。

```el-signature
export fn element(kind: ElementKind, text: Text | LocalizedMessage | LocalizedContent | UnlocalizedTextContent | nil_t = nil, id: Text = ""): Definition
```

**返回类型**：[`Definition`](model.md#api-92b8f0fb1d93b4e22dc2)

**参数**：kind 支持的元素种类。

**参数**：text 完整资源键或 i18n 内容。

**参数**：id 可选的查找标识。

**返回值**：新建的共享 Definition。

**失败与异常**：传入需要专用构造器的图像种类时抛出 GUI 错误。

### 示例：生成一个带标识的按钮

```el
let save = element(.Button, "app.save", "save")
```

## label {#api-74210693dd3ba429f81b}

源码：`src/stdlib/user-interface/model.el:524` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/model.el#L524)

创建用于显示文本的标签定义。

```el-signature
export fn label(text: Text | LocalizedMessage | LocalizedContent | UnlocalizedTextContent, id: Text = ""): Definition
```

**返回类型**：[`Definition`](model.md#api-92b8f0fb1d93b4e22dc2)

**参数**：text 完整资源键或 i18n 内容。

**参数**：id 可选的节点标识。

### 示例：创建问候标签

```el
import { label } from "el:user-interface/"
let greeting = label("app.greeting")
```

## input {#api-4c809bf86e4614195e8f}

源码：`src/stdlib/user-interface/model.el:533` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/model.el#L533)

创建可编辑的单行文本输入定义。

```el-signature
export fn input(text: Text | LocalizedMessage | LocalizedContent | UnlocalizedTextContent | nil_t = nil, id: Text = ""): Definition
```

**返回类型**：[`Definition`](model.md#api-92b8f0fb1d93b4e22dc2)

**参数**：text 完整资源键或 i18n 内容，缺省为空。

**参数**：id 可选的节点标识。

### 示例：创建空的姓名框

```el
import { input } from "el:user-interface/"
let nameField = input(id: "name")
```

## button {#api-cde9db4de9290eaf80ac}

源码：`src/stdlib/user-interface/model.el:546` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/model.el#L546)

创建按钮；onClick 接收目标或冒泡阶段的点击事件。

```el-signature
export fn button(text: Text | LocalizedMessage | LocalizedContent | UnlocalizedTextContent, onClick: (fn(GuiEvent): nil_t) | nil_t = nil, id: Text = ""): Definition
```

**返回类型**：[`Definition`](model.md#api-92b8f0fb1d93b4e22dc2)

### 示例：在点击时更新标签

```el
import { GuiEvent, label, button } from "el:user-interface/"
let status = label("app.ready")
let save = button("app.save", onClick: (event: GuiEvent) => { status.setText("app.saved") })
```

## keyed {#api-970a70f44fb6846edccc}

源码：`src/stdlib/user-interface/model.el:559` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/model.el#L559)

将显式键和子定义配成一条可用于 column 的子边。键的唯一性在同一父节点内检查。

```el-signature
export fn keyed(key: Text, child: Definition): Edge
```

**返回类型**：[`Edge`](../../types.md#api-911cca92b98415bc5fe8)

**参数**：key 在父节点内标识本次挂载的键。

**参数**：child 要挂载的子定义。

### 示例：用显式键挂载文本框

```el
import { column, keyed, input } from "el:user-interface/"
let form = column(@[keyed("name", input())])
```

## column {#api-ad08bcc7e036e4e05885}

源码：`src/stdlib/user-interface/model.el:567` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/model.el#L567)

子定义可重复挂载。自动键只在本次构造时分配，移动边时沿用原键。

```el-signature
export fn column(children: (Definition | Edge)[], gap: Number | nil_t = nil, padding: Number | nil_t = nil): Definition
```

**返回类型**：[`Definition`](model.md#api-92b8f0fb1d93b4e22dc2)

### 示例：组合普通子定义和有名子边

```el
import { column, keyed, label, input } from "el:user-interface/"
let form = column(@[label("app.name"), keyed("name", input())], gap: 8)
```

## ChildEdgeEdit {#api-56ca6e6dc79d6e795046}

源码：`src/stdlib/user-interface/model.el:610` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/model.el#L610)

描述批量子边编辑。第三个参数为定义时追加，为数字时移动到最终索引，省略时按键删除。

```el-signature
@assign(mode: "shared")
export class ChildEdgeEdit
```

### 示例：按键创建追加标签的编辑

```el
import { ChildEdgeEdit, element } from "el:user-interface/"
let root = element(.Column)
let edit = ChildEdgeEdit(root, "heading", element(.Label, "app.settings"))
```

## editChildren {#api-0506041f7050f5478eb7}

源码：`src/stdlib/user-interface/model.el:680` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/model.el#L680)

在同一个 GUI 状态域中按给定顺序批量编辑父节点。先校验整批，再更新所有受影响父节点，随后每个父节点发布一次通知。
校验失败不改变子边或发布通知。订阅回调的异常在提交之后报告。
提交替换父节点的子边数组，保留未删除的边对象。

```el-signature
export fn editChildren(edits: ChildEdgeEdit[]): Bool
```

**返回类型**：[`Bool`](../language/values.md#api-3f0af31783849ef30c6e)

**返回值**：至少一次编辑生效时为真。

### 示例：批量添加标题和说明

```el
import { ChildEdgeEdit, editChildren, element } from "el:user-interface/"
let root = element(.Column)
discard(editChildren(@[
	ChildEdgeEdit(root, "heading", element(.Label, "app.settings")),
	ChildEdgeEdit(root, "hint", element(.Label, "app.settingsHint"))
]))
```

## appendChild {#api-cdf7dba1323f03ef85c8}

源码：`src/stdlib/user-interface/model.el:716` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/model.el#L716)

将目标定义作为带键子边追加到父节点，并发布父节点变化。

```el-signature
export fn appendChild(parent: Definition, key: Text, target: Definition)
```

**参数**：parent 接收新子边的定义。

**参数**：key 在该父节点内唯一的子边键。

**参数**：target 被引用的子定义；定义可在多个位置复用。

**失败与异常**：同一父节点已有相同 key 时抛出错误。

### 示例：组装窗口内容

```el
let root = element(.Column)
appendChild(root, "heading", element(.Label, "app.settings"))
```

## removeChild {#api-89c99015e38050658540}

源码：`src/stdlib/user-interface/model.el:729` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/model.el#L729)

按子边键移除第一个匹配项；未找到时不修改模型。

```el-signature
export fn removeChild(parent: Definition, key: Text): Bool
```

**返回类型**：[`Bool`](../language/values.md#api-3f0af31783849ef30c6e)

**参数**：parent 要修改的父定义。

**参数**：key 要移除的边键。

**返回值**：找到并移除时为真，否则为假。

### 示例：移除可选说明行

```el
// @external root: Definition
let removed = removeChild(root, "hint")
```

## moveChild {#api-0a122f09a5627320ce81}

源码：`src/stdlib/user-interface/model.el:744` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/model.el#L744)

将已有子边移动到指定的最终索引；这是重排，不会创建新的边。

```el-signature
export fn moveChild(parent: Definition, key: Text, destination: Number)
```

**参数**：parent 子边所属父定义。

**参数**：key 要移动的边键。

**参数**：destination 移动完成后的零起始索引。

**失败与异常**：key 不存在或目标索引无效时抛出错误，子边顺序保持不变。

### 示例：将第二项移到首位

```el
// @external root: Definition
moveChild(root, "second", 0)
```
