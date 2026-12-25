# network/http/static-source.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/network.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## HTTP 静态文件源 {#api-bb94a0a219c2facec99b}

源码：`src/stdlib/network/http/static-source.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/network/http/static-source.el#L1)

定义静态文件响应使用的根目录和文件接口。

## HttpStaticRoot {#api-0e67efb27300106513dd}

源码：`src/stdlib/network/http/static-source.el:25` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/network/http/static-source.el#L25)

调用方拥有此根目录。每次打开由实现负责维持同一目录身份。

```el-signature
export @assign(mode: "shared") class HttpStaticRoot
```

### 示例：从应用持有的根目录打开文件

```el
// @external root: HttpStaticRoot
import { HttpStaticRoot } from "el:network/http/static-source.el"
let source = root.openRelative("index.html")
if (source isnot nil_t) {
	try { console.stdout.writeLine(source.size) } finally { source.close() }
}
```
