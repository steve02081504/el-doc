# 集合与文本

> 一组数、一张键值表、一段文字，看起来是三件事；写起来其实是同一个问题：你要按下标找、按键找，还是只想知道某样东西在不在？

!!! abstract "🎯 读完这页，你能"
    - 拿到一组值就选对容器：`Array`、`Map`、`Set`、`DitSet` 还是 `Sequence`
    - 用最常用的增删、查找与遍历操作处理数组和映射
    - 分清文本的字符数、字节数与下标，不把中文切坏
    - 写出一段词频统计，把数组变成映射再输出

    <span class="el-chip">⏱ 约 12 分钟</span> <span class="el-chip">前置：[值与类型](../language/values.md)</span>

## 先选容器：要下标、要键，还是要“在不在”

日常数据大部分落在下面几张表里。先选容器，再往下看细节：

| 我要…… | 用它 | 最小入口 |
| --- | --- | --- |
| 按下标存一串会变长的值 | `Array` | `@[1, 2, 3]` |
| 用键查值 | `Map` | `Map<key: Text, value: Number>()` |
| 只关心“在不在” | `Set` | `Set<element: Text>()` |
| 固定数量的目标数位 | `DitSet` | `DitSet<size: 8>(5)` |
| 数据很多但只用前几项 | `Sequence` | `lazy @[...]` |
| 处理一段文字 | `Text` | `"hello"` |

下面按使用频率讲 `Array`、`Map`、`Set` 与 `Text`；惰性序列和矩阵放到“可选 · 深入”。

## Array：改长度比改元素更常用

数组字面量写 `@[...]`。普通字面量创建变长数组，也可以通过 `Array<element: T>` 接口读取和写入元素。最常见的写法是直接声明：

```el
let values = @[10, 20, 30]

console.stdout.writeLine("count: ", values.count)
console.stdout.writeLine("first: ", values[0])

values.push(40)              // 追加到末尾，返回数组本身（也可写 pushBack）
values.pushFront(0)          // 插到开头，返回数组本身
let last = values.popBack()  // 取走末尾（也可写 pop）
let first = values.popFront() // 取走开头
```

`@[0..4]` 展开成四个数 `0, 1, 2, 3`；`@[(0..4)]` 只存一个范围对象。也可以混写普通元素与范围，例如 `@[9, ..2]` 得到 `@[9, 0, 1]`。范围已经存在变量里时，`@[range]` 存这个变量的值，`@[...range]` 才展开。

`count` 是只读长度，类型为 `UnsignedInteger`，表示非负整数，属于数学数值类型 `Number`。例如，数组非空时，可以用 `total / values.count` 求平均值。

??? note "可选 · 深入：限制增长和预留容量"
    `DynamicArray<element: Number, maxCount: 100>()` 创建一个最多保存 100 项的空数组。需要提前分配存储时调用 `reserve(50)`，随后 `.capacity` 至少为 50，`.count` 仍为 0。`.maxCount` 是调用方指定的增长上限，省略时为 `nil`。追加或预留超过上限会抛出 `RangeError`。

索引读取写 `values[i]`，赋值写 `values[i] = value`。下标从 0 开始，最后一项的下标是长度减 1。

!!! example "动手 30 秒"
    在第一个代码块末尾加一行 `console.stdout.writeLine(values[0])`，再把 `values.push(40)` 改成 `values.pushFront(40)` 重跑。这一行从 `10` 变成 `40`：`pushFront` 从开头插入，`push`（或 `pushBack`）才是末尾追加。

接着上面的例子，用 `slice(1..3)` 复制下标 1 和 2 的元素。区间 `1..3` 左闭右开，`1..|2` 则包含两端，两种写法都取到 20 和 30。用 `for in` 可以按顺序遍历原数组。

```el
// @external values: Number[]
let middle = values.slice(1..3)
console.stdout.writeLine(middle.join(", "))   // 20, 30

for (let value in values) {
	console.stdout.writeLine("value: ", value)
}
```

