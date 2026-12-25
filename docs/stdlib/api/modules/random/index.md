# random/index.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/random.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 成员总览

- [Random.seed](#api-f67e41d7ecf4e4cd8c79)
- [Random.reseed](#api-b10f87f55955d4297680)
- [Random.nextWord](#api-792c160b0802c5d93977)
- [Random.nextBits](#api-dc108d59626669d79b43)
- [Random.nextDits](#api-ed87a427d26253de62d3)
- [Random.integer](#api-87503f9259a2b8a985ca)
- [Random.integer~range](#api-090b236e914000b8257e)
- [Random.real](#api-838570539a02b91c3581)
- [Random.real~range](#api-ca961a2944b3603b787a)
- [Random.boolean](#api-6e4a27bee2d63ff38225)
- [Random.sample](#api-90d0a69805d7f1988197)
- [Random.pick](#api-3277706d087c8d369660)
- [Random.bytes](#api-ced6c72398fdb237f1e5)
- [Random.shuffle](#api-2622caa6ab97ff7091e9)
- [rand.shuffledIndices](#api-91c9072a9c71ddebd990)

## 随机数 {#api-dc3aa6c88fb0f8bdec24}

源码：`src/stdlib/random/index.el:27` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/random/index.el#L27)

提供可播种的随机数生成器，以及由共享随机流支持的 rand 入口。

## Random {#api-b2206be230690600dd8e}

源码：`src/stdlib/random/index.el:41` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/random/index.el#L41)

创建独立的可播种伪随机数流；复制实例会复制当前生成状态。

```el-signature
@assign(mode: "copy")
export class Random
```

**参数**：seed 初始整数种子；省略时使用自动种子。

**失败与异常**：RangeError 当显式种子不满足非负整数范围时抛出。

**失败与异常**：EntropyUnavailable 当系统自动种子来源不可用且省略了种子时抛出。

### 示例：创建可重现的随机数流

```el
import { Random } from "el:random/index.el"
let random = Random(72)
let value = random(1..|6)
```

## Random.seed {#api-f67e41d7ecf4e4cd8c79}

源码：`src/stdlib/random/index.el:62` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/random/index.el#L62)

返回构造或最近一次 reseed 使用的原始种子。

```el-signature
get seed(): Natural
```

**返回类型**：[`Natural`](../number/integer-types.md#api-463502a3ebd53d95a880)

**返回值**：当前流记录的种子值。

### 示例：查看随机流的种子

```el
let seed = Random(72).seed
```

## Random.reseed {#api-b10f87f55955d4297680}

源码：`src/stdlib/random/index.el:70` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/random/index.el#L70)

将生成器状态重置为指定种子对应的初始状态。

```el-signature
fn reseed(seed: Natural)
```

**参数**：seed 新的有限非负整数种子。

### 示例：重置随机流

```el
let random = Random(1)
random.reseed(72)
```

## Random.nextWord {#api-792c160b0802c5d93977}

源码：`src/stdlib/random/index.el:80` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/random/index.el#L80)

显式二进制接口：抽取一个 8、16 或 32 位无符号字值。

```el-signature
@optimize(data: @{ sortingScalar: "finiteInteger" })
	fn nextWord(width: Natural): Natural
```

**返回类型**：[`Natural`](../number/integer-types.md#api-463502a3ebd53d95a880)

### 示例：抽取一个 16 位无符号字

```el
const word = Random(72).nextWord(16)
```

## Random.nextBits {#api-dc108d59626669d79b43}

源码：`src/stdlib/random/index.el:91` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/random/index.el#L91)

显式二进制接口：抽取 [0, 2^bitCount) 中的整数；零位不推进状态。

```el-signature
@optimize(data: @{ sortingScalar: "finiteInteger" })
	fn nextBits(bitCount: Natural): Natural
```

**返回类型**：[`Natural`](../number/integer-types.md#api-463502a3ebd53d95a880)

### 示例：抽取 0 到 7 的整数

```el
const bits = Random(72).nextBits(3)
```

## Random.nextDits {#api-ed87a427d26253de62d3}

源码：`src/stdlib/random/index.el:101` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/random/index.el#L101)

抽取 [0, dit_radix()^ditCount) 中的整数；零数位不推进状态。

```el-signature
@optimize(data: @{ sortingScalar: "finiteInteger" })
	fn nextDits(ditCount: Natural): Natural
```

**返回类型**：[`Natural`](../number/integer-types.md#api-463502a3ebd53d95a880)

### 示例：抽取一个目标数位

```el
const digit = Random(72).nextDits(1)
```

## Random.integer {#api-87503f9259a2b8a985ca}

源码：`src/stdlib/random/index.el:118` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/random/index.el#L118)

等概率抽取从零到 limit 之前的整数。

```el-signature
@optimize(data: @{ sortingScalar: "finiteInteger" })
	fn integer(limit: Integer where { it >= 1 }): Natural
```

**返回类型**：[`Natural`](../number/integer-types.md#api-463502a3ebd53d95a880)

**失败与异常**：RangeError 上界不是正整数。

### 示例：从六个下标中选一个

```el
let random = Random(72)
let index = random.integer(6)
```

## Random.integer~range {#api-090b236e914000b8257e}

源码：`src/stdlib/random/index.el:127` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/random/index.el#L127)

端点和步长必须是有限整数。空区间抛出 RangeError。

```el-signature
@optimize(data: @{ sortingScalar: "finiteInteger" })
	fn integer(bounds: NumericRange): Integer
```

**返回类型**：[`Integer`](../number/integer-types.md#api-e6464852a41e557da275)

### 示例：掷一个六面骰

```el
let die = Random(72).integer(1..|6)
```

## Random.real {#api-838570539a02b91c3581}

源码：`src/stdlib/random/index.el:147` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/random/index.el#L147)

在 [0, limit) 上的目标基数网格抽样，默认上界为 1。

```el-signature
fn real(limit: Number = 1, ditCount: Integer where { it >= 1 } = default_unit_dits()): Number
```

**返回类型**：[`Number`](../number/number.md#api-3cc24d3ef702e8652fb4)

### 示例：抽取小于一的非负数

```el
let random = Random(72)
let fraction = random.real()
```

## Random.real~range {#api-ca961a2944b3603b787a}

源码：`src/stdlib/random/index.el:155` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/random/index.el#L155)

开闭性由范围决定，ditCount 指定网格精度。

```el-signature
fn real(bounds: NumericRange, ditCount: Integer where { it >= 1 } = default_unit_dits()): Number
```

**返回类型**：[`Number`](../number/number.md#api-3cc24d3ef702e8652fb4)

### 示例：从闭区间抽样

```el
let sample = Random(72).real(-1..|1)
```

## Random.boolean {#api-6e4a27bee2d63ff38225}

源码：`src/stdlib/random/index.el:174` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/random/index.el#L174)

从随机流抽取一个布尔值。

```el-signature
fn boolean(): Bool
```

**返回类型**：[`Bool`](../language/values.md#api-3f0af31783849ef30c6e)

**返回值**：等概率的真或假。

### 示例：抛一次随机硬币

```el
let heads = Random(72).boolean()
```

## Random.sample {#api-90d0a69805d7f1988197}

源码：`src/stdlib/random/index.el:183` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/random/index.el#L183)

依 distribution 的抽样规则消费当前随机流。自定义分布实现 sample(drawBelow)；
drawBelow 接受正整数上界，返回小于该上界的均匀整数，不能保留到调用结束后。

```el-signature
fn sample(distribution)
```

### 示例：从分类分布抽样

```el
import { Random, Categorical } from "el:random/index.el"
let choice = Random(72).sample(Categorical<element: Text>(@["red", "blue"], @[1, 2]))
```

## Random.pick {#api-3277706d087c8d369660}

源码：`src/stdlib/random/index.el:198` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/random/index.el#L198)

从非空范围、步长序列或可按整数索引读取的集合中均匀选择一个元素。

```el-signature
fn pick(values: NumericRange): Number
```

**返回类型**：[`Number`](../number/number.md#api-3cc24d3ef702e8652fb4)

**参数**：values 数字范围、步长序列或支持 count 和零基索引的集合。

**返回值**：被选中的元素。

**失败与异常**：RangeError 当集合为空时抛出。

### 示例：从候选值中抽样

```el
let choice = Random(72).pick(@["red", "blue"])
```

## Random.bytes {#api-ced6c72398fdb237f1e5}

源码：`src/stdlib/random/index.el:216` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/random/index.el#L216)

生成指定长度、每项为目标地址单元（[0, addressUnitBase())）的随机缓冲区。

```el-signature
fn bytes(count: Natural): Buffer
```

**返回类型**：[`Buffer`](../streams/buffer.md#api-80af2b4a017fc9c8d506)

**参数**：count 非负整数单元数量。

**返回值**：新建的随机缓冲区。

**失败与异常**：RangeError 当 count 为负数或非整数时抛出。

### 示例：生成四个随机存储单元

```el
let data = Random(72).bytes(4)
```

## Random.shuffle {#api-2622caa6ab97ff7091e9}

源码：`src/stdlib/random/index.el:230` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/random/index.el#L230)

原地随机打乱可读写、支持 count 和整数索引的集合。

```el-signature
fn shuffle(values)
```

**参数**：values 要被修改的集合。

**返回值**：无返回值；集合本身被重排。

### 示例：打乱数组中的项目

```el
let values = @[1, 2, 3]
Random(72).shuffle(values)
```

## rand.shuffledIndices {#api-91c9072a9c71ddebd990}

源码：`src/stdlib/random/index.el:373` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/random/index.el#L373)

使用显式或自动种子，为半开区间创建不放回的洗牌游标。

```el-signature
fn shuffledIndices(size: Natural, seed: Natural | nil_t = nil): ShuffledIndices
```

**返回类型**：`ShuffledIndices`

未解析：`ShuffledIndices`

**参数**：size 区间上界，不包含此值，必须为有限非负整数。

**参数**：seed 可选的非负精确整数；省略时从当前共享随机流抽取一个种子；显式传入时不推进随机流。

**返回值**：逐项生成编号的游标，可在中途追加新编号。

### 示例：打乱大量编号而不构造编号数组

```el
import { rand } from "el:random/index.el"
let itemCount = 1000000
let indices = rand.shuffledIndices(itemCount)
let first = indices.next()
```

## rand {#api-0e70a2dfa7186c77e160}

源码：`src/stdlib/random/index.el:398` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/random/index.el#L398)

真实执行共享线程安全随机流，模拟执行按域和活动分流。不放回洗牌缺省时抽一个种子，之后游标不消耗这个随机流。

```el-signature
export lazy let rand: SharedRandom = SharedRandom()
```

**类型**：[`SharedRandom`](../../types.md#api-ce68e64dbdcc8304c331)

### 示例：从默认随机流抽取整数

```el
import { rand } from "el:random/index.el"
let value = rand(1..|6)
```

## roll {#api-8bc396f126166343d365}

源码：`src/stdlib/random/index.el:409` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/random/index.el#L409)

从共享随机流逐枚掷骰，返回点数之和。单面骰直接返回骰数，不消耗随机数。

```el-signature
export fn roll(count: PositiveInteger, sides: PositiveInteger): PositiveInteger
```

**返回类型**：[`PositiveInteger`](../number/integer-types.md#api-5985f4087d6c9dc406e8)

**参数**：count 骰子数量，须为正整数。

**参数**：sides 每枚骰子的面数，须为正整数。点数从 1 到 sides，两端均包含。

**失败与异常**：RangeError 动态参数不满足正整数约束。

### 示例：掷三枚十五面骰并加四

```el
import { roll } from "el:random/index.el"
let attack = roll(3, 15) + 4
```

## d {#api-8d5a48790eca91cca416}

源码：`src/stdlib/random/index.el:426` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/random/index.el#L426)

单侧与双侧紧贴骰子表达式宏，卫生展开为 `roll(1, sides)` 或 `roll(count, sides)`。
保留 `roll` 为唯一掷骰函数，不引入同名函数或可调用对象；操作数按从左到右各求值一次。

```el-signature
export macro adjacent d(sides)
```

### 示例：使用紧贴骰子表达式

```el
import { d } from "el:random/index.el"
let attack = 3d15 + 4
let def = d(attack) + 8
```
