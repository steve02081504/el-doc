# filesystem/provider.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/filesystem.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 强类型文件系统提供者契约 {#api-9833766571d3e7cec3c0}

源码：`src/stdlib/filesystem/provider.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/filesystem/provider.el#L1)

以显式能力枚举与虚方法基类定义文件系统提供者接口，替代运行期字符串反射。

## FileSystemProvider {#api-e6b0a1ebaeb48d97a4bc}

源码：`src/stdlib/filesystem/provider.el:96` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/filesystem/provider.el#L96)

逻辑文件系统提供者的强类型基类。子类按实际支持的能力覆写对应虚方法与 supports / supportsAt。

```el-signature
export @assign(mode: "shared") class FileSystemProvider
```

### 示例：派生只读文件系统提供者

```el
import { FileSystemProvider } from "el:filesystem/provider.el"
@assign(mode: "shared") class EmptyProvider extends @shared FileSystemProvider {}
let provider = EmptyProvider()
console.stdout.writeLine(provider.resolve("file:./a.txt", nil))
```
