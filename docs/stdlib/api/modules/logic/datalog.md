# logic/datalog.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/logic.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 成员总览

- [DatalogTerm.constant](#api-4da4db534d82cb9ee76c)
- [DatalogTerm.variable](#api-9dea704c59e41e4acc28)
- [DatalogSolver.addFact](#api-80e327b5136fdfb3c458)
- [DatalogSolver.addRule](#api-6c5c440a8c1713affb18)
- [DatalogSolver.solve](#api-dfc9cce37a6553235c5d)
- [DatalogSolver.query](#api-cc72f65c02dd7fa29964)
- [DatalogSolver.contains](#api-de15fde49a461bc9c1bb)
- [DatalogSolver.factCount](#api-1dd415280f3e7166ef00)
- [DatalogSolver.totalFactCount](#api-617109fffabf100103fb)
- [DatalogSolver.iterations](#api-0a9971a6e73d1be23f81)

## 半朴素 Datalog 求解器 {#api-ab2150733ed6948aaefd}

源码：`src/stdlib/logic/datalog.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/logic/datalog.el#L1)

提供基于半朴素不动点求值（Semi-Naive Evaluation）的 Datalog 规则推导与查询引擎。

## DatalogTerm {#api-0337ab2d11566af7c11f}

源码：`src/stdlib/logic/datalog.el:121` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/logic/datalog.el#L121)

Datalog 原子中的项，可表示常量值或逻辑变量。

```el-signature
export @assign(mode: "copy") class DatalogTerm
```

### 示例：构造常量与变量项

```el
let node = DatalogTerm.constant("a")
let varX = DatalogTerm.variable("X")
```

## DatalogTerm.constant {#api-4da4db534d82cb9ee76c}

源码：`src/stdlib/logic/datalog.el:141` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/logic/datalog.el#L141)

构造一个表示常量的 Datalog 项。

```el-signature
static fn constant(value: Text): DatalogTerm
```

**返回类型**：[`DatalogTerm`](datalog.md#api-0337ab2d11566af7c11f)

**参数**：value 常量文本值。

**返回值**：常量项。

### 示例：构造常量项

```el
import { DatalogTerm } from "el:logic/datalog.el"
let term = DatalogTerm.constant("alice")
```

## DatalogTerm.variable {#api-9dea704c59e41e4acc28}

源码：`src/stdlib/logic/datalog.el:152` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/logic/datalog.el#L152)

构造一个表示变量的 Datalog 项。

```el-signature
static fn variable(name: Text): DatalogTerm
```

**返回类型**：[`DatalogTerm`](datalog.md#api-0337ab2d11566af7c11f)

**参数**：name 变量名称，须非空。

**返回值**：变量项。

### 示例：构造变量项

```el
import { DatalogTerm } from "el:logic/datalog.el"
let term = DatalogTerm.variable("X")
```

## DatalogAtom {#api-17553e6cfcc17bdc40b4}

源码：`src/stdlib/logic/datalog.el:164` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/logic/datalog.el#L164)

Datalog 原子，由谓词名称与有序项列表组成。

```el-signature
export @assign(mode: "shared") class DatalogAtom
```

### 示例：构造关系原子

```el
let edge = DatalogAtom("edge", @[DatalogTerm.variable("X"), DatalogTerm.variable("Y")])
```

## DatalogRule {#api-98ef81a86a9f2973014d}

源码：`src/stdlib/logic/datalog.el:188` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/logic/datalog.el#L188)

Datalog 推导规则 `head :- body_0, ..., body_{k-1}`。

```el-signature
export @assign(mode: "shared") class DatalogRule
```

### 示例：构造传递闭包规则

```el
let x = DatalogTerm.variable("X")
let y = DatalogTerm.variable("Y")
let z = DatalogTerm.variable("Z")
let rule = DatalogRule(DatalogAtom("path", @[x, z]), @[DatalogAtom("path", @[x, y]), DatalogAtom("edge", @[y, z])])
```

## DatalogSolver {#api-1e41297cb0bd4d010969}

源码：`src/stdlib/logic/datalog.el:216` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/logic/datalog.el#L216)

半朴素不动点 Datalog 求解器，支持增量添加基事实、安全规则校验与最小不动点推导。

```el-signature
export @assign(mode: "shared") class DatalogSolver
```

### 示例：求解图可达性

```el
let solver = DatalogSolver()
solver.addFact("edge", @["a", "b"])
solver.addFact("edge", @["b", "c"])
let x = DatalogTerm.variable("X")
let y = DatalogTerm.variable("Y")
let z = DatalogTerm.variable("Z")
solver.addRule(DatalogRule(DatalogAtom("path", @[x, y]), @[DatalogAtom("edge", @[x, y])]))
solver.addRule(DatalogRule(DatalogAtom("path", @[x, z]), @[DatalogAtom("path", @[x, y]), DatalogAtom("edge", @[y, z])]))
solver.solve()
```

## DatalogSolver.addFact {#api-80e327b5136fdfb3c458}

源码：`src/stdlib/logic/datalog.el:237` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/logic/datalog.el#L237)

插入一条基事实并按元组内容去重；新事实将进入待传播 delta 集合。

```el-signature
@discardable fn addFact(predicate: Text, tuple: Text[]): Bool
```

**返回类型**：[`Bool`](../language/values.md#api-3f0af31783849ef30c6e)

**参数**：predicate 谓词名称。

**参数**：tuple 常量元组。

**返回值**：新事实插入成功时为真，已存在时为假。

### 示例：添加基事实

```el
import { DatalogSolver } from "el:logic/datalog.el"
let solver = DatalogSolver()
let inserted = solver.addFact("edge", @["a", "b"])
```

## DatalogSolver.addRule {#api-6c5c440a8c1713affb18}

源码：`src/stdlib/logic/datalog.el:256` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/logic/datalog.el#L256)

添加一条推导规则并校验规则安全性（head 中的变量均须出现在 body 中）；空 body 规则视为基事实。

```el-signature
fn addRule(rule: DatalogRule)
```

**参数**：rule 要添加的 Datalog 规则。

### 示例：添加推导规则

```el
import { DatalogAtom, DatalogRule, DatalogSolver, DatalogTerm } from "el:logic/datalog.el"
let solver = DatalogSolver()
let x = DatalogTerm.variable("X")
let y = DatalogTerm.variable("Y")
solver.addRule(DatalogRule(DatalogAtom("path", @[x, y]), @[DatalogAtom("edge", @[x, y])]))
```

## DatalogSolver.solve {#api-dfc9cce37a6553235c5d}

源码：`src/stdlib/logic/datalog.el:381` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/logic/datalog.el#L381)

执行半朴素不动点求值，直到不再产生新事实或达到最大迭代轮数。

```el-signature
@discardable fn solve(maxIterations: Number = 10000): Number
```

**返回类型**：[`Number`](../number/number.md#api-3cc24d3ef702e8652fb4)

**参数**：maxIterations 允许执行的最大半朴素迭代轮数，默认 10000。

**返回值**：本次调用实际执行的半朴素迭代轮数。

### 示例：执行不动点求解

```el
import { DatalogAtom, DatalogRule, DatalogSolver, DatalogTerm } from "el:logic/datalog.el"
let solver = DatalogSolver()
solver.addFact("edge", @["a", "b"])
let x = DatalogTerm.variable("X")
let y = DatalogTerm.variable("Y")
solver.addRule(DatalogRule(DatalogAtom("path", @[x, y]), @[DatalogAtom("edge", @[x, y])]))
let rounds = solver.solve()
```

## DatalogSolver.query {#api-cc72f65c02dd7fa29964}

源码：`src/stdlib/logic/datalog.el:441` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/logic/datalog.el#L441)

查询指定谓词当前已推导出的全部元组。

```el-signature
fn query(predicate: Text): Text[][]
```

**返回类型**：[`Text`](../text/text.md#api-6116e54b075df026a90a)[][]

**参数**：predicate 谓词名称。

**返回值**：元组列表副本。

### 示例：查询谓词的全部元组

```el
import { DatalogSolver } from "el:logic/datalog.el"
let solver = DatalogSolver()
solver.addFact("edge", @["a", "b"])
let edges = solver.query("edge")
```

## DatalogSolver.contains {#api-de15fde49a461bc9c1bb}

源码：`src/stdlib/logic/datalog.el:457` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/logic/datalog.el#L457)

判断指定谓词与元组是否已在当前事实集合中。

```el-signature
fn contains(predicate: Text, tuple: Text[]): Bool
```

**返回类型**：[`Bool`](../language/values.md#api-3f0af31783849ef30c6e)

**参数**：predicate 谓词名称。

**参数**：tuple 待查询元组。

**返回值**：存在时为真。

### 示例：判断事实是否存在

```el
import { DatalogSolver } from "el:logic/datalog.el"
let solver = DatalogSolver()
solver.addFact("edge", @["a", "b"])
let exists = solver.contains("edge", @["a", "b"])
```

## DatalogSolver.factCount {#api-1dd415280f3e7166ef00}

源码：`src/stdlib/logic/datalog.el:472` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/logic/datalog.el#L472)

返回指定谓词当前已知的事实数量。

```el-signature
fn factCount(predicate: Text): Number
```

**返回类型**：[`Number`](../number/number.md#api-3cc24d3ef702e8652fb4)

**参数**：predicate 谓词名称。

**返回值**：该谓词的事实数。

### 示例：统计单个谓词的事实数

```el
import { DatalogSolver } from "el:logic/datalog.el"
let solver = DatalogSolver()
solver.addFact("edge", @["a", "b"])
let count = solver.factCount("edge")
```

## DatalogSolver.totalFactCount {#api-617109fffabf100103fb}

源码：`src/stdlib/logic/datalog.el:485` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/logic/datalog.el#L485)

返回求解器中全部谓词的事实总数。

```el-signature
get totalFactCount(): Number
```

**返回类型**：[`Number`](../number/number.md#api-3cc24d3ef702e8652fb4)

### 示例：读取事实总数

```el
import { DatalogSolver } from "el:logic/datalog.el"
let solver = DatalogSolver()
solver.addFact("edge", @["a", "b"])
let total = solver.totalFactCount
```

## DatalogSolver.iterations {#api-0a9971a6e73d1be23f81}

源码：`src/stdlib/logic/datalog.el:497` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/logic/datalog.el#L497)

返回求解器累计执行的半朴素迭代轮数。

```el-signature
get iterations(): Number
```

**返回类型**：[`Number`](../number/number.md#api-3cc24d3ef702e8652fb4)

### 示例：读取累计迭代轮数

```el
import { DatalogSolver } from "el:logic/datalog.el"
let solver = DatalogSolver()
solver.addFact("edge", @["a", "b"])
solver.solve()
let totalRounds = solver.iterations
```
