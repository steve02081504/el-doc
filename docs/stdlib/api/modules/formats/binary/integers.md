# formats/binary/integers.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/formats.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 二进制整数 {#api-a61438c5f98df244b3f6}

源码：`src/stdlib/formats/binary/integers.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/binary/integers.el#L1)

在协议八位组序列和精确无符号整数之间进行端序转换。

## append_u32le {#api-adf221603112d0b72673}

源码：`src/stdlib/formats/binary/integers.el:31` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/binary/integers.el#L31)

将无符号 32 位整数按小端顺序追加到目标数组。

```el-signature
export fn append_u32le(target: Number[], value: Number)
```

**失败与异常**：值不是范围内的整数时抛出 BinaryError。

### 示例：使用示例

```el
import { append_u32le } from "el:formats/binary/integers.el"
let bytes: Number[] = @[]
append_u32le(bytes, 258)
```

## read_u32le {#api-b2174b551adaf7dc2ee2}

源码：`src/stdlib/formats/binary/integers.el:85` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/binary/integers.el#L85)

从给定偏移读取四个小端八位组，返回无符号整数。

```el-signature
export fn read_u32le(source: Number[], at: Number): Natural
```

**返回类型**：[`Natural`](../../number/integer-types.md#api-8ac361966b3f4b035f56)

**失败与异常**：范围越界或输入包含无效八位组时抛出 BinaryError。

### 示例：使用示例

```el
import { read_u32le } from "el:formats/binary/integers.el"
let value = read_u32le(@[2, 1, 0, 0], 0)
```
