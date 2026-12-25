# settings/model.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/settings.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 设置快照与补丁模型 {#api-d7eaf383cbb133161af5}

源码：`src/stdlib/settings/model.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/settings/model.el#L1)

提供不可变结构化设置快照、字段候选和约束模型；按字段路径执行结构共享更新并生成可检测并发冲突的补丁，仅在持久化边界编解码无代码 EOL。

## freezeSettingsValue {#api-514dffb68c0ba5301ee9}

源码：`src/stdlib/settings/model.el:198` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/settings/model.el#L198)

将无代码纯数据（标量、数组、PlainData 或动态对象）递归冻结为不可变设置值。

```el-signature
export fn freezeSettingsValue(value): any
```

**返回类型**：[`any`](../../../../reference/language/types.md)

### 示例：递归冻结动态设置对象

```el
import { freezeSettingsValue } from "el:settings/model.el"
let frozen = freezeSettingsValue(@{ theme: "dark", zoom: 100 })
console.stdout.writeLine(frozen isnot nil_t)
```

```text
t
```

## settingsValueEquals {#api-cfe87ce52e59e4c5d2d5}

源码：`src/stdlib/settings/model.el:210` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/settings/model.el#L210)

对两个设置值执行结构判等；对象按成员键集合比较，不依赖键顺序。

```el-signature
export fn settingsValueEquals(left, right): Bool
```

**返回类型**：[`Bool`](../language/values.md#api-3f0af31783849ef30c6e)

### 示例：比较两棵不同键顺序的设置值树

```el
import { freezeSettingsValue, settingsValueEquals } from "el:settings/model.el"
let left = freezeSettingsValue(@{ a: 1, b: 2 })
let right = freezeSettingsValue(@{ b: 2, a: 1 })
console.stdout.writeLine(settingsValueEquals(left, right))
```

```text
t
```

## SettingsSnapshot {#api-b465752ff21c274428e5}

源码：`src/stdlib/settings/model.el:283` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/settings/model.el#L283)

不可变设置文档快照；可从文本解析，或以无文档的空快照开始。

```el-signature
export @assign(mode: "shared") class SettingsSnapshot
```

### 示例：创建一个无文档快照

```el
let snapshot = SettingsSnapshot()
```

## resolveSettingsPatch {#api-c80ade34e4e649b1dbff}

源码：`src/stdlib/settings/model.el:521` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/settings/model.el#L521)

先合并带来源的字段候选，再验证完整候选快照并生成补丁。基线中的已有值视为低于显式候选的取值；仅缺失字段采用默认值。

```el-signature
export fn resolveSettingsPatch(base: SettingsSnapshot, rules: SettingsFieldRule[], values: SettingsValue[], defaults: SettingsValue[]): SettingsPatch
```

**返回类型**：[`SettingsPatch`](../../types.md#api-16f01e4f88e27e324f6b)

### 示例：对空快照解析无字段补丁（需调用方提供对象或绑定）

```el
let patch = resolveSettingsPatch(SettingsSnapshot(), @[], @[], @[])
```
