# memory/storage/octets.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/memory.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 协议八位组存储 {#api-5452a9428d31636fd8f5}

源码：`src/stdlib/memory/storage/octets.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/storage/octets.el#L1)

提供独立于目标寻址单元编码的八位组布局和访问操作。

## octet_load {#api-d1b93be41d7f3c5e73cb}

源码：`src/stdlib/memory/storage/octets.el:83` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/storage/octets.el#L83)

读取协议缓冲区中指定位置的八位组。

```el-signature
export @unsafeCall fn octet_load(base: ptr, index: NativeStorageSize): Natural where
```

**返回类型**：[`Natural`](../../number/integer-types.md#api-463502a3ebd53d95a880) `where`

未解析：`where`

**参数**：base 有效且符合八位组布局的缓冲区首地址。

**参数**：index 从零开始的八位组下标，由调用方保证在范围内。

**返回值**：八位组的整数值，范围为 0 到 255。

**失败与异常**：存储值超出八位组范围。

### 示例：从调用方提供的协议缓冲区读取第二个八位组

```el
import { octet_load } from "el:memory/storage/octets.el"
import { NativeStorageSize } from "el:runtime/native-types.el"
fn readSecondOctet(packet: ptr): Number {
	return unsafe { octet_load(packet, NativeStorageSize(1)) }
}
```
