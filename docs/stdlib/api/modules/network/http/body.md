# network/http/body.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/network.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 成员总览

- [HttpResponseBody.read](#api-b4286a9de3b92ac11985)

## HTTP 响应流 {#api-16b42cbdfd6b8456489b}

源码：`src/stdlib/network/http/body.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/network/http/body.el#L1)

逐块读取 HTTP 或 HTTPS 响应。

## HttpResponseBody {#api-2533a737c4fff330d051}

源码：`src/stdlib/network/http/body.el:95` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/network/http/body.el#L95)

打开 HTTP 响应的顺序字节流。响应头在构造时取得，正文按需读取。
保留所有最终响应的状态，包括非成功状态。调用方显式关闭，可在 EOF 前关闭。
提供 `upload` 时保留首个非信息响应，不自动跟随重定向。

```el-signature
export @assign(mode: "shared")
@defaults(options: @{text: disableDefault(EolCodec), binary: disableDefault(EodCodec)})
class HttpResponseBody
```

### 示例：逐块读取并在退出时关闭响应

```el
import { HttpResponseBody } from "el:network/http/"
let response = HttpResponseBody("https://example.com/")
try {
	while (t) {
		let block = response.read(128kd)
		if (block.count == 0) break
		console.stdout.writeLine(block.count)
	}
} finally { response.close() }
```

## HttpResponseBody.read {#api-b4286a9de3b92ac11985}

源码：`src/stdlib/network/http/body.el:141` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/network/http/body.el#L141)

读取至多指定字节数，空数组表示已经到达正文结束。

```el-signature
fn read(maximumBytes: FileSize): Number[]
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)[]

### 示例：读取正文的第一个区块

```el
import { HttpResponseBody } from "el:network/http/"
let response = HttpResponseBody("https://example.com/")
try {
	console.stdout.writeLine(response.read(32kd).count)
} finally { response.close() }
```
