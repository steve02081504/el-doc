# 文件与网络

> 读一个文件只要一行。真正花时间的是失败之后：路径解析错了、编码不对、JSON 坏了，还是网络根本没通？这一页按“入口 → 参数 → 边界”把这些层分开。

!!! abstract "🎯 读完这页，你能"
    - 用一行读入文本、一行写出文本，并在文件不存在时给出默认值
    - 分清逻辑路径与系统路径，知道 `file:` 和 `https:` 引用各自能做什么
    - 读取 JSON 配置，并处理“不是字符串”这类成员类型问题
    - 发起 HTTP 请求，判断该检查 `response.ok` 还是该捕获异常

    <span class="el-chip">⏱ 约 12 分钟</span> <span class="el-chip">前置：[集合与文本](collections.md)</span>

## 读取和写入 UTF-8 文本

```el
import { readFileAs, writeFileAs } from "el:filesystem/"
import { formats } from "el:formats/"

let text = readFileAs(formats.Text, "file:./notes.txt")
writeFileAs(formats.Text, "file:./copy.txt", text + "\n")
```

可以从 prelude 直接使用 `readFileAs`、`writeFileAs` 和 `formats`。这里显式导入，便于查找它们所属的模块。

!!! example "动手 30 秒"
    把 `notes.txt` 换成不存在的文件名再跑一次，观察读取抛出的异常。

## 读文本还是读字节

- `readFileAs(formats.Text, reference, maximumSize: limit)` 在可选的容量上限内读取整个文件，并按 UTF-8 解码成 `Text`；
- `writeFileAs(formats.Text, reference, value)` 把 `Text` 按 UTF-8 写入，返回写入的原生地址单元数；
- `readFileAs(formats.Buffer, reference, maximumSize: limit)` 在可选的容量上限内读取整个文件，返回 `Buffer`；
- `writeFileAs(formats.Buffer, reference, buffer)` 写入缓冲区并返回原生地址单元数。用 `Buffer.from(units)` 把地址单元数组转为缓冲区。
- `readOptionalFileAs(formats.Buffer, reference)` 在实际打开确认目标缺失时返回 `nil`。空文件返回空缓冲区，仍与缺失不同。

`maximumSize` 使用 `FileSize`，按目标原生数位保存非负整数容量。它的字面量使用 `dit`、`kd`、`md`、`gd`、`td`、`pd`、`ed`；目标基数为 `r` 时，`kd` 是 `r^10` 个 `dit`，之后每级再乘 `r^10`。当目标基数为 2 且每个地址单元有 8 个数位时，`32kd` 对应 4096 个地址单元。

```el
import { readFileAs } from "el:filesystem/"
import { formats } from "el:formats/"

let notes = readFileAs(formats.Text, "file:./notes.txt", maximumSize: 32kd)
```

当已有的是按目标地址单位计的偏移或长度时，用 `FileSize.fromAddressUnits(count)` 转换。反向读取 `.totalAddressUnits` 要求容量能整除一个地址单位，否则会抛 `RangeError`。示例中的文件字节数组按地址单位计数：

```el
let limit = FileSize.fromAddressUnits(4096)
let addressUnits = limit.totalAddressUnits
```

单位模块中的 `byte`、`kibibyte`、`mebibyte` 等是独立的带量纲单位，用于一般单位换算；`FileSize` 字面量和文件 API 参数使用目标数位容量。详见[目标数位容量 API](api/modules/units/dits.md)和[基础单位 API](api/modules/units/builtins.md)。

```el
import { readFileAs, readOptionalFileAs } from "el:filesystem/"
import { formats } from "el:formats/"

let buffer = readFileAs(formats.Buffer, "file:./logo.png")
console.stdout.writeLine("size: ", buffer.count, " address units")

let missing = readOptionalFileAs(formats.Buffer, "file:./absent.txt")
if (missing is nil_t) {
	console.stdout.writeLine("没有这个文件，按默认值处理")
}
```

写入失败、读取失败、编码失败都抛语言异常，不会用零值或空串冒充成功。`maximumSize` 用于拒绝过大的输入；不传表示不额外限制，但仍受实际分配与传输限制。

## 读取时文件还在被写入怎么办？

