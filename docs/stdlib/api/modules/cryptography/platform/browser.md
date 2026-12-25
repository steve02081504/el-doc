# cryptography/platform/browser.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/cryptography.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 浏览器平台 SHA-256 适配 {#api-795afcf3cfa875b8ba2f}

源码：`src/stdlib/cryptography/platform/browser.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/cryptography/platform/browser.el#L1)

小块字节优先使用浏览器 Web Crypto；超大块与流式文件摘要走纯 EL 定宽 SHA-256。
