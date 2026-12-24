# filesystem/resource-operations.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/filesystem.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 文件资源操作 {#api-cf6f371e5de11b73ab88}

源码：`src/stdlib/filesystem/resource-operations.el:2` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/filesystem/resource-operations.el#L2)

从逻辑位置打开读取或写入会话，并按作用域管理关闭。

## openFileReader {#api-54678f292e75b3ac0d41}

源码：`src/stdlib/filesystem/resource-operations.el:24` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/filesystem/resource-operations.el#L24)

为逻辑位置打开顺序读取器；需要随机访问时使用 openRandomFileReader。

```el-signature
export fn openFileReader(reference, policy: ReadProtection = ReadProtection.Default): FileReader
```

**返回类型**：[`FileReader`](reader.md#api-3152ff28a38c0533af33)

**参数**：reference 文件或 provider 位置引用。

**参数**：policy 可选的读取保护配置。

**返回值**：打开的 FileReader。

**失败与异常**：位置解析或打开失败时抛出文件系统异常。

### 示例：打开文件读取器

```el
import { openFileReader } from "el:filesystem/low-level.el"
let reader = openFileReader("file:./logo.png")
let bytes = reader.read(8kd)
reader.close()
```

## openRandomFileReader {#api-969cfe8c4798ca16fdb0}

源码：`src/stdlib/filesystem/resource-operations.el:37` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/filesystem/resource-operations.el#L37)

打开支持随机访问的文件读取器。

```el-signature
export fn openRandomFileReader(reference, policy: ReadProtection = ReadProtection.Default): FileReader
```

**返回类型**：[`FileReader`](reader.md#api-3152ff28a38c0533af33)

**参数**：reference 文件或 provider 位置引用。

**参数**：policy 可选的读取保护配置。

**返回值**：可读取并定位的 FileReader。

**失败与异常**：位置解析、打开或随机访问能力不可用时抛出文件系统异常。

### 示例：按需读取文件内容

```el
import { openRandomFileReader } from "el:filesystem/low-level.el"
let reader = openRandomFileReader("file:./archive.bin")
let prefix = reader.readAt(0dit, 8au)
reader.close()
```

## openFileWriter {#api-ee4728fd938f852d917c}

源码：`src/stdlib/filesystem/resource-operations.el:49` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/filesystem/resource-operations.el#L49)

为逻辑位置打开文件写入器。

```el-signature
export fn openFileWriter(reference): FileWriter
```

**返回类型**：[`FileWriter`](../../types.md#api-4abf891ad64ec031618d)

**参数**：reference 目标文件或 provider 位置引用。

**返回值**：打开的 FileWriter。

**失败与异常**：位置解析或写入器创建失败时抛出异常。

### 示例：打开文件写入器

```el
import { openFileWriter } from "el:filesystem/low-level.el"
let writer = openFileWriter("file:./output.bin")
writer.write(@[72, 105])
writer.close()
```

## withFileReaderAsync {#api-67b575c1322a5696b4ca}

源码：`src/stdlib/filesystem/resource-operations.el:67` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/filesystem/resource-operations.el#L67)

在指定活动所有者中打开文件、执行读取回调并关闭会话。提交时绑定逻辑位置，Promise 在关闭收束后发布。

```el-signature
export fn withFileReaderAsync(owner: ActivityOwner, reference, work, randomAccess: Bool = f, policy: ReadProtection = ReadProtection.Default)
```

**参数**：owner 负责取消和等待工作的活动所有者。

**参数**：reference 文件或 provider 位置引用。

**参数**：work 在会话打开期间调用的函数。回调须在返回前收束自己启动的会话操作。

**参数**：randomAccess 是否要求实际的定位读取能力。

**参数**：policy 可选的读取保护配置。

**返回值**：代表回调结果或失败的 Promise。独立拥有的读取缓冲可由回调交付给调用方。

**失败与异常**：位置解析或任务提交失败时同步抛出异常。打开、回调和关闭错误经 Promise 传播。

### 示例：异步读取文件开头

```el
import { withFileReaderAsync } from "el:filesystem/low-level.el"
let owner = ActivityOwner()
try {
    let prefix = withFileReaderAsync(owner, "image.bin", reader => reader.read(8dit)).get()
} finally { owner.cancelAndWait() }
```

## withFileWriterAsync {#api-0fb0dd1dde681cfd67d7}

源码：`src/stdlib/filesystem/resource-operations.el:85` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/filesystem/resource-operations.el#L85)

在指定活动所有者中以创建或截断模式打开文件、执行写入回调并关闭会话。提交时绑定逻辑位置。

```el-signature
export fn withFileWriterAsync(owner: ActivityOwner, reference, work)
```

**参数**：owner 负责取消和等待工作的活动所有者。

**参数**：reference 目标文件或 provider 位置引用。

**参数**：work 在会话打开期间调用的函数。回调须在返回前收束写入和缓冲借用。

**返回值**：在关闭收束后发布回调结果或失败的 Promise。已接受的写入及其回执遵循 FileWriter 合同。

**失败与异常**：位置解析或任务提交失败时同步抛出异常。打开、回调和关闭错误经 Promise 传播。

### 示例：写出两个地址单元并等待文件关闭

```el
import { withFileWriterAsync } from "el:filesystem/low-level.el"
let owner = ActivityOwner()
try {
    let receipt = withFileWriterAsync(owner, "output.bin", writer => writer.write(@[65, 66])).get()
} finally { owner.cancelAndWait() }
```

## readFileBuffer {#api-ea1475720fadec325eb4}

源码：`src/stdlib/filesystem/resource-operations.el:101` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/filesystem/resource-operations.el#L101)

将文件内容读入拥有其底层存储的 FileBuffer，可设置字节上限。

```el-signature
export fn readFileBuffer(reference, maximumSize: FileSize | nil_t = nil): FileBuffer
```

**返回类型**：[`FileBuffer`](../../types.md#api-46bf41868bd77b4bb737)

**参数**：reference 文件或 provider 位置引用。

**参数**：maximumSize 可选最大字节数。

**返回值**：调用方负责关闭的 FileBuffer。

**失败与异常**：读取失败、超出显式上限或 provider 违反上限时抛出异常。

### 示例：读取并释放文件缓冲区

```el
import { readFileBuffer } from "el:filesystem/low-level.el"
let buffer = readFileBuffer("file:./image.bin")
let size = buffer.count
buffer.close()
```
