# game/gate-http.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/game.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 联网通路控制端点 {#api-d3b35ad788734218a000}

源码：`src/stdlib/game/gate-http.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/gate-http.el#L1)

挂到串行 HTTPS 宿主。连接认证先于解码，正文只经应用的声明式协议解释。
应用签名绑定操作路径和完整正文。重连沿用请求身份，先查态再继续。