如果只想在文件缺失时使用默认值，可以让 `readOptionalFileAs` 处理缺失，再单独选择读取期间的防写策略。下面的片段要求读取器先取得保护，最多读取 `32kd`。

```el
import { ReadProtection, readOptionalFileAs } from "el:filesystem/"
import { formats } from "el:formats/"

let notes = readOptionalFileAs(formats.Text, "file:./notes.txt",
	protection: ReadProtection.Required, maximumSize: 32kd)
if (notes is nil_t) console.stdout.writeLine("没有笔记文件")
else console.stdout.writeLine(notes)
```

| `protection` | 如何读取 | 没有取得保护时 |
| --- | --- | --- |
| `.Default` | 直接读取字节 | 不要求保护 |
| `.None` | 有读取器时使用它，明确不请求保护 | 可以退回字节读取 |
| `.Preferred` | 尽力取得保护 | 允许无保护读取 |
| `.Required` | 读取已有文件前检查是否取得保护 | 不支持或未取得就报错 |

文件缺失时，支持可选打开的位置可以返回 `nil`。空文件会解码成空文本。权限不足、超过容量上限和解码失败都会向外报错。`.Preferred` 也不会吞掉这些错误。

保护方式取决于文件提供方。协作式保护需要写入方配合，不能据此推断已取得文件快照。使用底层读取器时，`reader.readProtection.state` 记录打开时的结果，`releaseState` 记录后续释放情况。详见[文件读取保护](api/modules/operating-system/files/read-protection.md)。

## 用逻辑位置读本地文件和网络资源

同一个默认文件 API 可以接收原生 `Path` 或逻辑引用。本节用逻辑引用访问文件，由 provider 把引用解析成 `Location`。想亲手比较同一个相对文件名在两层里如何解析，可以做 [Path 与 Location](path-and-location.md) 的练习。

文件 API 接受三类引用：相对引用（`file:./config.json` 或直接 `./config.json`，以逻辑 cwd 为基准）、`file:` 绝对引用，以及其它 provider 的引用（如 `https://...`）。引用只在解析时才与当前上下文结合，`Location` 保存 provider 身份和规范位置。

```el
import { currentDirectory, resolvePath } from "el:filesystem/paths.el"

console.stdout.writeLine("cwd: ", currentDirectory().identifier)

let config = resolvePath("file:./config.json")
console.stdout.writeLine("name: ", config.name)
console.stdout.writeLine("dir: ", config.parent.isDirectory())
```

常用的位置操作还有 `directoryNames(reference)` 列目录、`makeDirectories(reference)` 建目录、`removeFile(reference)` 删文件、`copyFile(source, target)` 复制、`replaceFile(source, target)` 在同一 provider 内原子移动并替换目标。Web 端的 `https:` 位置能读，但不代表能列目录或写入；缺少所请求能力时返回明确错误。

!!! note "实现状态：EL 网络位置"
    逻辑文件系统规范为 `evil:` 定义了 provider，用来定位、读取项目、冻结的源码和设备导出。通过这些位置读取源码与选择源码在哪里运行是两项独立操作。这里的例子使用已有的本地和 HTTP(S) provider。

## 条件写入与格式

`exists(path)` 单独调用时查询位置当前是否存在。条件块只有一条普通 `writeFileAs` 调用，且两处使用同一局部路径绑定时，标准库策略把条件交给写入打开。文件在实际打开时缺失就跳过，打开后沿同一文件句柄写入。这个入口要求 provider 支持条件写入，整文件原子发布用 `publishFileAs`。

```el
import { exists, writeFileAs } from "el:filesystem/"
import { formats } from "el:formats/"

let path = "file:./notes.txt"
if (exists(path)) { discard(writeFileAs(formats.Text, path, "updated")) }
```

## 按字节位置修改文件

`reader.position` 是顺序读取已交付的地址单元数（二进制主机上即字节数）。定位读保持这个位置，文本字符数也不能代替 UTF-8 字节偏移。确定要操作的原始单元和偏移后，使用 `el:filesystem/low-level.el` 导出的独立函数，将解析出的 `Location` 作为首参调用：`writeBytesAt(location, offset, units)` 覆盖，`insertBytes(location, offset, units)` 插入并后移旧后缀，或 `appendBytes(location, units)` 在文件尾追加。需要以整文件为单位原子发布时，使用 `publishFileAs`。

