# time/diff.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/time.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 成员总览

- [TimeDiff.fromSeconds](#api-62b95603923cea16866e)
- [TimeDiff.fromMilliseconds](#api-3a85823603d7183d752e)

## 时间差 {#api-47aaf27b8c898de3f07b}

源码：`src/stdlib/time/diff.el:2` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/time/diff.el#L2)

表示固定时长和日历月差，并提供与时间单位的转换。

## TimeDiff {#api-b00bf50a6dead7622a2a}

源码：`src/stdlib/time/diff.el:31` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/time/diff.el#L31)

表示固定时长或日历月差；日历月只有结合日期和时区才能解析为固定时长。

```el-signature
export class TimeDiff extends TextOperand
```

**参数**：nanoseconds 固定纳秒分量。

**参数**：calendarMonths 日历月分量。

### 示例：创建固定时长

```el
import { TimeDiff } from "el:time/diff.el"
let delay = 5s
console.stdout.writeLine(delay.totalSeconds)
```

## TimeDiff.fromSeconds {#api-62b95603923cea16866e}

源码：`src/stdlib/time/diff.el:48` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/time/diff.el#L48)

将运行期的秒数精确换算为固定时长；不足整纳秒时沿用构造函数的校验。

```el-signature
fn fromSeconds(seconds: Number): TimeDiff
```

**返回类型**：[`TimeDiff`](diff.md#api-b00bf50a6dead7622a2a)

### 示例：把一秒半换算成固定时长

```el
import { TimeDiff } from "el:time/diff.el"
let delay: TimeDiff = TimeDiff.fromSeconds(Number(3) / 2)
console.stdout.writeLine(delay.fixedNanoseconds)
```

## TimeDiff.fromMilliseconds {#api-3a85823603d7183d752e}

源码：`src/stdlib/time/diff.el:57` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/time/diff.el#L57)

将运行期的毫秒数精确换算为固定时长，要求结果是整纳秒。

```el-signature
fn fromMilliseconds(milliseconds: Number): TimeDiff
```

**返回类型**：[`TimeDiff`](diff.md#api-b00bf50a6dead7622a2a)

### 示例：把运行时测得的毫秒数换成固定时长

```el
import { TimeDiff } from "el:time/diff.el"
let sample: TimeDiff = TimeDiff.fromMilliseconds(Number(250) + 1 / 2)
console.stdout.writeLine(sample.fixedNanoseconds)
```
