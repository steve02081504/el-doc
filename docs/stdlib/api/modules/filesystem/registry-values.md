# filesystem/registry-values.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/filesystem.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## Windows 注册表逻辑值 {#api-7d4d2fc22a1eb0dce0a8}

源码：`src/stdlib/filesystem/registry-values.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/filesystem/registry-values.el#L1)

从逻辑位置读取具名或默认注册表值，保留 Windows 原生类型。

## readRegistryValue {#api-895b1c1a84ef13c641bb}

源码：`src/stdlib/filesystem/registry-values.el:16` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/filesystem/registry-values.el#L16)

按登记的 hive 和视图读取具名值并保留原生类型。空名称选择默认值。

```el-signature
export fn readRegistryValue(reference, name: Text = ""): WindowsRegistryValue
```

**返回类型**：[`WindowsRegistryValue`](../../types.md#api-4581168df6106029e8a7)

### 示例：读取 Windows 当前用户控制台的字号值

```el
import { readRegistryValue } from "el:filesystem/registry-values.el"
let fontSize = readRegistryValue("registry://HKCU/Console", "FontSize")
```