直接把完整的新内容交给 `writeFileAs`。provider 支持安全比较时会跳过未变区间，并在只有新增尾部时只写尾部。Linux 的 `PrivateRandomFileSystem` 在实际文件支持范围插入时，可以为对齐的中段新增保留旧后缀的块映射。显式导入 `el:operating-system/files/` 的同名函数可以直写原生路径。

## 用格式读写：把字节转换交给格式对象

`readFileAs(format, reference)` 与 `writeFileAs(format, reference, value)` 把“取字节”和“解码/编码”组合起来。格式对象由 `formats` 提供，例如 `formats.JSON`、`formats.Text`、`formats.YAML`、`formats.CSV`。这些内置格式均提供编码器；下表列出写入时使用的值类型。

```el
import { readFileAs, writeFileAs } from "el:filesystem/"
import { formats } from "el:formats/"

let json = readFileAs(formats.JSON, "file:./config.json")
writeFileAs(formats.Text, "file:./copy.txt", "already text")
```

`readOptionalFileAs(format, reference)` 适用于允许文件缺失的配置。实际打开时确认缺失会跳过解码并返回 `nil`。存在的空文件照常解码，定位、能力、访问、读取、格式、取消和关闭错误继续抛出。可选的 `maximumSize` 与格式自己的读取上限共同生效。若格式本身也会解出 `nil`，例如 JSON 的 `null`，可先用 `readOptionalFileAs(formats.Buffer, reference)` 区分是否缺失，再对缓冲区的字节解码。

文件格式读写入口接受原生 `Path` 和逻辑引用。原生路径由本机文件系统打开，逻辑引用按当前文件系统上下文解析。需要防写保护时给 `readFileAs` 或 `readOptionalFileAs` 传 `lock: t`。请求的保护无法取得时，读取会报告错误。

`writeFileAs` 需要所选格式提供编码器。用 `publishFileAs(formats.Text, path, value)` 可以先写入并关闭暂存文件，再原子替换目标。省略 `temporary` 时，file provider 在目标旁独占创建暂存文件。目标为 `a.exe` 时，自动暂存名为 `a.exe.<随机串>.tmp`。显式名称必须以 `.tmp` 结尾，发生碰撞时在 `.tmp` 前加入随机段重试。`formats.Text` 的编码就是原样输出文本；`formats.JSON` 编码支持的 JSON 值。自定义 `TextFormat` 如果没有提供编码器，调用它的 `encode` 会明确报“这个文本格式没有编码器”。

EOL 和矢量图文本 EVL 共用[文件头与注释规则](../reference/language/lexical.md)。字符串里的 `//` 和对象图锚点 `@#id` 保持原意。进制原生数位格式 EOD、EVD 和 EDB 不处理文本文件头或注释。

`el:graphics/vector/evd.el` 提供两种矢量图格式的读写接口。

| 格式 | 内存读写 | 文件读写 |
| --- | --- | --- |
| EVL 文本（`Text`） | `readEvl`、`writeEvl` | `readEvlFile`、`writeEvlFile` 或 `formats.EVL` |
| EVD 数位数据（`Buffer` / `Number[]`） | `readEvd`、`writeEvd` | `readEvdFile`、`writeEvdFile` 或 `formats.EVD` |

`el:formats/serialization/io.el` 提供文件读写简写。EOL 用 `scanFile(path)` 和 `printFile(path, value)`，EOD 用 `readFile(path)` 和 `writeFile(path, value)`。

