# text/rope.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/text.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 成员总览

- [Rope.empty](#api-b79b5f6298e2e2de9c8c)
- [Rope.fromText](#api-36f27bfc8c269c5ad8dc)
- [Rope.length](#api-4a41a96a909f408646b3)
- [Rope.isEmpty](#api-33f9ceaa138e1fafedd9)
- [Rope.lineCount](#api-95a964dfd6c7ceb1f587)
- [Rope.concat](#api-c879cf6c60cdbe967455)
- [Rope.split](#api-0c8651c45aab3ea1e2fd)
- [Rope.insert](#api-718f37b38641abdfda06)
- [Rope.delete](#api-4f247e3a68190a5dbd9d)
- [Rope.slice](#api-c2db8536a458ece21856)
- [Rope.charAt](#api-539d687850c93385ef45)
- [Rope.lineOfOffset](#api-ae8ab42cde22830dd89f)
- [Rope.offsetOfLine](#api-015ee30c208260ff37f8)
- [Rope.lineAt](#api-c5105d9dc7b12ad94f87)
- [Rope.toText](#api-1c1dd2640a6d9fc77e5d)

## 持久化绳索文本 {#api-e7bc9c46671ad3220a3e}

源码：`src/stdlib/text/rope.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/rope.el#L1)

提供不可变、结构共享的 AVL 平衡二叉树文本结构（Rope），支持对数复杂度的拼接、切分、插入、删除、切片、按偏移查字符以及行列映射。

## RopeSplit {#api-fb4e2e8d77645074d8b3}

源码：`src/stdlib/text/rope.el:69` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/rope.el#L69)

表示 `Rope.split` 返回的左右两段绳索。

```el-signature
@assign(mode: "shared")
export class RopeSplit
```

### 示例：切分绳索并读取左右两段

```el
import { Rope } from "el:text/rope.el"
let parts = Rope.fromText("hello world").split(5)
let leftText = parts.left.toText()
let rightText = parts.right.toText()
```

## Rope {#api-4e805555612944f5e5a5}

源码：`src/stdlib/text/rope.el:88` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/rope.el#L88)

不可变、结构共享的 AVL 平衡二叉树文本结构。
叶节点保存分块 `Text`，内部节点维护子树长度、换行数与树高，保证 $O(\log n)$ 深度。

```el-signature
@assign(mode: "shared")
export class Rope
```

### 示例：构造并编辑持久化绳索

```el
import { Rope } from "el:text/rope.el"
let rope: Rope = Rope.fromText("hello world").insert(5, ",")
let text = rope.toText()
```

## Rope.empty {#api-b79b5f6298e2e2de9c8c}

源码：`src/stdlib/text/rope.el:225` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/rope.el#L225)

返回空绳索。

```el-signature
static fn empty(): Rope
```

**返回类型**：[`Rope`](rope.md#api-4e805555612944f5e5a5)

**返回值**：长度为 0 的 `Rope`。

### 示例：创建空绳索

```el
import { Rope } from "el:text/rope.el"
let rope = Rope.empty()
```

## Rope.fromText {#api-36f27bfc8c269c5ad8dc}

源码：`src/stdlib/text/rope.el:237` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/rope.el#L237)

从 `Text` 构造平衡绳索；大文本自动切分为合理大小的叶块。

```el-signature
static fn fromText(text: Text): Rope
```

**返回类型**：[`Rope`](rope.md#api-4e805555612944f5e5a5)

**参数**：text 源文本。

**返回值**：包含 `text` 内容的 `Rope`。

### 示例：从文本构造绳索

```el
import { Rope } from "el:text/rope.el"
let rope = Rope.fromText("hello\nworld")
```

## Rope.length {#api-4a41a96a909f408646b3}

源码：`src/stdlib/text/rope.el:251` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/rope.el#L251)

绳索中的 Unicode 标量数，与 `Text` 索引一致。

```el-signature
get length(): Number
```

**返回类型**：[`Number`](../number/number.md#api-3cc24d3ef702e8652fb4)

### 示例：读取绳索长度

```el
import { Rope } from "el:text/rope.el"
let rope: Rope = Rope.fromText("hello")
let len = rope.length
```

## Rope.isEmpty {#api-33f9ceaa138e1fafedd9}

源码：`src/stdlib/text/rope.el:262` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/rope.el#L262)

判断绳索是否为空。

```el-signature
get isEmpty(): Bool
```

**返回类型**：[`Bool`](../language/values.md#api-3f0af31783849ef30c6e)

### 示例：判断绳索是否为空

```el
import { Rope } from "el:text/rope.el"
let rope: Rope = Rope.empty()
let empty = rope.isEmpty
```

## Rope.lineCount {#api-95a964dfd6c7ceb1f587}

源码：`src/stdlib/text/rope.el:273` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/rope.el#L273)

绳索中的逻辑行数（换行符数加一）。

```el-signature
get lineCount(): Number
```

**返回类型**：[`Number`](../number/number.md#api-3cc24d3ef702e8652fb4)

### 示例：读取绳索行数

```el
import { Rope } from "el:text/rope.el"
let rope: Rope = Rope.fromText("a\nb\nc")
let lines = rope.lineCount
```

## Rope.concat {#api-c879cf6c60cdbe967455}

源码：`src/stdlib/text/rope.el:286` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/rope.el#L286)

将另一段绳索拼接到当前绳索末尾，返回新的平衡绳索。

```el-signature
fn concat(other: Rope): Rope
```

**返回类型**：[`Rope`](rope.md#api-4e805555612944f5e5a5)

**参数**：other 要拼接的右侧绳索。

**返回值**：拼接后的新 `Rope`。

### 示例：拼接两段绳索

```el
import { Rope } from "el:text/rope.el"
let left: Rope = Rope.fromText("hello ")
let joined = left.concat(Rope.fromText("world"))
```

## Rope.split {#api-0c8651c45aab3ea1e2fd}

源码：`src/stdlib/text/rope.el:320` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/rope.el#L320)

在指定标量偏移处将绳索切分为左右两段。

```el-signature
fn split(index: Number): RopeSplit
```

**返回类型**：[`RopeSplit`](rope.md#api-fb4e2e8d77645074d8b3)

**参数**：index 切分位置，合法范围为 `0..=length`。

**返回值**：包含左右两段的 `RopeSplit`。

**失败与异常**：偏移非有限整数或越界时抛出 `RangeError`。

### 示例：按偏移切分绳索

```el
import { Rope } from "el:text/rope.el"
let rope: Rope = Rope.fromText("abcdef")
let parts = rope.split(3)
```

## Rope.insert {#api-718f37b38641abdfda06}

源码：`src/stdlib/text/rope.el:336` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/rope.el#L336)

在指定标量偏移处插入文本，返回新绳索。

```el-signature
fn insert(index: Number, text: Text): Rope
```

**返回类型**：[`Rope`](rope.md#api-4e805555612944f5e5a5)

**参数**：index 插入位置，合法范围为 `0..=length`。

**参数**：text 要插入的文本。

**返回值**：插入后的新 `Rope`。

**失败与异常**：偏移非有限整数或越界时抛出 `RangeError`。

### 示例：在指定偏移处插入文本

```el
import { Rope } from "el:text/rope.el"
let rope: Rope = Rope.fromText("helo")
let updated = rope.insert(3, "l")
```

## Rope.delete {#api-4f247e3a68190a5dbd9d}

源码：`src/stdlib/text/rope.el:354` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/rope.el#L354)

删除半开标量区间 `[start, end)` 内的文本，返回新绳索。

```el-signature
fn delete(start: Number, end: Number): Rope
```

**返回类型**：[`Rope`](rope.md#api-4e805555612944f5e5a5)

**参数**：start 起始偏移。

**参数**：end 结束偏移（不含）。

**返回值**：删除指定区间后的新 `Rope`。

**失败与异常**：区间端点非有限整数、越界或 `start > end` 时抛出 `RangeError`。

### 示例：删除指定区间文本

```el
import { Rope } from "el:text/rope.el"
let rope: Rope = Rope.fromText("hello world")
let trimmed = rope.delete(5, 11)
```

## Rope.slice {#api-c2db8536a458ece21856}

源码：`src/stdlib/text/rope.el:376` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/rope.el#L376)

提取半开标量区间 `[start, end)` 对应的新绳索。

```el-signature
fn slice(start: Number, end: Number): Rope
```

**返回类型**：[`Rope`](rope.md#api-4e805555612944f5e5a5)

**参数**：start 起始偏移。

**参数**：end 结束偏移（不含）。

**返回值**：对应子区间的 `Rope`。

**失败与异常**：区间端点非有限整数、越界或 `start > end` 时抛出 `RangeError`。

### 示例：提取子区间绳索

```el
import { Rope } from "el:text/rope.el"
let rope: Rope = Rope.fromText("hello world")
let sub = rope.slice(0, 5)
```

## Rope.charAt {#api-539d687850c93385ef45}

源码：`src/stdlib/text/rope.el:396` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/rope.el#L396)

返回指定标量下标处的单标量文本。

```el-signature
fn charAt(index: Number): Text
```

**返回类型**：[`Text`](text.md#api-6116e54b075df026a90a)

**参数**：index 标量下标，合法范围为 `0..<length`。

**返回值**：单标量 `Text`。

**失败与异常**：下标非有限整数或越界时抛出 `RangeError`。

### 示例：按下标读取单个字符

```el
import { Rope } from "el:text/rope.el"
let rope: Rope = Rope.fromText("abc")
let ch = rope.charAt(1)
```

## Rope.lineOfOffset {#api-ae8ab42cde22830dd89f}

源码：`src/stdlib/text/rope.el:424` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/rope.el#L424)

计算指定标量偏移所在的 0-based 行号。

```el-signature
fn lineOfOffset(offset: Number): Number
```

**返回类型**：[`Number`](../number/number.md#api-3cc24d3ef702e8652fb4)

**参数**：offset 标量偏移，合法范围为 `0..=length`。

**返回值**：0-based 行号。

**失败与异常**：偏移非有限整数或越界时抛出 `RangeError`。

### 示例：查询偏移所在行号

```el
import { Rope } from "el:text/rope.el"
let rope: Rope = Rope.fromText("ab\ncd")
let line = rope.lineOfOffset(4)
```

## Rope.offsetOfLine {#api-015ee30c208260ff37f8}

源码：`src/stdlib/text/rope.el:455` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/rope.el#L455)

计算指定 0-based 行号对应的行首标量偏移。

```el-signature
fn offsetOfLine(lineIndex: Number): Number
```

**返回类型**：[`Number`](../number/number.md#api-3cc24d3ef702e8652fb4)

**参数**：lineIndex 0-based 行号，合法范围为 `0..<lineCount`。

**返回值**：该行起始标量偏移。

**失败与异常**：行号非有限整数或越界时抛出 `RangeError`。

### 示例：查询行首标量偏移

```el
import { Rope } from "el:text/rope.el"
let rope: Rope = Rope.fromText("ab\ncd")
let offset = rope.offsetOfLine(1)
```

## Rope.lineAt {#api-c5105d9dc7b12ad94f87}

源码：`src/stdlib/text/rope.el:486` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/rope.el#L486)

返回指定 0-based 行的文本内容，不含尾部换行符 `\n`。

```el-signature
fn lineAt(lineIndex: Number): Text
```

**返回类型**：[`Text`](text.md#api-6116e54b075df026a90a)

**参数**：lineIndex 0-based 行号，合法范围为 `0..<lineCount`。

**返回值**：该行文本。

**失败与异常**：行号非有限整数或越界时抛出 `RangeError`。

### 示例：读取指定行文本

```el
import { Rope } from "el:text/rope.el"
let rope: Rope = Rope.fromText("first\nsecond")
let second = rope.lineAt(1)
```

## Rope.toText {#api-1c1dd2640a6d9fc77e5d}

源码：`src/stdlib/text/rope.el:512` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/rope.el#L512)

将整棵绳索物化为连续的 `Text`。

```el-signature
fn toText(): Text
```

**返回类型**：[`Text`](text.md#api-6116e54b075df026a90a)

**返回值**：包含全部内容的 `Text`。

### 示例：将绳索转换为文本

```el
import { Rope } from "el:text/rope.el"
let rope: Rope = Rope.fromText("hello")
let text = rope.toText()
```
