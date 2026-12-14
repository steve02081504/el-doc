# network/http/index.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/network.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## HTTP 客户端 {#api-f427db0b17ef488d9837}

源码：`src/stdlib/network/http/index.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/network/http/index.el#L1)

提供阻塞式 HTTP/HTTPS 请求入口及响应模型；实际协议能力取决于目标平台。

## HttpConnectionPool {#api-1a4c94912d7ebaef5f62}

源码：`src/stdlib/network/http/index.el:65` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/network/http/index.el#L65)

保存调用方拥有的 HTTP 缓冲 GET／HEAD 空闲传输。
POSIX 的 HTTPS 需匹配 DER 锚和 CA 来源。Windows 复用采用系统信任且成功隔离的 WinHTTP 会话。
活跃请求独占连接。关闭时释放空闲连接，活跃连接完成后关闭。
空闲容量用满时，新归还的连接替换最早归还的空闲连接。

```el-signature
@assign(mode: "shared")
@defaults(options: @{text: disableDefault(EolCodec), binary: disableDefault(EodCodec)})
export class HttpConnectionPool
```

### 示例：复用同一个来源的连接

```el
import { HttpConnectionPool, request, HttpOptions } from "el:network/http/"
let pool = HttpConnectionPool(4)
try { discard(request("http://example.com/", HttpOptions(), pool)) }
finally { pool.close() }
```

## request {#api-12cc1d63b1d2ff501929}

源码：`src/stdlib/network/http/index.el:232` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/network/http/index.el#L232)

发送 HTTP 请求并返回状态、响应头与响应体。

```el-signature
export fn request(url: Text, options: HttpOptions = HttpOptions(), pool: HttpConnectionPool | nil_t = nil): HttpResponse
```

**返回类型**：[`HttpResponse`](model.md#api-e49096dfd951764c068f)

**参数**：url HTTP 或 HTTPS URL。

**参数**：options 请求方法、请求头、请求体与重定向等选项。

**参数**：pool 可选的调用方连接池。

**返回值**：HTTP 响应；非成功状态仍作为响应返回，除非调用方另行检查状态。

**失败与异常**：网络、协议、重定向策略或当前目标不支持时抛出 NetworkError。

### 示例：读取 HTTP 响应状态

```el
import { request } from "el:network/http/"
let response = request("https://example.com/")
console.stdout.writeLine(response.status)
```

## requestRanges {#api-f651311221161ad9952e}

源码：`src/stdlib/network/http/index.el:252` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/network/http/index.el#L252)

用一次 GET 请求一个或多个字节区间，返回服务器实际返回的区间。

```el-signature
export fn requestRanges(url: Text, intervals: Text[], options: HttpOptions = HttpOptions()): HttpRangePart[]
```

**返回类型**：[`HttpRangePart`](multipart-range.md#api-4e3002d123526baf0007)[]

**参数**：url HTTP 或 HTTPS URL。

**参数**：intervals 如 "5-9"、"20-" 或 "-12" 的字节区间。

**参数**：options GET 请求选项。Range 和 Accept-Encoding 由该入口设置。

**返回值**：HTTP 206 的区间响应，服务器可以合并区间或只返回可满足的区间。

**失败与异常**：其它状态抛出 HttpStatusError，格式、网络或选项错误抛出 NetworkError。

### 示例：请求资源开头的十六字节

```el
import { requestRanges } from "el:network/http/"
let parts = requestRanges("https://example.com/data.bin", @["0-15"])
```

## fetchResponse {#api-ca8da462853c61d0dde8}

源码：`src/stdlib/network/http/index.el:276` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/network/http/index.el#L276)

使用标准 HTTP 缓存获取响应；过期响应按服务器验证信息重新校验。

```el-signature
export fn fetchResponse(url: Text, options: HttpOptions = HttpOptions()): HttpResponse
```

**返回类型**：[`HttpResponse`](model.md#api-e49096dfd951764c068f)

**参数**：url HTTP 或 HTTPS URL。

**参数**：options 请求选项。

**返回值**：HTTP 响应，包括非成功状态。

**失败与异常**：网络、协议或重定向策略错误。

### 示例：通过标准缓存获取页面并读取状态码

```el
import { fetchResponse } from "el:network/http/"
let response = fetchResponse("https://example.com/")
console.stdout.writeLine(response.status)
```

## fetchAs {#api-fe57871ae4aba18485ea}

源码：`src/stdlib/network/http/index.el:296` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/network/http/index.el#L296)

请求 URL，并用指定格式解码成功响应体。

```el-signature
export fn fetchAs(format, url: Text, options: HttpOptions = HttpOptions())
```

**参数**：format 提供 parse 方法的格式对象。调用方接受服务端按约定格式返回数据，若要检测格式错误则使用 fetchAndValidateAs。

**参数**：url HTTP 或 HTTPS URL。

**参数**：options 请求选项。

**返回值**：解码后的格式值。

**失败与异常**：网络请求失败、响应状态不成功或格式解码失败时抛出异常；HTTP 状态错误包含响应。

### 示例：获取 JSON 配置

```el
import { fetchAs, HttpOptions } from "el:network/"
import { formats } from "el:formats/"
let config = fetchAs(formats.JSON, "https://example.com/config.json", HttpOptions(@{ timeout: 5s }))
```

## fetchAndValidateAs {#api-f56d2c006d743dd3f4df}

源码：`src/stdlib/network/http/index.el:307` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/network/http/index.el#L307)

请求成功后在解码过程中校验响应正文，保留格式错误的诊断。

```el-signature
export fn fetchAndValidateAs(format, url: Text, options: HttpOptions = HttpOptions())
```

### 示例：检查响应正文并读取 JSON

```el
// @external url: Text
let config = fetchAndValidateAs(formats.JSON, url)
```
