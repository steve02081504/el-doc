# streams/transfer-size.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/streams.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 原生流首选传输规模 {#api-6c3df6aae57985d85819}

源码：`src/stdlib/streams/transfer-size.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/streams/transfer-size.el#L1)

计算连续原生 I/O 操作单次请求的暂存地址单元数。

## transferUnits {#api-34899edb2fe443ac6a55}

源码：`src/stdlib/streams/transfer-size.el:16` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/streams/transfer-size.el#L16)

返回连续原生 I/O 的首选暂存地址单元数；当已知剩余长度更小时仅返回该前缀。

```el-signature
export fn transferUnits(remaining: Natural): Natural
```

**返回类型**：[`Natural`](../number/integer-types.md#api-463502a3ebd53d95a880)

**参数**：remaining 剩余待传输的地址单元数。

**返回值**：不超过目标首选页大小的传输单元数。

### 示例：按剩余长度计算单次传输单元数

```el
import { transferUnits } from "el:streams/transfer-size.el"
let units = transferUnits(128)
console.stdout.writeLine(units)
```

```text
128
```
