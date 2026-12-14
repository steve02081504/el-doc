# time/parse.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/time.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 时间文本解析 {#api-aea21d0748edb0785cdf}

源码：`src/stdlib/time/parse.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/time/parse.el#L1)

解析常见时间文本并返回结构化字段。

## parseTime {#api-d1e2465e19b2276f6ee0}

源码：`src/stdlib/time/parse.el:90` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/time/parse.el#L90)

解析时间文本并返回字段、偏移和解析状态。

```el-signature
export fn parseTime(source: Text, mode: TimeParseMode): ParsedTime
```

**返回类型**：[`ParsedTime`](../../types.md#api-0d1958b2407e78d1230d)

**参数**：source 要解析的时间文本。

**参数**：mode RFC3339 要求 T 和明确的分钟级偏移或 Z。LocalOrOffset 还接受空格分隔、省略偏移与秒级偏移。

**失败与异常**：TimeError 包含失败种类和从零起算的标量位置。

### 示例：解析带 UTC 偏移的时间

```el
import { parseTime } from "el:time/parse.el"
parseTime("1970-01-01T00:00:00Z", .RFC3339).calendar.year
```
预期结果：1970。

**返回值**：ParsedTime，包含解析所得的 calendar 和 hasOffset。
