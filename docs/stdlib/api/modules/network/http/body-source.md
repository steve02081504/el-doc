# network/http/body-source.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/network.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 成员总览

- [HttpBodySource.remainingBytesHint](#api-2f00435080e9cded2b3e)

## HTTP 正文运输源 {#api-7168974bccc7435647fd}

源码：`src/stdlib/network/http/body-source.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/network/http/body-source.el#L1)

为 HTTP 正文读取器提供内部单所有者接口。

## HttpBodySource {#api-109e53e24f045ef65a0b}

源码：`src/stdlib/network/http/body-source.el:97` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/network/http/body-source.el#L97)

内部的 HTTP 正文运输基类。复制响应头元数据，具体读取与关闭由子类实现；调用方须串行访问。

```el-signature
export @assign(mode: "shared")
@defaults(options: @{text: disableDefault(EolCodec), binary: disableDefault(EodCodec)})
class HttpBodySource
```

### 示例：构造并读取响应元数据，不发请求

```el
import { HttpBodySource } from "el:network/http/body-source.el"
import { HttpResponse } from "el:network/http/model.el"
let head = HttpResponse(200, @[], Buffer(), "https://example.com/")
let source = HttpBodySource(head)
console.stdout.writeLine(source.status)
```

## HttpBodySource.remainingBytesHint {#api-2f00435080e9cded2b3e}

源码：`src/stdlib/network/http/body-source.el:121` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/network/http/body-source.el#L121)

无需读取运输层即可取得尚未交付的 HTTP 正文字节提示。失败后的来源返回 nil。

```el-signature
fn remainingBytesHint(): RemainingCountHint | nil_t
```

**返回类型**：[`RemainingCountHint`](../../collections/sequences/remaining-count.md#api-c44d294d4afb4c41d7c7) | [`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

### 示例：没有校验过帧长度时不推测剩余字节

```el
import { HttpBodySource } from "el:network/http/body-source.el"
import { HttpResponse } from "el:network/http/model.el"
let head = HttpResponse(200, @[], Buffer(), "https://example.com/")
let source = HttpBodySource(head)
console.stdout.writeLine(source.remainingBytesHint() is nil_t)
```