| 格式对象 | 写入值 | 编码约定 |
| --- | --- | --- |
| `formats.Text` / `formats.Buffer` | `Text` / `Buffer` | 原样 UTF-8 文本或字节。 |
| `formats.JSON` / `formats.JSONC` / `formats.JSON5` | 支持的标量、数组和公开数据对象 | JSONC 输出严格 JSON；JSON5 另允许非有限数。 |
| `formats.JSONLines` | 值数组 | 每个值一行 JSON。 |
| `formats.YAML` | 支持的标量、数组和公开数据对象 | 输出带引号键的流式集合，支持非有限数；共享对象按树展开，循环引用报错。 |
| `formats.TOML` | `Toml.Table` 根表 | 嵌套表编码为内联表，保留日期时间类型；重复键报错。 |
| `formats.XML` | `XmlDocument` | 验证文档结构并转义文本和属性；拒绝非法节点内容。 |
| `formats.CSV` / `formats.TSV` | `Text[][]` | 按需加引号、内部引号双写，以 CRLF 结束记录；每行至少一个单元格。 |
| `formats.INI` | 文本字段和一层节对象组成的公开数据对象 | 根键先于节输出，拒绝无法无损表示的名称和值。 |
| `formats.EOL` / `formats.EOD` | 满足对应序列化能力合同的值 | 使用现有自包含序列化编码，保存 EL 的类型与共享关系。 |
| `formats.XLSX` / `formats.ODS` | `Workbook` | 用目标基数封装工作簿部件。 |
| `formats.StandardXLSX` / `formats.StandardODS` | `Workbook` | 通过固定协议和 Office 软件交换文件。 |
| `formats.DOCX` / `formats.ODT` | `WordDocument` | 用目标基数封装文档部件。 |
| `formats.StandardDOCX` / `formats.StandardODT` | `WordDocument` | 通过固定协议和 Office 软件交换文件。 |
| `formats.PNG` / `formats.JPEG` / `formats.AVIF` | `RgbaImage` | 按目标基数保存无损像素。 |
| `formats.StandardPNG` / `formats.StandardJPEG` / `formats.StandardAVIF` | `RgbaImage` | 按指定标准与外部软件交换图像。 |

数位格式沿用文件扩展名，文件头记录格式和数位配置。需要指定较小基数时，可通过格式工厂或编解码函数配置，读写使用相同基数。EL 归档的 `ArchiveOptions.radix`、EOD 的 `EodFormat(radix: 2)` 都使用这条规则。

这些编码器重新生成内容，不保留原文件的注释或排版。JSON、YAML 和 TOML 写入器对数值使用精确转换；格式数值词素范围内不能精确表示的数（例如 `1 / 3`）会报错，不会静默舍入。可以先修改解码得到的数据，再用同一种格式写出；TOML 和 XML 保留各自的数据模型，不把任意 EL 对象当作对应文档。

文本格式通过 `JsonLimits` 控制输出字节与编码工作预算。EOL/EOD 格式中的 `SerializationLimits` 节点、深度和整数限制只用于解码；编码调用对应序列化入口，生成完整结果后才检查字节上限。自定义 `TextFormat` 仍可只提供解码器。

!!! note "JSON 与 EL 序列化的用途"
    JSON 编码只接受编码器支持的值，并受格式预算限制。需要按 EL 序列化合同保存结构化值时，使用语言规范第 15 章的 EOL/EOD 入口生成文本或字节，再交给显式写入。

如果你已经知道结果应该有哪些字段，可以给格式加上 `.of(User)`，也可以只选择需要的字段。见[按类型读取 JSON 与表格](typed-formats.md)。

## INI 配置：节和键保留名字，值保持文本

下面是一个完整的内存解析示例；`readField` 也可以读取 INI 返回的动态对象成员：

```el
import { formats, parseAs } from "el:formats/"
import { readField } from "el:language/objects.el"

let config = parseAs(formats.INI, "name=demo\n[server]\nport=8080\n")
let server = readField(config, "server")
console.stdout.writeLine(readField(config, "name"))
console.stdout.writeLine(readField(server, "port"))
```

预期输出：

```text
demo
8080
```

`port` 的值是文本 `"8080"`，不会自动变成数字。若配置已保存在 UTF-8 文件 `config.ini` 中，可以直接读取：

```el
import { readFileAs } from "el:filesystem/"
import { formats } from "el:formats/"

let config = readFileAs(formats.INI, "file:./config.ini")
```

当前支持轻量 INI 方言：

- 节写作 `[server]`；第一个节之前的键放在根对象中，节内的键放在对应节对象中。
- 键和值以 `=` 或 `:` 分隔，两端空格和制表符会去掉；节名和键名区分大小写。
- `;` 和 `#` 支持整行注释；节头后也允许注释。值中的这些字符仍是文本，不会作为行尾注释去掉。
- 重复键使用最后一个值，重复节合并；标量键与节名冲突会报错。
- 值按字面文本保留，不处理引号、转义、插值或多行值。

