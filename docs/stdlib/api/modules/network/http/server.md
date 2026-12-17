# network/http/server.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/network.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 成员总览

- [HttpService.serve](#api-629f5e882fe3ddb5bb7c)

## HTTP/1.1 服务端 {#api-afd74d3ab4b12ee6d436}

源码：`src/stdlib/network/http/server.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/network/http/server.el#L1)

读取请求并分派路由，交付状态、头字段和响应正文。

## HttpService {#api-173ed670d310df6b3933}

源码：`src/stdlib/network/http/server.el:577` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/network/http/server.el#L577)

可在手动接入的连接、HTTP 和 HTTPS 监听器间共享的请求处理配置。

```el-signature
export @assign(mode: "shared") class HttpService
```

### 示例：为已有路由设置请求体上限

```el
// @external routes: HttpServerRoute[]
let service = HttpService(routes, maximumBodyBytes: 8md)
```

## HttpService.serve {#api-629f5e882fe3ddb5bb7c}

源码：`src/stdlib/network/http/server.el:604` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/network/http/server.el#L604)

接管当前连接，包含协商和失败时的关闭。来源和协商回调只对当前连接有效。

```el-signature
fn serve(connection: ByteConnection, source: Text | nil_t = nil, negotiate: (fn(HttpDeadline | nil_t): ByteConnection) | nil_t = nil, runner: HttpServiceRunner | nil_t = nil)
```

### 示例：处理已接受的连接

```el
// @external service: HttpService, connection: ByteConnection
service.serve(connection)
```
