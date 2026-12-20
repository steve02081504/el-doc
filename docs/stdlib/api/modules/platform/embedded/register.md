# platform/embedded/register.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/platform.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 嵌入式寄存器访问 {#api-454f1cf80dbcf8cc1850}

源码：`src/stdlib/platform/embedded/register.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/platform/embedded/register.el#L1)

按位宽和访问效果为设备端口提供受检的寄存器类型。

## U8 {#api-86e8d3e236ed444e4ebc}

源码：`src/stdlib/platform/embedded/register.el:14` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/platform/embedded/register.el#L14)

取值范围为 0 到 255 的无符号整数类型；越界运算报错。

```el-signature
export let U8: type = Natural where { it <= 255 }
```

**类型**：[`type`](../../../../../reference/language/types.md)

### 示例：声明一个字节值

```el
let byte: U8 = 255
```

## U32 {#api-7426cc317fee3bd30c57}

源码：`src/stdlib/platform/embedded/register.el:22` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/platform/embedded/register.el#L22)

取值范围为 0 到 4294967295 的无符号整数类型；越界运算报错。

```el-signature
export let U32: type = Natural where { it <= 4294967295 }
```

**类型**：[`type`](../../../../../reference/language/types.md)

### 示例：声明一个 32 位无符号值

```el
let word: U32 = 4294967295
```
