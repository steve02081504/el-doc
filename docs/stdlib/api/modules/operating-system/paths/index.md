# operating-system/paths/index.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/operating-system.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 原生路径操作 {#api-6e634356471b2db68c06}

源码：`src/stdlib/operating-system/paths/index.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/operating-system/paths/index.el#L1)

原生路径操作相关接口。

## current_directory {#api-91aafe868dc802e27c69}

源码：`src/stdlib/operating-system/paths/index.el:21` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/operating-system/paths/index.el#L21)

读取宿主进程的原生工作目录，不经过逻辑文件系统上下文。返回的 Path 可直接用 / 拼接路径。

```el-signature
export fn current_directory(): Path
```

**返回类型**：[`Path`](path.md#api-c0394889c4c86e2384bc)

### 示例：在当前工作目录下拼接文件名

```el
import { current_directory } from "el:operating-system/paths/index.el"
let path = current_directory() / "notes.txt"
console.stdout.writeLine(path.text())
```

## path_info {#api-93ff0a7e22b5f1ba3fa5}

源码：`src/stdlib/operating-system/paths/index.el:41` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/operating-system/paths/index.el#L41)

查询原生路径的类型。缺失返回 nil，其他查询失败抛出 PathError。
POSIX 跟随最后一个符号链接；Windows 使用条目的文件属性。

```el-signature
export fn path_info(path: Path): PathInfo | nil_t
```

**返回类型**：[`PathInfo`](../../../types.md#api-cdbba152d1c8e387a921) | [`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

### 示例：查询当前工作目录是否为目录

```el
import { current_directory, path_info, PathKind } from "el:operating-system/paths/index.el"
let info = path_info(current_directory())
if (info isnot nil_t) console.stdout.writeLine(info.kind == PathKind.Directory)
```

## make_directories {#api-e01bd63582a195d4241c}

源码：`src/stdlib/operating-system/paths/index.el:71` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/operating-system/paths/index.el#L71)

请求创建路径及其父目录并返回原路径；实际操作使用当前平台实现。

```el-signature
@discardable export fn make_directories(path: Path): Path
```

**返回类型**：[`Path`](path.md#api-c0394889c4c86e2384bc)

### 示例：用法

```el
import { Path, make_directories } from "el:operating-system/paths/index.el"
let directory = make_directories(Path("output/reports"))
```
