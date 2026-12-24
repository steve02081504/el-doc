# collections/graphs/egraph.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/collections.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 成员总览

- [ENode.canonicalKey](#api-59b09eb657a4ede8198c)
- [ENode.equals](#api-e738d12dc504be0f7949)
- [ENode.withChildren](#api-ea1fe64d6ea243a73bb1)
- [EPattern.variable](#api-edb643023bf96057a896)
- [EPattern.node](#api-12da286af4205cfb2ae6)
- [ExtractedExpr.toText](#api-0d1b483a35f448e09a67)
- [EGraph.classCount](#api-b86fb1387f12488a573a)
- [EGraph.nodeCount](#api-eb45e89e79f9a5ef1616)
- [EGraph.find](#api-fa2490f760197adde976)
- [EGraph.equivalent](#api-5093cf3ea4065073903c)
- [EGraph.add](#api-00bdb11db348bfa3df70)
- [EGraph.addLeaf](#api-e3cdb9e85ff0ebd9d3d1)
- [EGraph.union](#api-c1c1f74129821df61333)
- [EGraph.rebuild](#api-d2ad60a3fe05245a4663)
- [EGraph.matchPattern](#api-b9d823c4fefbdf0b9fae)
- [EGraph.applyRule](#api-d9ee9ef7eac4317b7512)
- [EGraph.saturate](#api-17e21a0cdca2d3ed0f47)
- [EGraph.extract](#api-d7a0542a0797cb219f99)

## 等价图与等价饱和 {#api-0288da9257d6b901329d}

源码：`src/stdlib/collections/graphs/egraph.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/graphs/egraph.el#L1)

提供基于并查集、hashcons 与同余闭包维护的等价图（E-Graph），支持模式匹配、批量重写、等价饱和与最小代价提取。

## ENode {#api-6875c6e02231b14e339c}

源码：`src/stdlib/collections/graphs/egraph.el:42` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/graphs/egraph.el#L42)

等价图中的单个表达式节点，保存算子名称及子节点对应的 e-class 编号。

```el-signature
@assign(mode: "copy")
export class ENode
```

### 示例：构造加法节点并生成规范键

```el
import { ENode } from "el:collections/graphs/egraph.el"
let node = ENode("+", @[0, 1])
console.stdout.writeLine(node.canonicalKey())
```

## ENode.canonicalKey {#api-59b09eb657a4ede8198c}

源码：`src/stdlib/collections/graphs/egraph.el:60` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/graphs/egraph.el#L60)

返回用于 hashcons 索引的无冲突规范键；算子名以长度前缀分隔，避免特殊字符碰撞。

```el-signature
fn canonicalKey(): Text
```

**返回类型**：[`Text`](../../text/text.md#api-6116e54b075df026a90a)

### 示例：生成节点的规范键

```el
import { ENode } from "el:collections/graphs/egraph.el"
let node = ENode("+", @[0, 1])
console.stdout.writeLine(node.canonicalKey())
```

## ENode.equals {#api-e738d12dc504be0f7949}

源码：`src/stdlib/collections/graphs/egraph.el:78` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/graphs/egraph.el#L78)

判断两个节点是否具有相同的算子与完全一致的子节点序列。

```el-signature
fn equals(other: ENode): Bool
```

**返回类型**：[`Bool`](../../language/values.md#api-3f0af31783849ef30c6e)

### 示例：比较两个节点是否相等

```el
import { ENode } from "el:collections/graphs/egraph.el"
let left = ENode("+", @[0, 1])
let right = ENode("+", @[0, 1])
console.stdout.writeLine(left.equals(right))
```

## ENode.withChildren {#api-ea1fe64d6ea243a73bb1}

源码：`src/stdlib/collections/graphs/egraph.el:96` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/graphs/egraph.el#L96)

保持当前算子不变，使用给定子节点编号构造新的节点。

```el-signature
fn withChildren(children: Number[]): ENode
```

**返回类型**：[`ENode`](egraph.md#api-6875c6e02231b14e339c)

### 示例：替换节点的子节点编号

```el
import { ENode } from "el:collections/graphs/egraph.el"
let node = ENode("+", @[0, 1])
let updated = node.withChildren(@[2, 3])
console.stdout.writeLine(updated.canonicalKey())
```

## EPattern {#api-30edb39c600b8ffab6d7}

源码：`src/stdlib/collections/graphs/egraph.el:108` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/graphs/egraph.el#L108)

重写规则使用的表达式模式，可以是模式变量或带子模式的构造节点。

```el-signature
@assign(mode: "shared")
export class EPattern
```

### 示例：构造匹配 x + 0 的模式

```el
import { EPattern } from "el:collections/graphs/egraph.el"
let pattern = EPattern.node("+", @[EPattern.variable("x"), EPattern.node("0")])
console.stdout.writeLine(pattern.op)
```

## EPattern.variable {#api-edb643023bf96057a896}

源码：`src/stdlib/collections/graphs/egraph.el:130` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/graphs/egraph.el#L130)

创建一个模式变量，可匹配任意单个 e-class。

```el-signature
static fn variable(name: Text): EPattern
```

**返回类型**：[`EPattern`](egraph.md#api-30edb39c600b8ffab6d7)

### 示例：创建模式变量

```el
import { EPattern } from "el:collections/graphs/egraph.el"
let x = EPattern.variable("x")
console.stdout.writeLine(x.name)
```

## EPattern.node {#api-12da286af4205cfb2ae6}

源码：`src/stdlib/collections/graphs/egraph.el:141` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/graphs/egraph.el#L141)

创建一个构造节点模式，按算子名与子模式列表匹配 e-node。

```el-signature
static fn node(op: Text, children: EPattern[] = @[]): EPattern
```

**返回类型**：[`EPattern`](egraph.md#api-30edb39c600b8ffab6d7)

### 示例：创建构造节点模式

```el
import { EPattern } from "el:collections/graphs/egraph.el"
let pattern = EPattern.node("+", @[EPattern.variable("x"), EPattern.node("0")])
console.stdout.writeLine(pattern.op)
```

## ERewriteRule {#api-024fef4831374f8a7710}

源码：`src/stdlib/collections/graphs/egraph.el:154` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/graphs/egraph.el#L154)

等价饱和使用的重写规则，由规则名、左部模式与右部模板组成。

```el-signature
@assign(mode: "shared")
export class ERewriteRule
```

### 示例：定义加法右单位元规则

```el
import { EPattern, ERewriteRule } from "el:collections/graphs/egraph.el"
let x = EPattern.variable("x")
let rule = ERewriteRule("add-zero", EPattern.node("+", @[x, EPattern.node("0")]), x)
console.stdout.writeLine(rule.name)
```

## EPatternMatch {#api-c3c7beae518e7dc20e01}

源码：`src/stdlib/collections/graphs/egraph.el:178` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/graphs/egraph.el#L178)

模式在等价图中的一次匹配结果，包含命中的规范根 e-class 编号与变量绑定表。

```el-signature
@assign(mode: "shared")
export class EPatternMatch
```

### 示例：构造并读取模式匹配结果

```el
import { Map } from "el:collections/maps/hash-map.el"
import { EPatternMatch } from "el:collections/graphs/egraph.el"
let bindings = Map<key: Text, value: Number>()
bindings.set("x", 0)
let matched = EPatternMatch(1, bindings)
console.stdout.writeLine(matched.root)
```

## ExtractedExpr {#api-93c0ba507a61997b30ac}

源码：`src/stdlib/collections/graphs/egraph.el:197` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/graphs/egraph.el#L197)

从等价图中提取出的具体表达式树及其最小代价。

```el-signature
@assign(mode: "shared")
export class ExtractedExpr
```

### 示例：访问提取出的表达式算子与代价

```el
import { ExtractedExpr } from "el:collections/graphs/egraph.el"
let expr = ExtractedExpr("x", @[], 1)
console.stdout.writeLine(expr.cost)
```

## ExtractedExpr.toText {#api-0d1b483a35f448e09a67}

源码：`src/stdlib/collections/graphs/egraph.el:217` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/graphs/egraph.el#L217)

将提取结果格式化为便于调试阅读的表达式文本。

```el-signature
fn toText(): Text
```

**返回类型**：[`Text`](../../text/text.md#api-6116e54b075df026a90a)

### 示例：格式化提取的表达式为文本

```el
import { ExtractedExpr } from "el:collections/graphs/egraph.el"
let expr = ExtractedExpr("+", @[ExtractedExpr("x", @[], 1), ExtractedExpr("1", @[], 1)], 3)
console.stdout.writeLine(expr.toText())
```

## EGraph {#api-6f5b468130419633326a}

源码：`src/stdlib/collections/graphs/egraph.el:281` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/graphs/egraph.el#L281)

等价图（E-Graph）实现，维护等价类划分、规范化节点表及同余闭包，支持等价饱和与最优表达式提取。

```el-signature
@assign(mode: "shared")
export class EGraph
```

### 示例：使用等价饱和化简 x + 0

```el
import { EGraph, ENode, EPattern, ERewriteRule } from "el:collections/graphs/egraph.el"
let graph = EGraph()
let x = graph.addLeaf("x")
let zero = graph.addLeaf("0")
let expr = graph.add(ENode("+", @[x, zero]))
let vx = EPattern.variable("x")
let rule = ERewriteRule("add-zero", EPattern.node("+", @[vx, EPattern.node("0")]), vx)
graph.saturate(@[rule])
let best = graph.extract(expr)
console.stdout.writeLine(best.op)
```

## EGraph.classCount {#api-b86fb1387f12488a573a}

源码：`src/stdlib/collections/graphs/egraph.el:303` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/graphs/egraph.el#L303)

返回当前活跃的规范等价类数量。

```el-signature
get classCount(): Number
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)

### 示例：查询活跃等价类数量

```el
import { EGraph } from "el:collections/graphs/egraph.el"
let graph = EGraph()
graph.addLeaf("x")
console.stdout.writeLine(graph.classCount)
```

## EGraph.nodeCount {#api-eb45e89e79f9a5ef1616}

源码：`src/stdlib/collections/graphs/egraph.el:313` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/graphs/egraph.el#L313)

返回当前 hashcons 中维护的规范 e-node 数量。

```el-signature
get nodeCount(): Number
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)

### 示例：查询规范节点数量

```el
import { EGraph } from "el:collections/graphs/egraph.el"
let graph = EGraph()
graph.addLeaf("x")
console.stdout.writeLine(graph.nodeCount)
```

## EGraph.find {#api-fa2490f760197adde976}

源码：`src/stdlib/collections/graphs/egraph.el:339` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/graphs/egraph.el#L339)

查找给定 e-class 编号对应的规范代表编号，并执行路径压缩；越界或非法编号抛出 RangeError。

```el-signature
fn find(id: Number): Natural
```

**返回类型**：[`Natural`](../../number/integer-types.md#api-463502a3ebd53d95a880)

### 示例：查找等价类的规范代表编号

```el
import { EGraph } from "el:collections/graphs/egraph.el"
let graph = EGraph()
let a = graph.addLeaf("a")
let b = graph.addLeaf("b")
graph.union(a, b)
console.stdout.writeLine(graph.find(a) == graph.find(b))
```

## EGraph.equivalent {#api-5093cf3ea4065073903c}

源码：`src/stdlib/collections/graphs/egraph.el:362` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/graphs/egraph.el#L362)

判断两个 e-class 编号当前是否属于同一个等价类。

```el-signature
fn equivalent(first: Number, second: Number): Bool
```

**返回类型**：[`Bool`](../../language/values.md#api-3f0af31783849ef30c6e)

### 示例：判断两个等价类是否等价

```el
import { EGraph } from "el:collections/graphs/egraph.el"
let graph = EGraph()
let a = graph.addLeaf("a")
let b = graph.addLeaf("b")
graph.union(a, b)
console.stdout.writeLine(graph.equivalent(a, b))
```

## EGraph.add {#api-00bdb11db348bfa3df70}

源码：`src/stdlib/collections/graphs/egraph.el:375` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/graphs/egraph.el#L375)

规范化子节点并向等价图加入节点；若规范节点已存在于 hashcons 中，返回其所属等价类编号，否则新建等价类。

```el-signature
fn add(node: ENode): Number
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)

### 示例：向等价图加入表达式节点

```el
import { EGraph, ENode } from "el:collections/graphs/egraph.el"
let graph = EGraph()
let x = graph.addLeaf("x")
let id = graph.add(ENode("neg", @[x]))
console.stdout.writeLine(id)
```

## EGraph.addLeaf {#api-e3cdb9e85ff0ebd9d3d1}

源码：`src/stdlib/collections/graphs/egraph.el:411` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/graphs/egraph.el#L411)

便捷添加无子节点的叶子节点并返回其等价类编号。

```el-signature
fn addLeaf(op: Text): Number
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)

### 示例：添加叶子节点

```el
import { EGraph } from "el:collections/graphs/egraph.el"
let graph = EGraph()
let x = graph.addLeaf("x")
console.stdout.writeLine(x)
```

## EGraph.union {#api-c1c1f74129821df61333}

源码：`src/stdlib/collections/graphs/egraph.el:425` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/graphs/egraph.el#L425)

合并两个等价类并将合并后的代表类加入待修复工作表；返回合并后的规范等价类编号。

```el-signature
@discardable
	fn union(first: Number, second: Number): Number
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)

### 示例：合并两个等价类

```el
import { EGraph } from "el:collections/graphs/egraph.el"
let graph = EGraph()
let a = graph.addLeaf("a")
let b = graph.addLeaf("b")
let root = graph.union(a, b)
console.stdout.writeLine(root)
```

## EGraph.rebuild {#api-d2ad60a3fe05245a4663}

源码：`src/stdlib/collections/graphs/egraph.el:520` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/graphs/egraph.el#L520)

执行同余闭包（Congruence Closure），循环重新规范化受影响的父节点并触发级联合并直至不动点。

```el-signature
fn rebuild()
```

### 示例：合并后修复同余闭包

```el
import { EGraph, ENode } from "el:collections/graphs/egraph.el"
let graph = EGraph()
let a = graph.addLeaf("a")
let b = graph.addLeaf("b")
let fa = graph.add(ENode("f", @[a]))
let fb = graph.add(ENode("f", @[b]))
graph.union(a, b)
graph.rebuild()
console.stdout.writeLine(graph.equivalent(fa, fb))
```

## EGraph.matchPattern {#api-b9d823c4fefbdf0b9fae}

源码：`src/stdlib/collections/graphs/egraph.el:613` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/graphs/egraph.el#L613)

在当前所有活跃等价类中检索满足模式的全部匹配，每项给出规范根等价类与变量绑定映射。

```el-signature
fn matchPattern(pattern: EPattern): EPatternMatch[]
```

**返回类型**：[`EPatternMatch`](egraph.md#api-c3c7beae518e7dc20e01)[]

### 示例：在等价图中检索模式匹配

```el
import { EGraph, ENode, EPattern } from "el:collections/graphs/egraph.el"
let graph = EGraph()
let x = graph.addLeaf("x")
let zero = graph.addLeaf("0")
graph.add(ENode("+", @[x, zero]))
let matches = graph.matchPattern(EPattern.node("+", @[EPattern.variable("x"), EPattern.node("0")]))
console.stdout.writeLine(matches.count)
```

## EGraph.applyRule {#api-d9ee9ef7eac4317b7512}

源码：`src/stdlib/collections/graphs/egraph.el:653` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/graphs/egraph.el#L653)

对单条重写规则先完成只读批量匹配，再统一实例化右部并合并等价类；返回本次触发的新增节点与合并次数之和。

```el-signature
@discardable
	fn applyRule(rule: ERewriteRule): Number
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)

### 示例：应用单条重写规则

```el
import { EGraph, ENode, EPattern, ERewriteRule } from "el:collections/graphs/egraph.el"
let graph = EGraph()
let x = graph.addLeaf("x")
let zero = graph.addLeaf("0")
graph.add(ENode("+", @[x, zero]))
let vx = EPattern.variable("x")
let rule = ERewriteRule("add-zero", EPattern.node("+", @[vx, EPattern.node("0")]), vx)
console.stdout.writeLine(graph.applyRule(rule))
```

## EGraph.saturate {#api-17e21a0cdca2d3ed0f47}

源码：`src/stdlib/collections/graphs/egraph.el:685` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/graphs/egraph.el#L685)

循环批量应用规则并执行同余闭包修复，直至图达到饱和或耗尽最大迭代轮数；返回实际执行的重写轮数。

```el-signature
@discardable
	fn saturate(rules: ERewriteRule[], maxIterations: Number = 64): Number
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)

### 示例：执行等价饱和迭代

```el
import { EGraph, ENode, EPattern, ERewriteRule } from "el:collections/graphs/egraph.el"
let graph = EGraph()
let x = graph.addLeaf("x")
let zero = graph.addLeaf("0")
graph.add(ENode("+", @[x, zero]))
let vx = EPattern.variable("x")
let rule = ERewriteRule("add-zero", EPattern.node("+", @[vx, EPattern.node("0")]), vx)
console.stdout.writeLine(graph.saturate(@[rule]))
```

## EGraph.extract {#api-d7a0542a0797cb219f99}

源码：`src/stdlib/collections/graphs/egraph.el:750` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/graphs/egraph.el#L750)

通过不动点最小代价分析从指定根等价类提取最优表达式树；默认节点代价为 1 + sum(childCosts)。

```el-signature
fn extract(root: Number, costFn: (fn(ENode, Number[]): Number) | nil_t = nil): ExtractedExpr
```

**返回类型**：[`ExtractedExpr`](egraph.md#api-93c0ba507a61997b30ac)

### 示例：提取最小代价表达式

```el
import { EGraph, ENode } from "el:collections/graphs/egraph.el"
let graph = EGraph()
let x = graph.addLeaf("x")
let zero = graph.addLeaf("0")
let sum = graph.add(ENode("+", @[x, zero]))
graph.union(sum, x)
graph.rebuild()
console.stdout.writeLine(graph.extract(sum).toText())
```