`slice` 在结果长度由编译器确定时返回定长数组，否则返回变长数组。严格区间越界会得到编译诊断或运行时的 `RangeError`。如果想取区间与数组重叠的部分，用 `sliceClamped`，它会夹紧整数端点并返回变长数组。只需读取原数组的一段时，可以借用 `values.view(1..3)`，它不会复制元素，使用期间需要保持来源和区间有效。

对数组调用 `any(predicate)`、`all(predicate)` 或 `none(predicate)`，可以判断是否有元素、所有元素或没有元素满足条件。`any` 和 `none` 在找到第一个满足条件的元素时停止，`all` 在遇到第一个不满足条件的元素时停止。空数组的结果依次为假、真、真。

`forEach(callback)` 单独调用时按顺序执行回调并返回原数组，不复制。在 `values.forEach(a).map(b)` 这样的连续链中，每项先调用 `a`，随后把同一项交给 `b`，然后才处理下一项。

也可以把数组传给同名函数。省略判断函数时，它们直接判断每个元素的真假，例如 `any(@[f, t])` 得到 `t`。

`has(value)` 查一个元素，`containsSequence(pattern)` 查连续的一段。空模式总是匹配。想找到位置时，`indexOf(value)` 按值查找，`findIndex(predicate)` 按条件查找，两者都返回第一个匹配项的下标，找不到时返回 `nil`。查一段文本仍用 `Text.contains`。

想把同一道统计题从手写循环逐步写成组合表达式，可以接着读[从遍历到函数组合](function-composition.md)：从 filter 开始，再用 batch/keep 和 over 提取重复处理。

需要枚举多份数据的全部组合时，读[用推导式列出组合](comprehensions.md)：用顺序绑定生成结果，再选择数组收集或按需消费；该页单独标注新语法的实现与验证边界。

```el
// @external values: Number[]
let doubled = values.map(value => value * 2)
let big = values.filter(value => value > 20)
let text = values.join(", ")
```

`sorted()` 默认按小于关系升序排序，`sortedBy(key)` 先为每项提取一次键，再按键升序排序。两者都是稳定排序：排序键相同的元素保持原来的相对顺序。`reverse()` 返回反向排列的结果。这三种操作都创建独立数组，保留来源的元素顺序和槽位。数组相加 `a + b` 得到拼接后的新数组。

## Map：先实例化类型，再装数据

`Map` 是一个类型工厂：先用键和值的类型实例化，再构造对象。

```el
let scores = Map<key: Text, value: Number>()
scores.set("ada", 98)
scores.set("grace", 96)

let ada = scores.get("ada") ? 0
let count = scores.count
console.stdout.writeLine("ada: ", ada, " entries: ", count)
console.stdout.writeLine("has grace: ", scores.has("grace"))
```

- `set(key, value)` 新增键时返回 `MapChange.Inserted`，替换已有值时返回 `MapChange.Replaced`；
- `get(key)` 返回 `value | nil_t`，键不存在时得到 `nil`；
- `findEntry(key)` 返回只读条目或 `nil`，可以区分缺键与存入空值；
- `has(key)` 判断键是否存在；
- `count` 是条目数，`remove(key)` 删除，`clear()` 清空；
- `keys()`、`values()`、`entries()` 分别创建独立的键、值和条目数组。用 `for in` 可以直接遍历条目。

```el
// @external scores: Map<key: Text, value: Number>
for (let {key, value} in scores) {
	console.stdout.writeLine(key, " = ", value)
}
```

这个片段接在上面的 `scores` 示例后，输出包含 `ada = 98` 和 `grace = 96` 两行；哈希映射不保证两行的先后顺序。也可以写 `for (let entry in scores)`，再读取条目的 `key` 和 `value`。

需要换成业务名称时，使用[对象解构](../reference/language/destructuring.md)的重命名写法：

```el
// @external scores: Map<key: Text, value: Number>
for (let {key: name, value: score} in scores) {
	console.stdout.writeLine(name, ": ", score)
}
```

