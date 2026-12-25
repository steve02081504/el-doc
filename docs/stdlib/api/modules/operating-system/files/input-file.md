# operating-system/files/input-file.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/operating-system.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 原生输入文件 {#api-d3cb08e5d32e21b56c70}

源码：`src/stdlib/operating-system/files/input-file.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/operating-system/files/input-file.el#L1)

提供面向原生文件句柄的输入所有权与关闭管理。

## openInputFile {#api-f37dcf71f71bbe838741}

源码：`src/stdlib/operating-system/files/input-file.el:153` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/operating-system/files/input-file.el#L153)

打开原生文件作为顺序输入流。

```el-signature
export fn openInputFile(path: Path, policy: ReadProtection = .Default): NativeInputFile
```

**返回类型**：[`NativeInputFile`](../../../types.md#api-3d19f8080fdb8d3f4d6f)

**参数**：path 原生文件系统路径。

**参数**：policy 读取保护策略，返回对象的 protection 记录获取和释放结果。

**返回值**：拥有原生句柄的输入文件对象；调用方负责关闭或让其析构清理。

**失败与异常**：路径无效、文件打开失败或保护配置状态不匹配时抛出异常。

### 示例：打开并读取输入文件

```el
import { openInputFile } from "el:operating-system/files/input-file.el"
import { Path } from "el:operating-system/paths/"
let input = openInputFile(Path("data.bin"))
input.close()
```

## openOptionalInputFile {#api-556625ae057063674f8c}

源码：`src/stdlib/operating-system/files/input-file.el:168` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/operating-system/files/input-file.el#L168)

尝试打开原生输入文件；仅在平台报告文件缺失时返回 nil。

```el-signature
export fn openOptionalInputFile(path: Path, policy: ReadProtection = .Default): NativeInputFile | nil_t
```

**返回类型**：[`NativeInputFile`](../../../types.md#api-3d19f8080fdb8d3f4d6f) | [`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

**参数**：path 原生文件系统路径。

**返回值**：已打开的输入文件对象，或目标不存在时的 nil。

**失败与异常**：除文件缺失以外的打开失败时抛出异常。

### 示例：可选读取输入文件

```el
import { openOptionalInputFile } from "el:operating-system/files/input-file.el"
import { Path } from "el:operating-system/paths/"
let input = openOptionalInputFile(Path("optional.bin"))
```
