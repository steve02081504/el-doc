# operating-system/paths/index.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/operating-system.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 原生路径操作 {#api-6e634356471b2db68c06}

源码：`src/stdlib/operating-system/paths/index.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/operating-system/paths/index.el#L1)

原生路径操作相关接口。

## nativeCurrentDirectory {#api-df21ded6cfd36f33793c}

源码：`src/stdlib/operating-system/paths/index.el:20` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/operating-system/paths/index.el#L20)

读取宿主进程的原生工作目录，不经过逻辑文件系统上下文。返回的 Path 可直接用 / 拼接路径；读取失败时抛出 PathError。

```el-signature
export fn nativeCurrentDirectory(): Path
```

**返回类型**：[`Path`](path.md#api-c0394889c4c86e2384bc)

### 示例：在当前工作目录下拼接文件名

```el
import { nativeCurrentDirectory } from "el:operating-system/paths/index.el"
let path = nativeCurrentDirectory() / "notes.txt"
console.stdout.writeLine(path.text())
```

## pathInfo {#api-cd4a9868418bf2e63513}

源码：`src/stdlib/operating-system/paths/index.el:37` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/operating-system/paths/index.el#L37)

查询原生路径的类型。缺失返回 nil，其他查询失败抛出 PathError。
POSIX 跟随最后一个符号链接；Windows 使用条目的文件属性。

```el-signature
export fn pathInfo(path: Path): PathInfo | nil_t
```

**返回类型**：`PathInfo` | [`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

未解析：`PathInfo`

### 示例：查询当前工作目录是否为目录

```el
import { nativeCurrentDirectory, pathInfo, PathKind } from "el:operating-system/paths/index.el"
let info = pathInfo(nativeCurrentDirectory())
if (info isnot nil_t) console.stdout.writeLine(info.kind == PathKind.Directory)
```

## makeNativeDirectories {#api-20583b3e6d3a4547c8ea}

源码：`src/stdlib/operating-system/paths/index.el:54` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/operating-system/paths/index.el#L54)

递归创建路径及其父目录并返回原路径；任何一级创建失败时抛出 PathError。
按词法遍历父级，不折叠 symlink/..，也绝不尝试创建 drive/share 根。

```el-signature
@discardable export fn makeNativeDirectories(path: Path): Path
```

**返回类型**：[`Path`](path.md#api-c0394889c4c86e2384bc)

### 示例：用法

```el
import { Path, makeNativeDirectories } from "el:operating-system/paths/index.el"
let directory = makeNativeDirectories(Path("output/reports"))
```