`for` 接受一个元素绑定或解构模式。遍历标准 Map 时，取得条目版本和打开游标的开销都是 O(1)，游标按需读取条目。循环期间增删、替换或清空原表，仍会遍历开始时的条目和顺序。若要稍后再遍历同一版本，可以保存 `scores.snapshot()`，每次遍历都从头开始。

快照保留条目的只读键值槽。若值是共享对象，修改对象字段仍可能被其他引用看到。要替换原表里的值，调用 `scores.set(key, newValue)`。

下标写法 `scores["ada"]` 也能读，但键不存在时抛 `MissingKeyError`，而不是返回 `nil`。如果缺考按零分计算，写 `scores.get("lee") ? 0`。查询不会插入新键。

若允许把成绩登记为 `nil`，就要区分“尚未登记”和“已登记但没有分数”。下面的片段只查一次表，`entry` 存在时才读取它的值。

```el
let grades = Map<key: Text, value: Number | nil_t>()
grades.set("ada", nil)
let entry = grades.findEntry("ada")
let grade = if (entry is nil_t) 0 else entry.value
```

此时 `grade` 为 `nil`。把查询的名字改成 `"lee"`，结果才是 `0`。

## Set 去重，DitSet 保存目标数位

`Set<element: T>` 是去重的元素集合，用 `add`、`has`、`remove`，用 `values()` 取数组。

```el
let tags = Set<element: Text>()
tags.add("el")
tags.add("doc")
tags.add("el")
console.stdout.writeLine("tags: ", tags.count)   // 2
```

`Set` 的并、交、差和对称差运算分别用 `union`、`intersection`、`difference` 与 `symmetricDifference`，返回新的集合。`isSubsetOf`、`isSupersetOf` 与 `isDisjointFrom` 返回判断结果。

`DitSet<size: N>` 把非负整数展开成 N 个目标数位，超出宽度时不截断。同宽 `+`、`-` 分别逐位模加、模减；`dit_min`、`dit_max` 逐位取最小或最大。`<<`、`>>` 补零，`rotateLeft`、`rotateRight` 回绕。没有按位 `&`、`|`、`^`、`!`。

```el
let digits = DitSet<size: 8>(5)
console.stdout.writeLine("value: ", digits.toNumber())  // value: 5
```

## Text：先数清楚，再切

`Text` 是统一宽度的字符序列，`"..."` 和 `'...'` 字面量都是 `Text`。拼接用 `+`，插值用反引号里的 `${...}`：

```el
let name = "EL"
let greeting = "hello, " + name
let message = `count=${3 + 4}, name=${name}`
console.stdout.writeLine(message)     // count=7, name=EL
```

插值在运行时从左到右逐个求值并拼接，和手写 `+` 等价。

??? question "先猜：`"你好".count` 和 `"你好".dyteCount` 一样吗？"
    不一样。`count` 是 Unicode 标量数，`dyteCount` 是底层占用的目标地址单元数（二进制 8-bit 目标下即 UTF-8 字节数）。一个汉字 `count` 是 1，`dyteCount` 常是 3；只有 ASCII 内容两者才相等。

### 字符数、索引和字节数是三件事

```el
let text = "hello"
console.stdout.writeLine("chars: ", text.count, " dytes: ", text.dyteCount)

let first = text[0]                 // Char
let code = Number(first.code())     // 字符的码点
text[0] = Char(72)                  // 下标可直接写入新字符
console.stdout.writeLine(text)      // Hello
```

`count` 是字符（Unicode 标量）数，`dyteCount` 是占用的目标地址单元数（二进制 8-bit 目标下与 UTF-8 字节数一致）。下标读取直接返回宽度匹配的 `Char`（定宽文本 `Text<ditWidth: N>` 返回 `Char<ditWidth: N>`），也可以通过 `text[i] = ...` 原位替换；需要显式字符位置对象时调用 `text.area(i)`。

### 判断、切分、替换各有一个入口

