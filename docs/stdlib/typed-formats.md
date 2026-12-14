# 让 JSON 直接返回你需要的值

一份用户资料可能有几十个字段，你的程序只想显示名字。把需要的字段写在读取规则里，读取后就可以直接用 `user.name`。如果已经定义了 `User` 类，也可以直接把它交给格式对象。

| 想做什么 | 入口 |
| --- | --- |
| 按约定读取，直接取值 | `parseAs(format, source)` |
| 只问这份输入合不合要求 | `validateAs(format, source)` |
| 拿到值，遇到坏数据时指出原因 | `validateAndParseAs(format, source)` |
| 从文件读取并检查 | `readFileAs(format, path)` |
| 从成功的 HTTP 响应读取 | `fetchAs(format, url)` |
| 还要求 HTTP 正文通过校验 | `fetchAndValidateAs(format, url)` |

!!! note "实现状态"
    本页对应 EL 源码中的类型化格式接口。示例和预期结果尚未经过编译或运行验证。

## 只读两个字段

接口给的是 `display_name`，程序里想叫它 `name`。有时接口还会省略 `active`，这时按未启用处理。

```el
import { formats, fields, field, optional, validateAndParseAs } from "el:formats/"

let profile = formats.JSON.of(fields(@{
	name: field("display_name", Text),
	active: optional(Bool, fallback: f),
}))

let user = validateAndParseAs(profile, '{"display_name":"Ada","visits":12}')
console.stdout.writeLine(user.name)
if (!user.active) console.stdout.writeLine("未启用")
```

预期输出

```text
Ada
未启用
```

`field` 把输入里的名字映射到本地名字。`optional` 只在键缺失时使用默认值。这里没选 `visits`，结果里也没有这个字段。把同一份 `profile` 留下来，可以反复读取不同的用户资料。

!!! example "改一个值"
    在输入里加上 `"active":true`，第二行就不会出现。再把 `true` 改成 `"true"`。后者是文本，校验会拒绝它。

## 什么时候要检查重复键？

如果输入已经保证符合 JSON 语法和整份 `profile` 规则，可以用 `parseAs(profile, body)`。仅保证键不重复仍不足以跳过校验。默认遇到重复键取最后一个值。检查读取也只对最终值检查字段约束。

如果配置文件里同一个键写两遍就要报错，可以在创建格式时开启拒重。下面用同一条规则分别判断重复键和多余字段。

```el
import { fields, validateAs } from "el:formats/"
import { JSONFormat, JsonLimits } from "el:formats/json/"

let json = JSONFormat(JsonLimits(@{ rejectDuplicateKeys: t }))
let config = json.of(fields(@{ title: Text }), unknown: .Reject)
let repeated = validateAs(config, '{"title":"A","title":"B"}')
let extra = validateAs(config, '{"title":"A","debug":true}')
```

两次判断都得到 `f`。去掉 `unknown: .Reject` 后，第二次判断会通过。拒重会检查输入中所有对象的键，包括没有选中的字段。`unknown` 只约束按字段规则读取的对象。

## 已有类就直接传类

```el
import { formats, validateAndParseAs } from "el:formats/"

@assign(mode: "copy") class User {
	let id: Number<min: 1, integer>
	let name: Text
	let tags: Text[]
}

let users = formats.JSON.of(User[])
let source = '[{"id":7,"name":"Ada","tags":["数学","编程"]}]'
let people: User[] = validateAndParseAs(users, source)
console.stdout.writeLine(people[0].tags[1])
```

预期读到 `编程`。根值是数组，所以传 `User[]`。如果输入只有一个对象，就写 `formats.JSON.of(User)`。标量也可以当目标，例如 `formats.JSON.of(Text)` 读取一个 JSON 字符串。

自动绑定适用于只有公开数据字段、无需自定义初始化和清理的类。类的所有字段都要出现。默认忽略额外字段。如果把 `name` 拼成 `nmae`，仍会因为缺少 `name` 而失败。要连多出来的键也一起查，用 `formats.JSON.of(User, unknown: .Reject)` 配合校验入口。

数组可以用 `User[]`，也可以用 `arrayOf` 包裹一份字段规则。自动绑定支持动态数组，固定长度数组需要用工厂显式构造。联合类型里的非空分支应能根据输入类别区分。例如 `Text | Number` 可直接使用，两个对象类型需要自己按判别字段选定。

