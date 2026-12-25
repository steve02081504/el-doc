# formats/catalog.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/formats.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 成员总览

- [Formats.Text](#api-426f29b608524232d1d5)
- [Formats.JSON](#api-8c6a74f0dcca022a47fe)
- [Formats.YAML](#api-fbf92ae2683761a0bdfd)
- [Formats.TOML](#api-240e3be06bf30f869deb)
- [Formats.XML](#api-16c927493243aabde36f)
- [Formats.CSV](#api-b577f657350bd8920ef1)
- [Formats.TSV](#api-a368a8e76619448572b9)
- [Formats.INI](#api-55d67e200d0125b39d56)
- [Formats.Form](#api-266ca4be1f845b2932f7)
- [Formats.EOL](#api-9fe555883af8dd171bdf)
- [Formats.EOD](#api-3d30528a276ce4d8b0b0)

## 格式目录 {#api-bc832bfaac9dbbe0df96}

源码：`src/stdlib/formats/catalog.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/catalog.el#L1)

提供常用文件格式的读写配置。

## Formats.Text {#api-426f29b608524232d1d5}

源码：`src/stdlib/formats/catalog.el:48` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/catalog.el#L48)

返回按 UTF-8 读取和写入原样文本的格式对象。

```el-signature
get Text()
```

### 示例：将文本格式写入文件

```el
import { formats } from "el:formats/"
import { writeFileAs } from "el:filesystem/"
writeFileAs(formats.Text, "file:./copy.txt", "already text")
```

## Formats.JSON {#api-8c6a74f0dcca022a47fe}

源码：`src/stdlib/formats/catalog.el:58` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/catalog.el#L58)

返回严格 JSON 格式对象；支持 JSON 解码与编码。

```el-signature
get JSON()
```

### 示例：读取 JSON 文件

```el
import { formats } from "el:formats/"
import { readFileAs } from "el:filesystem/"
let config = readFileAs(formats.JSON, "file:./config.json")
let port = config.server?.port ? 8080
```

## Formats.YAML {#api-fbf92ae2683761a0bdfd}

源码：`src/stdlib/formats/catalog.el:73` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/catalog.el#L73)

返回 YAML 文本读写格式；编码输出流式集合，不保留注释或排版。

```el-signature
get YAML()
```

### 示例：读取 YAML 配置

```el
import { formats } from "el:formats/"
import { readFileAs } from "el:filesystem/"
let config = readFileAs(formats.YAML, "file:./config.yaml")
```

## Formats.TOML {#api-240e3be06bf30f869deb}

源码：`src/stdlib/formats/catalog.el:83` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/catalog.el#L83)

返回保留 TOML 日期与时间类型的读写格式，可写入动态对象或 Toml.Table。

```el-signature
get TOML()
```

### 示例：写出 TOML

```el
import { formats, parseAs } from "el:formats/"
import { writeFileAs } from "el:filesystem/"
let value = parseAs(formats.TOML, "port = 8080")
writeFileAs(formats.TOML, "file:./config.toml", value)
```

## Formats.XML {#api-16c927493243aabde36f}

源码：`src/stdlib/formats/catalog.el:93` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/catalog.el#L93)

返回 XmlDocument 文档读写格式。

```el-signature
get XML()
```

### 示例：写出 XML

```el
import { formats, parseAs } from "el:formats/"
import { writeFileAs } from "el:filesystem/"
let value = parseAs(formats.XML, "<message>hello</message>")
writeFileAs(formats.XML, "file:./message.xml", value)
```

## Formats.CSV {#api-b577f657350bd8920ef1}

源码：`src/stdlib/formats/catalog.el:101` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/catalog.el#L101)

返回 CSV 表格读写格式，单元格使用文本，编码使用 CRLF 记录结束。

```el-signature
get CSV()
```

### 示例：读取 CSV 文件

```el
import { formats } from "el:formats/"
import { readFileAs } from "el:filesystem/"
let rows = readFileAs(formats.CSV, "file:./table.csv")
```

## Formats.TSV {#api-a368a8e76619448572b9}

源码：`src/stdlib/formats/catalog.el:110` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/catalog.el#L110)

返回制表符分隔文本读写格式；单元格使用文本。

```el-signature
get TSV()
```

### 示例：写出 TSV

```el
import { formats } from "el:formats/"
import { writeFileAs } from "el:filesystem/"
writeFileAs(formats.TSV, "file:./table.tsv", @[@["name", "role"], @["Ada", "engineer"]])
```

## Formats.INI {#api-55d67e200d0125b39d56}

源码：`src/stdlib/formats/catalog.el:123` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/catalog.el#L123)

返回轻量 INI 方言的文本读写格式；编码拒绝无法无损表示的名称、值和嵌套结构。

```el-signature
get INI()
```

### 示例：读取 INI 配置

```el
import { formats } from "el:formats/"
import { readFileAs } from "el:filesystem/"
let config = readFileAs(formats.INI, "file:./config.ini")
```

### 示例：写出 INI 配置

```el
import { formats } from "el:formats/"
import { writeFileAs } from "el:filesystem/"
writeFileAs(formats.INI, "file:./config.ini", @{ name: "demo", server: @{ port: "8080" } })
```

## Formats.Form {#api-266ca4be1f845b2932f7}

源码：`src/stdlib/formats/catalog.el:131` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/catalog.el#L131)

读写 URL 编码表单，按原顺序保留重复字段。

```el-signature
get Form()
```

### 示例：读取内存里的表单

```el
import { formats, parseAs } from "el:formats/"
let fields = parseAs(formats.Form, "tag=el&tag=language")
```

## Formats.EOL {#api-9fe555883af8dd171bdf}

源码：`src/stdlib/formats/catalog.el:139` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/catalog.el#L139)

返回自包含 EOL 文本读写格式；节点、深度和整数限制用于解码，字节上限也在编码完成后检查。

```el-signature
get EOL()
```

### 示例：写出 EOL

```el
import { formats } from "el:formats/"
import { writeFileAs } from "el:filesystem/"
writeFileAs(formats.EOL, "file:./value.eol", @[1, 2, 3])
```

## Formats.EOD {#api-3d30528a276ce4d8b0b0}

源码：`src/stdlib/formats/catalog.el:147` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/catalog.el#L147)

返回目标基数的自包含 EOD 数位文件格式；节点、深度和整数限制用于解码，地址单元上限也在编码完成后检查。

```el-signature
get EOD()
```

### 示例：写出 EOD

```el
import { formats } from "el:formats/"
import { writeFileAs } from "el:filesystem/"
writeFileAs(formats.EOD, "file:./value.eod", @[1, 2, 3])
```

## formats {#api-74c1cd6dfd7b87078df0}

源码：`src/stdlib/formats/catalog.el:177` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/catalog.el#L177)

标准格式对象集合，提供 Text、JSON、YAML、CSV 等格式值。

```el-signature
export const formats = Formats()
```

**类型**：[`Formats`](../../types.md#api-9edf0c3d7723347e2db6)

### 示例：选择 JSON 解码器

```el
import { formats } from "el:formats/"
import { readFileAs } from "el:filesystem/"
let config = readFileAs(formats.JSON, "file:./config.json")
```
