# 本机 HTTP 与处理器切换

> 同一个地址，两次相同的 `curl` 命令，先后返回 `v1` 和 `v2`。进程没有重启，服务在两次请求之间换了答案：变化发生在哪一行？

用同一个监听器依次处理两次请求。第一次响应后替换变量里的函数，第二次取出新函数。程序只演示串行分发，两个请求没有重叠，也没有加载新模块。示例尚未编译或运行。

## 先让 HTTP 客户端收到响应

把完整程序保存为 `server.el`。它只接受回环请求、只处理 `GET /health`、每次响应后关闭该连接。读完两个连接后退出。读取请求头有整块长度和超时预算，例子不将请求正文交给业务代码。

```el
import { listenTcp } from "el:network/"
import { encodeUtf8 } from "el:text/encoding/utf8.el"
import { HttpWireReader } from "el:network/http/wire.el"

fn response(status: Text, body: Text): Number[] {
	let payload = encodeUtf8(body)
	return encodeUtf8("HTTP/1.1 " + status + "\r\nContent-Type: text/plain; charset=utf-8\r\nContent-Length: " + Text(payload.count) + "\r\nConnection: close\r\n\r\n" + body)
}

let listener = listenTcp("127.0.0.1", 8765)
let health: fn(): Text = fn(): Text { return "v1\n" }
try {
	console.stdout.writeLine("http://127.0.0.1:8765/health")
	for ..2 {
		let connection = listener.accept()
		try {
			let reader = HttpWireReader(connection, 3000)
			let remaining = 8192
			let requestLine = reader.line(remaining)
			remaining -= Number(requestLine.count) + 2
			while (t) {
				let line = reader.line(remaining)
				remaining -= Number(line.count) + 2
				if (line == "") break
			}
			let current = health
			if (requestLine == "GET /health HTTP/1.1" | requestLine == "GET /health HTTP/1.0") {
				connection.send(response("200 OK", current()))
			} else connection.send(response("404 Not Found", "unknown route\n"))
			health = fn(): Text { return "v2\n" }
		} finally {
			connection.close()
		}
	}
} finally {
	listener.close()
}
```

在第一扇终端运行 `el run server.el`。看到地址后，在第二扇终端连续运行下面两次。Windows PowerShell 可用 `curl.exe`。

```sh
curl -i http://127.0.0.1:8765/health
curl -i http://127.0.0.1:8765/health
```

两次状态都是 `200 OK`，正文分别为 `v1` 和 `v2`。

`response` 把状态行、三个头和正文拼成一段字节。==`Content-Length` 数的是 UTF-8 字节，不是字符数。== 正文为 `v1\n` 时两者碰巧一样；换成中文，一个汉字占三个字节，用字符数填就会短。这里先 `encodeUtf8(body)` 再取 `payload.count`，量的正是字节。

| 片段 | 在这段代码里 |
| --- | --- |
| 状态行 | `HTTP/1.1 200 OK` |
| 头 | `Content-Type`、`Content-Length`、`Connection: close` |
| 空行与正文 | 空行之后是 `v1\n` |

若先打开浏览器，它可能额外请求站点图标，占用本例的第二个连接。验收顺序用 curl 固定。

## 验证切换发生在哪一步

重新运行程序，把第一次请求改为访问 `/missing`，第二次仍访问 `/health`。预期先得到 404，再得到 `v2`。赋值在分支外，所以第一次响应即使是 404，也会触发切换。

要保存跨进程的数据，可以单独练习[账户数据写入与重开](account-store.md)。要讨论多个请求同时到达的情况，读[会话与模块更新的设计笔记](service-design.md)。
