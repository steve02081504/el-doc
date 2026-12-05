# causal-data/calendar.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/causal-data.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 成员总览

- [ZoneRulesSnapshot.resolve](#api-74f93d50bdb8bad34c11)

## 时区规则快照 {#api-e335fc9b9a6bc7109b7b}

源码：`src/stdlib/causal-data/calendar.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/causal-data/calendar.el#L1)

从指定时段的时区规则解析本地时间。

## ZoneRulesSnapshot {#api-305d275ba76686f0817d}

源码：`src/stdlib/causal-data/calendar.el:36` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/causal-data/calendar.el#L36)

保存指定时段的时区规则。转换时刻已经排序，初始偏移从时段起点起生效。

```el-signature
export @assign(mode: "shared") @readonly(fields: t) class ZoneRulesSnapshot
```

### 示例：记录一段 UTC 规则

```el
// @external exampleStart: Time, exampleEnd: Time
import { ZoneRulesSnapshot } from "el:causal-data/calendar.el"
let rules = ZoneRulesSnapshot("utc", exampleStart, exampleEnd, 0)
console.stdout.writeLine(rules.identity)
```

## ZoneRulesSnapshot.resolve {#api-74f93d50bdb8bad34c11}

源码：`src/stdlib/causal-data/calendar.el:109` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/causal-data/calendar.el#L109)

用快照中的偏移解析本地时间。重叠或缺失时刻的选择与 `Time.fromCalendar` 相同。

```el-signature
fn resolve(local: CalendarTime, resolution: TimeResolution = TimeResolution.Reject): Time
```

**返回类型**：[`Time`](../../types.md#api-ce10b5a4325f411830eb)

### 示例：解析规则覆盖区间里的本地时间

```el
// @external exampleStart: Time, exampleEnd: Time, exampleLocalTime: CalendarTime
import { ZoneRulesSnapshot } from "el:causal-data/calendar.el"
let rules = ZoneRulesSnapshot("utc", exampleStart, exampleEnd, 0)
let instant = rules.resolve(exampleLocalTime)
```
