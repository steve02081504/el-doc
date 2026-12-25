# platform/windows/registry-provider.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/platform.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## Windows 注册表文件系统提供者 {#api-b19686782f85eb3524c2}

源码：`src/stdlib/platform/windows/registry-provider.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/platform/windows/registry-provider.el#L1)

将 Windows 注册表键与值映射为 `registry:` 协议的逻辑文件系统提供者。

## withRegistryProvider {#api-854b008ec686f12495ca}

源码：`src/stdlib/platform/windows/registry-provider.el:184` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/platform/windows/registry-provider.el#L184)

返回注册了 `registry:` 协议提供者的新 `FileSystemContext`。

```el-signature
export fn withRegistryProvider(context: FileSystemContext): FileSystemContext
```

**返回类型**：[`FileSystemContext`](../../../types.md#api-c9a84e452371f1003179)

**参数**：context 基础逻辑文件系统上下文。

**返回值**：带有 Windows 注册表提供者的 `FileSystemContext`。

### 示例：为当前文件系统上下文启用注册表提供者

```el
import { currentFileSystemContext, withFileSystemContext } from "el:filesystem/context.el"
import { withRegistryProvider } from "el:platform/windows/registry-provider.el"
let context = withRegistryProvider(currentFileSystemContext())
withFileSystemContext(context, () => nil)
```
