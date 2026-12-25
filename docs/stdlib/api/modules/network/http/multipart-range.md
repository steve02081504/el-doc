# network/http/multipart-range.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/network.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## HTTP 字节区间响应 {#api-dd6a327226684d561c53}

源码：`src/stdlib/network/http/multipart-range.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/network/http/multipart-range.el#L1)

解析缓冲响应中的单个或多个字节区间。

## HttpRangePart {#api-4e3002d123526baf0007}

源码：`src/stdlib/network/http/multipart-range.el:22` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/network/http/multipart-range.el#L22)

一段 HTTP 206 响应的字节区间、头和原始八位字节。

```el-signature
export @assign(mode: "copy") class HttpRangePart
```

### 示例：读取首段的原始字节

```el
import { HttpHeader, HttpRangePart, HttpResponse, parseRangeResponse } from "el:network/http/"
let response = HttpResponse(206, @[HttpHeader("Content-Range", "bytes 0-0/10")], Buffer.from(@[65]), "https://example.com/data")
let part: HttpRangePart = parseRangeResponse(response)[0]
console.stdout.writeLine(part.body[0])
```

## parseRangeResponse {#api-8666b6ea6d9cb791484b}

源码：`src/stdlib/network/http/multipart-range.el:131` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/network/http/multipart-range.el#L131)

按服务器响应顺序解析 HTTP 206 的一段或多段字节区间。服务器可合并请求的区间。

```el-signature
export fn parseRangeResponse(response: HttpResponse): HttpRangePart[]
```

**返回类型**：[`HttpRangePart`](multipart-range.md#api-4e3002d123526baf0007)[]

**参数**：response 完整的缓冲 HTTP 响应。

**返回值**：每段区间的范围、头与字节。

### 示例：解析单区间响应

```el
import { HttpHeader, HttpResponse, parseRangeResponse } from "el:network/http/"
import { Buffer } from "el:streams/buffer.el"
let response = HttpResponse(206, @[HttpHeader("Content-Range", "bytes 0-0/10")], Buffer.from(@[65]), "https://example.com/data")
let parts = parseRangeResponse(response)
```
