# network/http/routing.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/network.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## HTTP 路由匹配 {#api-83e68dbf85337b187d83}

源码：`src/stdlib/network/http/routing.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/network/http/routing.el#L1)

从调用方提供的路由顺序中选择首个方法和路径均匹配的条目。

## HttpRoute {#api-2b57f346f9aff168c393}

源码：`src/stdlib/network/http/routing.el:63` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/network/http/routing.el#L63)

匹配区分大小写的方法和路径。模式中的 :name 匹配一个非空路径段。
斜杠先分段，再解码段内百分号转义。末尾斜杠与空段保留。

```el-signature
export @assign(mode: "shared") class HttpRoute
```

### 示例：定义带路径参数的 GET 路由

```el
import { HttpRoute } from "el:network/http/routing.el"
let route = HttpRoute("GET", "/items/:id")
```

## matchHttpRoute {#api-5ef6e3875939d428e51e}

源码：`src/stdlib/network/http/routing.el:113` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/network/http/routing.el#L113)

校验 origin-form 请求目标并按给定顺序选择首条路由。查询字符串不参与匹配。
参数保留原路径段顺序，段内转义斜杠仍属于同一个值。

```el-signature
export fn matchHttpRoute(routes: HttpRoute[], method: Text, target: Text): HttpRouteMatch | nil_t
```

**返回类型**：[`HttpRouteMatch`](../../../types.md#api-3158e63a7f2482558c54) | [`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

### 示例：按方法和路径匹配路由

```el
import { HttpRoute, matchHttpRoute } from "el:network/http/routing.el"
let routes = @[HttpRoute("GET", "/items/:id")]
let match = matchHttpRoute(routes, "GET", "/items/72?view=full")
```
