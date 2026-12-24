# network/http/upload.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/network.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## HTTP 请求正文流 {#api-4e78feee69b74ffff09f}

源码：`src/stdlib/network/http/upload.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/network/http/upload.el#L1)

用按需读取函数提供一次性上传正文。

## HttpUpload {#api-497c9f7fc88d85bd304e}

源码：`src/stdlib/network/http/upload.el:29` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/network/http/upload.el#L29)

一次使用的上传正文。提供字节长度时发送 Content-Length，否则发送分块传输。
读取函数在请求调用者的任务中执行，输出不得超过请求大小。空数组表示正文结束。

```el-signature
export @assign(mode: "shared") class HttpUpload
```

### 示例：使用已知长度的一字节上传正文

```el
import { HttpUpload } from "el:network/http/"
let sent = f
let upload = HttpUpload(fn(maximum: FileSize): Number[] {
	if (sent | maximum == 0au) return @[]
	sent = t
	return @[65]
}, length: 1au)
```
