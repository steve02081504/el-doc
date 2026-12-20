# text/text.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/text.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 成员总览

- [Text.replaceAll](#api-29663683ec276c29c64c)
- [Text.split](#api-571742e199721a51aeb1)
- [Text.splitOnce](#api-4a2ed1ffe88a0d259372)
- [Text.splitLastOnce](#api-bd69ed7e011b7aa7e604)
- [Text.compact](#api-f186aaf724ad8de13d29)
- [Text.byte_count](#api-13f81dad5b9b0b1e9d52)
- [Text.startsWith](#api-92f3f2d6c9caa632ff40)
- [Text.endsWith](#api-a0002f7421f94384e4e1)
- [Text.indexOf](#api-c4985f768195ddc70afb)
- [Text.lastIndexOf](#api-f86f9529c0d93a965eac)
- [Text.contains](#api-60a702a27df0fb3b6913)
- [Text.trimStartChars](#api-40bf6a75405790668ee3)
- [Text.trimEndChars](#api-3f97c8338da803f449ff)
- [Text.trimChars](#api-0d9def346f114d00852f)
- [Text.slice](#api-79542d4a724d1d48d0f4)

## 文本与字符 {#api-df8646ac427828d0bbf5}

源码：`src/stdlib/text/text.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/text.el#L1)

提供 Unicode 标量文本、切片、查找、分割和字符转换等操作。文本下标按标量计数，编码字节数另行统计。

<span id="api-57699486a79aacef58f4"></span>

## Text~type {#api-6116e54b075df026a90a}

源码：`src/stdlib/text/text.el:424` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/text.el#L424)

拥有 Unicode 标量序列的可变文本值；按值复制，UTF-8 字节数由 byte_count 单独提供。
裸文本视图装载时会复制其标量。切片与拼接可共享不可变 rope 节点，但得到独立 Text 值。
`.count` 返回以 Unicode 标量计的长度，`.byte_count` 返回 UTF-8 编码字节数。

```el-signature
@pure
@assign(mode: "copy")
@valueDomain(role: "text")
export class Text extends ResizableArray<element: Char>
```

### 示例：读取标量数与 UTF-8 字节数

```el
let text = "你好"
console.stdout.writeLine(text.count, " ", text.byte_count)
```
预期标准输出：
```text
2 6
```

## Text.replaceAll {#api-29663683ec276c29c64c}

源码：`src/stdlib/text/text.el:507` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/text.el#L507)

将文本中所有匹配项替换为指定内容，并返回新文本。

```el-signature
fn replaceAll(pattern, replacement): Text
```

**返回类型**：[`Text`](text.md#api-6116e54b075df026a90a)

**参数**：pattern 文本或文本模式。

**参数**：replacement 替换文本。

**返回值**：替换后的新文本。

### 示例：更换文件扩展名

```el
let renamed = "summary.txt".replaceAll(".txt", ".md")
console.stdout.writeLine(renamed)
```

## Text.split {#api-571742e199721a51aeb1}

源码：`src/stdlib/text/text.el:533` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/text.el#L533)

按文本分隔符或文本模式拆分内容，返回各段组成的数组。

```el-signature
fn split(pattern): Text[]
```

**返回类型**：[`Text`](text.md#api-6116e54b075df026a90a)[]

**参数**：pattern 文本分隔符或支持 split 的模式。

**返回值**：拆分结果数组。

### 示例：拆分路径

```el
let parts = "reports/2026/summary.txt".split("/")
console.stdout.writeLine(parts.join(" | "))
```

## Text.splitOnce {#api-4a2ed1ffe88a0d259372}

源码：`src/stdlib/text/text.el:560` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/text.el#L560)

按首次匹配的文本分隔符拆分，保留后续分隔符。

```el-signature
fn splitOnce(separator: Text)
```

**参数**：separator 按 indexOf 的规则匹配；空分隔符在开头匹配。

**返回值**：两个 Text 字段 before 和 after；未匹配时返回 nil。

### 示例：截取键值对，保留值里的等号

```el
let setting = "theme=dark=extra".splitOnce("=")
if (setting isnot nil_t) console.stdout.writeLine(setting.before, ": ", setting.after)
```

## Text.splitLastOnce {#api-bd69ed7e011b7aa7e604}

源码：`src/stdlib/text/text.el:575` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/text.el#L575)

按最后一次匹配的文本分隔符拆分，保留此前出现的分隔符。

```el-signature
fn splitLastOnce(separator: Text)
```

**参数**：separator 按 lastIndexOf 的规则匹配；空分隔符在末尾匹配。

**返回值**：两个 Text 字段 before 和 after；未匹配时返回 nil。

### 示例：按最后一个分隔符拆分选择器

```el
let parts = "a/b.el#Category".splitLastOnce("#")
if (parts isnot nil_t) console.stdout.writeLine(parts.before, ": ", parts.after)
```

## Text.compact {#api-f186aaf724ad8de13d29}

源码：`src/stdlib/text/text.el:779` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/text.el#L779)

展平当前 rope，释放本值对多余片段及编码缓存的持有，保持字符宽度。

```el-signature
override fn compact()
```

### 示例：整理文本存储

```el
let text = "hello" + " world"
text.compact()
```

## Text.byte_count {#api-13f81dad5b9b0b1e9d52}

源码：`src/stdlib/text/text.el:796` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/text.el#L796)

返回文本编码为 UTF-8 后占用的字节数。

```el-signature
get byte_count(): Integer
```

**返回类型**：[`Integer`](../platform/machine/integer.md#api-45690472287900730a5f)

**返回值**：UTF-8 字节数；这与 Unicode 标量数量不同。

### 示例：比较字符数与字节数

```el
let text = "你好"
console.stdout.writeLine(text.count, " ", text.byte_count)
```

## Text.startsWith {#api-92f3f2d6c9caa632ff40}

源码：`src/stdlib/text/text.el:880` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/text.el#L880)

判断文本是否以给定前缀开头。

```el-signature
fn startsWith(prefix: Text): Bool
```

**返回类型**：[`Bool`](../language/values.md#api-3f0af31783849ef30c6e)

**参数**：prefix 要检查的前缀。

**返回值**：匹配时为真，否则为假；空前缀总是匹配。

### 示例：检查目录前缀

```el
console.stdout.writeLine("reports/2026".startsWith("reports"))
```

## Text.endsWith {#api-a0002f7421f94384e4e1}

源码：`src/stdlib/text/text.el:892` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/text.el#L892)

判断文本是否以给定后缀结尾。

```el-signature
fn endsWith(suffix: Text): Bool
```

**返回类型**：[`Bool`](../language/values.md#api-3f0af31783849ef30c6e)

**参数**：suffix 要检查的后缀。

**返回值**：匹配时为真，否则为假；空后缀总是匹配。

### 示例：检查文本扩展名

```el
console.stdout.writeLine("summary.txt".endsWith(".txt"))
```

## Text.indexOf {#api-c4985f768195ddc70afb}

源码：`src/stdlib/text/text.el:906` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/text.el#L906)

查找子串，返回首个匹配的标量下标，未找到为 nil。

```el-signature
fn indexOf(needle: Text, start: UnsignedInteger = 0): UnsignedInteger | nil_t
```

**返回类型**：[`UnsignedInteger`](../number/integer-types.md#api-463502a3ebd53d95a880) | [`nil_t`](../language/values.md#api-86357ad50ef0535f6333)

**参数**：needle 要查找的子串。

**参数**：start 起始标量下标，默认 0；非有限、非整数或超出范围的起点抛出 RangeError。空子串在有效起点返回该下标。

### 示例：从指定下标查找重复出现的子串

```el
let text = "one two one"
console.stdout.writeLine(text.indexOf("one", 1))
```

## Text.lastIndexOf {#api-f86f9529c0d93a965eac}

源码：`src/stdlib/text/text.el:921` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/text.el#L921)

在 [0, end) 范围内从右向左查找子串，返回最后一个完整匹配的标量下标，未找到为 nil。

```el-signature
fn lastIndexOf(needle: Text, end: UnsignedInteger | nil_t = nil): UnsignedInteger | nil_t
```

**返回类型**：[`UnsignedInteger`](../number/integer-types.md#api-463502a3ebd53d95a880) | [`nil_t`](../language/values.md#api-86357ad50ef0535f6333)

**参数**：needle 要查找的子串。

**参数**：end 结束标量边界（不含），默认为文本长度；超出范围抛出 RangeError。空子串返回该边界。

### 示例：查找最后一次出现的子串

```el
let text = "one two one"
console.stdout.writeLine(text.lastIndexOf("one"))
```

## Text.contains {#api-60a702a27df0fb3b6913}

源码：`src/stdlib/text/text.el:1001` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/text.el#L1001)

判断文本是否包含给定子串。

```el-signature
fn contains(needle: Text): Bool
```

**返回类型**：[`Bool`](../language/values.md#api-3f0af31783849ef30c6e)

**参数**：needle 要查找的子串。

**返回值**：包含时为真，否则为假；空子串总是包含在内。

### 示例：检查路径年份

```el
console.stdout.writeLine("reports/2026".contains("2026"))
```

## Text.trimStartChars {#api-40bf6a75405790668ee3}

源码：`src/stdlib/text/text.el:1025` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/text.el#L1025)

从开头移除属于给定字符集合的连续标量，返回文本值，不修改接收者。

```el-signature
fn trimStartChars(characters: Text): Text
```

**返回类型**：[`Text`](text.md#api-6116e54b075df026a90a)

**参数**：characters 要移除的字符集合；空文本不移除任何字符。

**返回值**：去除开头匹配标量后的文本。

### 示例：去除路径开头分隔符

```el
console.stdout.writeLine("///reports".trimStartChars("/"))
console.stdout.writeLine("abc".trimStartChars(""))
```
预期标准输出：
```text
reports
abc
```

## Text.trimEndChars {#api-3f97c8338da803f449ff}

源码：`src/stdlib/text/text.el:1046` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/text.el#L1046)

从末尾移除属于给定字符集合的连续标量，返回文本值，不修改接收者。

```el-signature
fn trimEndChars(characters: Text): Text
```

**返回类型**：[`Text`](text.md#api-6116e54b075df026a90a)

**参数**：characters 要移除的字符集合；空文本不移除任何字符。

**返回值**：去除末尾匹配标量后的文本。

### 示例：去除路径末尾分隔符

```el
console.stdout.writeLine("reports///".trimEndChars("/"))
console.stdout.writeLine("abc".trimEndChars(""))
```
预期标准输出：
```text
reports
abc
```

## Text.trimChars {#api-0d9def346f114d00852f}

源码：`src/stdlib/text/text.el:1067` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/text.el#L1067)

从两端移除属于给定字符集合的连续标量，返回文本值，不修改接收者。

```el-signature
fn trimChars(characters: Text): Text
```

**返回类型**：[`Text`](text.md#api-6116e54b075df026a90a)

**参数**：characters 要移除的字符集合；空文本不移除任何字符。

**返回值**：去除两端匹配标量后的文本。

### 示例：去除路径两端分隔符

```el
console.stdout.writeLine("///reports///".trimChars("/"))
console.stdout.writeLine("abc".trimChars(""))
```
预期标准输出：
```text
reports
abc
```

## Text.slice {#api-79542d4a724d1d48d0f4}

源码：`src/stdlib/text/text.el:1155` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/text.el#L1155)

复制指定标量下标区间。

```el-signature
fn slice(range): Text
```

**返回类型**：[`Text`](text.md#api-6116e54b075df026a90a)

**参数**：range 半开或闭合的整数下标区间。

**返回值**：新文本值，反向区间返回空文本。

**失败与异常**：区间越界时抛出 RangeError；编译期可判定的越界直接报错。

### 示例：取文本前缀

```el
console.stdout.writeLine("reports/2026".slice(0..7))
```

## text_scalar {#api-0d11d4c56187bc5fad70}

源码：`src/stdlib/text/text.el:1320` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/text.el#L1320)

将 Unicode 标量值转换为只含该标量的文本；拒绝代理项和超出 Unicode 范围的值。

```el-signature
export fn text_scalar(value: Integer): Text
```

**返回类型**：[`Text`](text.md#api-6116e54b075df026a90a)

**参数**：value Unicode 标量数值，范围为 0 到 1114111，且不在代理项区间内。

**返回值**：含一个 Unicode 标量的 Text。

**失败与异常**：EncodingError 当 value 不是 Unicode 标量时。

### 示例：从码点构造文本

```el
console.stdout.writeLine(text_scalar(20013))
```
预期标准输出：
```text
中
```

## TextView {#api-5684c75000d17c66817d}

源码：`src/stdlib/text/text.el:1426` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/text.el#L1426)

只读 Unicode 标量视图。可用 for 按标量遍历，enumerate、findEntry 和 findLastEntry 的下标从视图起点算起。
固定宽度的视图产出相同宽度的 Char。

```el-signature
@assign(mode: "copy")
export class TextView
```

### 示例：从 Unicode 文本取一个不复制内容的范围视图

```el
import { TextRangeView } from "el:text/text.el"
let source = Text("甲乙丙")
let view: TextView = TextRangeView(source, 1..3)
console.stdout.writeLine(view.toText())
```

## TextRangeView {#api-ea0b39b574895c30c0b7}

源码：`src/stdlib/text/text.el:1530` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/text.el#L1530)

Text 的只读标量范围视图。下标从视图起点算起，来源退役或区间被截断后拒绝读取。

```el-signature
@assign(mode: "copy")
export class TextRangeView extends TextView
```

### 示例：读取原文本中的两个标量

```el
import { TextRangeView } from "el:text/text.el"
let source = Text("甲乙丙")
let view = TextRangeView(source, 1..3)
console.stdout.writeLine(view.toText())
```

## TextView~constraints {#api-0c1cf6c54bcc86167e47}

源码：`src/stdlib/text/text.el:1643` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/text.el#L1643)

创建只读 TextView 类型；可固定元素统一宽度 ditWidth 和非负的标量数量 size。
固定宽度要求来源宽度相同，固定长度要求请求的视图长度相同。

```el-signature
export fn TextView(ditWidth = 0, size = nil): type
```

**返回类型**：[`type`](../../../../reference/language/types.md)

**参数**：ditWidth 固定的元素宽度；0 表示沿用来源宽度。

**参数**：size 固定的 Unicode 标量数量；省略时长度动态。

**返回值**：具有指定宽度和长度约束的只读 TextView 类型。

**失败与异常**：RangeError 构造的视图不满足固定宽度、长度或范围约束时。

### 示例：从文本创建固定长度视图

```el
let source = "hello"
let View = TextView<size: 2>
let view = View(source, 1..3)
console.stdout.writeLine(view.count)
```
预期标准输出：
```text
2
```

## Text~constraints {#api-82ffe95d03da0efc6fde}

源码：`src/stdlib/text/text.el:1702` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/text.el#L1702)

创建受约束的 Text 类型。ditWidth 固定统一元素宽度，size 固定非负的 Unicode 标量数量。
固定宽度构造和写入会检查字符声明宽度及标量值，固定长度文本不能改变长度。

```el-signature
export fn Text(ditWidth = 0, size = nil): type
```

**返回类型**：[`type`](../../../../reference/language/types.md)

**参数**：ditWidth 固定元素宽度，必须能容纳构造和写入的字符；0 表示动态宽度。

**参数**：size 固定 Unicode 标量数量；省略时长度动态。

**返回值**：满足给定约束的 Text 类型。

**失败与异常**：RangeError 初始值不满足宽度/长度约束，或操作试图违反固定约束时。

### 示例：创建固定宽度文本

```el
let NarrowText = Text<ditWidth: 16>
let text = NarrowText("EL")
console.stdout.writeLine(text.count, " ", text.ditWidth())
```
预期标准输出：
```text
2 16
```
