# platform/windows/registry-values.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/platform.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## Windows 注册表逻辑值 {#api-b4faeccd03b3a950e3db}

源码：`src/stdlib/platform/windows/registry-values.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/platform/windows/registry-values.el#L1)

从逻辑位置读取或写入具名/默认注册表值，保留 Windows 原生类型。

## readRegistryValue {#api-817465aa3a723cba8293}

源码：`src/stdlib/platform/windows/registry-values.el:31` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/platform/windows/registry-values.el#L31)

按登记的 hive 和视图读取具名值并保留原生类型。空名称选择默认值。

```el-signature
export fn readRegistryValue(reference, name: Text = ""): WindowsRegistryValue
```

**返回类型**：[`WindowsRegistryValue`](../../../types.md#api-89fe5362b390d048a1a9)

### 示例：按需挂载注册表 provider 并读取 Windows 当前用户控制台的字号值

```el
import { currentFileSystemContext, withFileSystemContext } from "el:filesystem/context.el"
import { withRegistryProvider } from "el:platform/windows/registry-provider.el"
import { readRegistryValue } from "el:platform/windows/registry-values.el"
let fontSize = withFileSystemContext(withRegistryProvider(currentFileSystemContext()), () => readRegistryValue("registry://HKCU/Console", "FontSize"))
```