可通过 `INIFormat(limits)` 构造带输入字节和解析预算的格式对象。语法错误或资源超限会抛异常。内存编码用 `serializeAs(formats.INI, value)`，写入文件用 `writeFileAs`。

```el
import { writeFileAs } from "el:filesystem/"
import { formats } from "el:formats/"

writeFileAs(formats.INI, "file:./config.ini", @{ name: "demo", server: @{ port: "8080" } })
```

写入器不自动将数字转换成文本；空白位于名称或值两端、多行值、超过一层的节，以及含语法分隔符的名称都会报错，避免写出后含义改变。接口参数见 [INI API 参考](api/modules/formats/ini/index.md)。

## 先猜：服务器返回 404，`request` 会抛异常吗？

??? question "先猜：`request("https://example.com/missing")` 收到 404 时，是抛异常还是正常返回？"
    正常返回。HTTP 错误状态**不抛异常**，`request` 把状态码、头与完整响应体交给你，要自己检查 `response.ok`。只有连接、DNS、超时这类传输层失败才抛 `NetworkError`。

## HTTP 错误状态不抛异常，要自己检查

`request(url, options)` 返回 `HttpResponse`，它保留状态码、头与完整响应体。

```el
import { request, HttpOptions, HttpStatusError, HttpHeader } from "el:network/"
import { formats } from "el:formats/"

let response = request("https://example.com/status", HttpOptions(@{ timeout: 5s }))
if (!response.ok) throw HttpStatusError(response)
console.stdout.writeLine("status: ", response.status)
console.stdout.writeLine(response.text())
```

`HttpResponse` 的常用成员：`status`、`ok`、`headers`、`body`、`url`、`header(name)`、`text()`、`parseAs(format)`、`validateAndParseAs(format)`。后两个方法只处理正文，调用前自己检查 `response.ok`。

### 一步取到解码后的结果

`fetchAs(format, url, options)` 检查 HTTP 状态，并按服务端约定直接读取响应体。状态不在 2xx 时抛 `HttpStatusError`。还需要确认正文格式时用 `fetchAndValidateAs`。

```el
let config = fetchAs(formats.JSON, "https://example.com/config.json", HttpOptions(@{ timeout: 5s }))
```

### 限制响应大小和请求时间

`HttpOptions` 通过对象字面量覆盖默认值。下面的 POST 请求发送两个字节，设置十秒超时，并分别限制消息头和正文容量。

```el
let options = HttpOptions(@{
	method: "POST",
	headers: @[HttpHeader("Content-Type", "text/plain")],
	body: @[104, 105],
	maximumHeaderBytes: 128kd,
	maximumBodyBytes: 8md,
	timeout: 10s
})
```

`maximumHeaderBytes`、`maximumBodyBytes` 和 `JsonLimits.bytes` 都接受 `FileSize`。在二进制、每个地址单元 8 位的目标上，`128kd` 对应 16 KiB，`8md` 对应 1 MiB。若已有以地址单元计的大小，用 `FileSize.fromAddressUnits(count)`。

默认超时为 `30s`，默认不重试。缓冲的 GET 和 HEAD 请求可以用 `maximumRetries` 指定重试次数，等待和重试共享同一份超时预算。连接、DNS、超时或重定向失败会抛 `NetworkError`。`fetchAs` 和 `fetchAndValidateAs` 遇到非 2xx 状态会抛 `HttpStatusError`，可通过 `error.response` 查看响应。

## JSON 取到成员后，检查值的类型

`readFileAs` 使用 `formats.JSON` 读取并解析文件。JSON 格式错误会抛出 `ParseError`。解析后的文档值可以按文本键取成员。

```el
let config = readFileAs(formats.JSON, "file:./config.json")
let name = config["name"]

if (name is Text) console.stdout.writeLine("name: ", name)
else console.stdout.writeLine("name 不是字符串")
```

JSON 的 `null` 解析为 `nil`；默认解析出的对象省略值为 `null` 的成员。布尔值解析为 `t` 或 `f`，字符串和数值分别解析为 `Text` 和 `Number`，数组和对象解析为对应的 EL 容器。读取对象成员后，可以用 `is` 检查值的类型。`maximumSize` 接受前文介绍的 `FileSize`，用来限制输入容量。

## 完整例子：读写配置文件

