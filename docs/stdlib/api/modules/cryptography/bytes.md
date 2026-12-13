# cryptography/bytes.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/cryptography.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 密码学字节操作 {#api-140bf57c5b24fa46050e}

源码：`src/stdlib/cryptography/bytes.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/cryptography/bytes.el#L1)

提供按等长内容累积差异的比较和尽力覆写。

## constant_time_equal {#api-8d93c2aef9939ebe4a96}

源码：`src/stdlib/cryptography/bytes.el:21` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/cryptography/bytes.el#L21)

比较字节数组；长度不同立即返回，等长内容累积差异。

```el-signature
export fn constant_time_equal(left: Number[], right: Number[]): Bool
```

**返回类型**：[`Bool`](../language/values.md#api-3f0af31783849ef30c6e)

**注意**：等长比较具有常数时间意图，尚非侧信道实测证明。

### 示例：使用示例

```el
import { constant_time_equal } from "el:cryptography/bytes.el"
let equal = constant_time_equal(@[1, 2], @[1, 2])
```

## zeroize_bytes {#api-0affb2db7e102aabf8fa}

源码：`src/stdlib/cryptography/bytes.el:42` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/cryptography/bytes.el#L42)

将给定数组的元素覆写成零。仅尽力而为，不保证清理副本、寄存器或分配器保留的存储。

```el-signature
export fn zeroize_bytes(target: Number[])
```

### 示例：覆写两个已经用完的缓冲元素

```el
import { zeroize_bytes } from "el:cryptography/bytes.el"
let buffer: Number[] = @[25, 46]
zeroize_bytes(buffer)
console.stdout.writeLine(buffer[0])
```