带私有状态或构造约束的类可以先声明字段，再用 `into` 指定工厂。

```el
import { formats, fields, where, validateAndParseAs } from "el:formats/"

@assign(mode: "copy") class Account {
	let #name: Text
	constructor(name: Text) { init this; this.#name = name }
	get name(): Text { return this.#name }
}

let data = formats.JSON.of(fields(@{ name: where(Text, name => name.count > 0) }))
let account = data.into(Account, row => Account(row.name))
let owner = validateAndParseAs(account, '{"name":"Lin"}')
console.stdout.writeLine(owner.name)
```

`where` 的谓词应当只判断值，不能依赖执行次数。单独调用 `validateAs` 不会运行 `Account` 的构造器。即使数据符合要求，业务工厂仍可能报告自己的错误。

## 缺字段和 null 有什么区别？

假设输入是用户资料，下面三列分别对应 `{}`、`{"name":null}` 和 `{"name":""}`。表格给出使用校验入口时的结果。

| `name` 的规则 | 缺字段 | 显式 null | 空字符串 |
| --- | --- | --- | --- |
| `Text` | 失败 | 失败 | 空字符串 |
| `Text \| nil_t` | 失败 | `nil` | 空字符串 |
| `optional(Text)` | `nil` | 失败 | 空字符串 |
| `optional(Text, fallback: "访客")` | 访客 | 失败 | 空字符串 |
| `optional(Text \| nil_t, fallback: "访客")` | 访客 | `nil` | 空字符串 |

类型化读取直接看输入里是否出现过键。普通 `formats.JSON` 读成动态对象时会省略值为 `null` 的成员，之后再查看对象就无法恢复这个区别。

## 找到出错的数组元素

```el
import { formats, fields, arrayOf, validateAndParseAs, FieldError } from "el:formats/"

let rows = formats.JSON.of(arrayOf(fields(@{ tags: Text[] })))
let source = '[{"tags":["数学",42]}]'
try {
	discard(validateAndParseAs(rows, source))
} catch (error: FieldError) {
	console.stdout.writeLine(error.path)
	console.stdout.writeLine(error.actual)
}
```

预期输出

```text
$[0].tags[1]
Number
```

`$` 表示整份输入。沿路径找到第一条记录，再看 `tags` 的第二项。`error.expected` 给出期望项，`error.offset` 是从零开始的标量位置。语法错误会抛 `ParseError`，字段错误是它的子类。只需要判断能否接受时，用 `validateAs(rows, source)`，这里会得到 `f`。

==需要值又需要检查时，直接调用一次 `validateAndParseAs`。== 先校验再单独解析会消费两次输入。`parseAs` 可跳过语法检查和额外谓词，错误输入的结果没有保证，目标类型无法构造时仍可能失败。

## CSV 和 XML 怎么复用同一份规则？

CSV 的单元格是文本，XML 还要区分属性和子元素。先说明来源和转换方式，再复用同一份字段声明。

```el
import { fields, arrayOf, csvRecords, DelimitedColumn, xmlRecord, XmlMember, validateAndParseAs } from "el:formats/"

let item = fields(@{ id: Number, name: Text })
let csv = csvRecords(nil, @[DelimitedColumn("id", text => Number(text))]).of(arrayOf(item))
let xml = xmlRecord("user", @[
	XmlMember("id", .Attribute, text => Number(text)),
	XmlMember("name", .Element),
]).of(item)

let rows = validateAndParseAs(csv, "id,name\r\n7,Ada\r\n")
let user = validateAndParseAs(xml, '<user id="7"><name>Ada</name></user>')
console.stdout.writeLine(rows[0].name == user.name)
```

预期两边都读到 `Ada`。`csvRecords(nil, ...)` 用首行作列名。无表头时改传 `@["id", "name"]`，第一行就会被当成数据。制表符分隔的文件使用 `tsvRecords`。XML 的 `.Repeated` 收集重复子元素，`.Text` 读取当前元素的直接文本。

JSONC、JSON5、JSON Lines、TOML、YAML 和 INI 也可以使用 `of`。JSON Lines 的根结果按数组声明。INI 的值仍然是文本。对于 TOML 内联值和 YAML 折叠行，定位时优先看字段路径，偏移可能只指向值的起点或规范化后的位置。

## 下一站 · [读取 JSON 配置并发布报告](../practice/configured-report.md)

把非空标题写成字段规则，再处理文件缺失和发布失败。