文件不存在、JSON 无法解析，或者根值没有文本类型的 `name` 成员时，使用默认名称 `"anonymous"`。权限等读取错误继续抛出。

```el
import { readOptionalFileAs } from "el:filesystem/"
import { formats } from "el:formats/"
import { DynamicObject, readField } from "el:language/objects.el"
import { ParseError } from "el:text/patterns/"

fn loadName() {
	try {
		let config = readOptionalFileAs(formats.JSON, "file:./config.json")
		if (config isnot DynamicObject) return "anonymous"
		let value = readField(config, "name")
		if (value is Text) return value
		return "anonymous"
	} catch (error) {
		if (error is ParseError) return "anonymous"
		throw error
	}
}
```

写配置时交给 JSON 编码器处理引号、反斜杠和换行：

```el
import { writeFileAs } from "el:filesystem/"
import { formats } from "el:formats/"

fn saveName(name: Text) {
	discard(writeFileAs(formats.JSON, "file:./config.json", @{ name: name }))
}
```

## 完整例子：请求并解析 JSON

```el
import { fetchAndValidateAs, HttpOptions, HttpStatusError, NetworkError } from "el:network/"
import { formats } from "el:formats/"
import { readField } from "el:language/objects.el"

fn fetchName(url: Text) {
	let config = fetchAndValidateAs(formats.JSON, url, HttpOptions(@{ timeout: 5s }))
	let value = readField(config, "name")
	if (value is Text) return value
	throw StateError("响应里没有 name 字符串")
}

try {
	console.stdout.writeLine("name: ", fetchName("https://example.com/config.json"))
} catch (error: HttpStatusError) {
	console.error.value(error)
} catch (error: NetworkError) {
	console.error.value(error)
}
```

两个 `catch` 分别处理“服务器返回了错误状态”和“请求本身失败”，正文未通过 JSON 校验或缺少文本字段时，异常继续向外传播。`console.error.value(error)` 发出该等级的结构化展示记录，默认走 stderr。

!!! warning "常见坑：错误发生在哪一层"
    - 文件不存在却得到空串：那是代码把失败吞了。默认入口抛异常，`readOptionalFileAs` 在打开时确认文件缺失才返回 `nil`；如果格式本身也能解出 `nil`，还要按前文的方法区分两种情况。
    - 自定义 `TextFormat` 报“没有编码器”：构造它时需要传入 `write`；内置 INI 已提供编码器，值仍须符合其文本与节结构限制。
    - 404 之后程序继续往下跑：`request` 不抛 HTTP 错误，必须检查 `response.ok`，或用 `fetchAs`。
    - 用 `https://...` 去列目录或写文件：Web provider 只保证读，缺能力时返回明确错误。

文件与网络共用同一套失败语义：失败要用异常或 `nil` 表达，上限要在解码之前生效，而不是靠猜一个默认值继续跑。

??? note "可选 · 深入：为什么要有逻辑文件系统"
    逻辑位置的意义是让同一段代码换一个 provider 就换一种存储：本地文件、HTTP 资源、未来的其它后端都走同一套 `Location`、读、写与失败语义。代价是你不能把系统路径直接塞进去，也不能假设“文件系统”只有本地磁盘。`maximumSize`、`HttpOptions.maximumBodyBytes` 这些上限是这套模型的一部分：它们在解析之前就把过大的输入挡掉。

## 带走这三样

- 用 `formats.Text` 或 `formats.Buffer` 指定 `As` 读写的格式。允许文件缺失时用 `readOptionalFileAs`。
- `file:` 和 `https:` 由不同 provider 处理，逻辑引用在解析时与当前上下文结合。
- 用 `request` 时检查 `response.ok`。`fetchAs` 检查 HTTP 状态，`fetchAndValidateAs` 还检查正文格式。

## 下一站：图形界面

> 数据能在终端里读写之后，下一步是让它出现在窗口里。EL 的界面用什么描述，又为什么不是 HTML？

- 主推进：[图形界面](gui.md)：对象图、两种建界面入口、事件与定时器。
- 想先练手：[命令行工具](../practice/cli-tool.md)：把文件读写、参数和退出码串成一个工具。
- 后面会用到：[错误处理与异步](../language/errors-async.md)：超时、状态码和解析失败的类型与捕获写法。