```el
let path = "reports/2026/summary.txt"

console.stdout.writeLine(path.startsWith("reports"))
console.stdout.writeLine(path.endsWith(".txt"))
console.stdout.writeLine(path.contains("2026"))

let parts = path.split("/")          // Text[]
console.stdout.writeLine(parts.count)         // 3
console.stdout.writeLine(parts.join(" | "))   // reports | 2026 | summary.txt

let renamed = path.replaceAll(".txt", ".md")
let head = path.slice(0..7)          // "reports"
```

`slice(0..7)` 按标量下标复制前七格。`replaceAll` 的第一个参数可以是字面文本，也可以是文本模式库里的模式对象。

## 例子：词频统计

把一个单词数组变成“单词到次数”的表，再生成一份每个词只列一次的清单。

```el
fn wordCounts(words: Text[]): Map<key: Text, value: Number> {
	let counts = Map<key: Text, value: Number>()
	for (let word in words) {
		counts.set(word, (counts.get(word) ? 0) + 1)
	}
	return counts
}

fn uniqueWords(words: Text[]): Text[] {
	let seen = Set<element: Text>()
	for (let word in words) seen.add(word)
	return seen.values()
}

let words = @["red", "blue", "red", "green", "blue", "red"]
let counts = wordCounts(words)

for (let entry in counts) {
	console.stdout.writeLine(entry.key, ": ", entry.value)
}
console.stdout.writeLine("unique: ", uniqueWords(words).join(", "))
```

`wordCounts` 用 `(counts.get(word) ? 0) + 1` 完成“没有就按 0 起算”，避免了先判断再取值的分支；`uniqueWords` 用 `Set` 去重，`values()` 把集合还原成数组。==先想清楚“缺了怎么办”，大多数集合代码就不需要 if。==

## 可选 · 深入：惰性序列与矩阵

`lazy @[...]` 创建一个惰性序列（`Sequence`）。它不在构造时把所有元素算完，而是在每次迭代到某一步时才求值那一步。

```el
let numbers = lazy @[1, 2, 3, 4, 5]
let result = numbers.map(value => value * 2).filter(value => value > 4).collect()
console.stdout.writeLine(result.join(", "))   // 6, 8, 10
```

`Sequence` 的常用操作包括 `map`、`filter`、`drop`、`take`、`slice`、`sum`、`collect` 和 `consume`，也可以直接用 `for in` 遍历。它适合只消费长序列的一部分。例如，`take(10)` 最多请求十项。惰性序列的切片写成 `sequence.slice(start, end)`，按需枚举到结束下标之前，省略结束下标时延伸到序列末尾。

`@[1, 2, 3]` 是长度可变的一维数组；`@(1, 2; 3, 4)` 是矩阵字面量，构造的是固定形状的数值表，两者不是同一种类型。矩阵的索引、运算与广播规则属于数值计算库的内容，不在这一页展开。

!!! warning "常见坑：映射缺键、数组越界和排序结果"
    - `Map["缺失键"]` 抛 `MissingKeyError`，不是返回 `nil`；不确定有没有时用 `get` 或 `findEntry`。
    - 排序结果来自 `sorted()` 的返回值。需要后续使用排序后的数组时，把返回值存入变量。
    - 数组下标越界时，按合同会得到静态诊断或运行时的 `RangeError`。访问前先确认下标满足 `0 <= i` 且 `i < values.count`。

## 带走这三样

- 要下标用 `Array`，要键用 `Map`，只要“在不在”用 `Set`；选择发生在写第一行代码之前。
- 缺键与空值共用默认值时用 `get(key) ? fallback`，需要区分时用 `findEntry`，遍历用 `for in` 拿键和值，链式操作能省掉大部分临时变量。
- `Text` 按 Unicode 标量计数；字符数与字节数不是一回事，切中文前先确认用的是哪一种。

## 下一站：文件与网络

> 数据在内存里摆好了。怎么把它写进文件、发到网络，并在失败时知道错在哪一层？

- 主推进：[文件与网络](files-network.md)：文本与字节读写、逻辑路径、HTTP 请求和错误分类。
- 想先练手：[Console 与日志](console.md)：把统计结果按需要的格式写出去。
- 后面会用到：[模块与包](../language/modules.md)：把这些函数拆进自己的模块，用 `export` 交出去。
