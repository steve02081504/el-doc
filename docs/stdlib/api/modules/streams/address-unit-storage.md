# streams/address-unit-storage.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/streams.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 目标地址单元连续存储 {#api-ed422e5c5560fae72bb1}

源码：`src/stdlib/streams/address-unit-storage.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/streams/address-unit-storage.el#L1)

将 `Buffer`、`BufferSlice` 或校验后的数值数组复制到连续原生 `StorageRegion`。

## addressUnitStorage {#api-817751a18a66a0bef79f}

源码：`src/stdlib/streams/address-unit-storage.el:25` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/streams/address-unit-storage.el#L25)

把目标地址单元序列打包为拥有的连续 `StorageRegion`；可选在末尾保留一个额外地址单元供原生边界使用。

```el-signature
export fn addressUnitStorage(units: Buffer | BufferSlice | Array<element: Number>, reserveExtraUnit: Bool = f): StorageRegion
```

**返回类型**：[`StorageRegion`](../../types.md#api-9a214961b753f9b08612)

**参数**：units 待复制的缓冲区、只读视图或数值数组。

**参数**：reserveExtraUnit 是否在有效载荷后多分配一个地址单元。

**返回值**：拥有连续存储的 `StorageRegion`。

**失败与异常**：元素超出目标地址单元值域或长度超出内存上限时抛出 `RangeError`。

### 示例：将缓冲区打包为连续原生存储区域

```el
import { Buffer } from "el:streams/buffer.el"
import { addressUnitStorage } from "el:streams/address-unit-storage.el"
let buffer = Buffer.fromValues(@[1, 2, 3])
let region = addressUnitStorage(buffer, reserveExtraUnit: t)
region.close()
buffer.close()
```
