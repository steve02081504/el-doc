# Path 与 Location

> 两次都读 `notes.txt`，为什么一次读到启动目录里的文件，另一次读到别处的文件？

!!! abstract "🎯 读完这页，你能"
    - 用同一个 `readFileAs` 分别读取原生路径和逻辑位置
    - 判断相对文件名会以哪个目录为起点
    - 判断一个 `Location` 能否交给只接收 `Path` 的接口

    <span class="el-chip">⏱ 约 8 分钟</span> <span class="el-chip">前置：[第一个程序](../getting-started.md)</span>

## 用同一个函数读两份同名文件

在一个练习目录里创建两份 UTF-8 文本。`notes.txt` 写「启动目录」，`other/notes.txt` 写「另一个目录」。把下面的完整程序保存为 `compare.el`，放在第一份 `notes.txt` 旁边。

??? question "先猜：把文件名都写成 notes.txt，两次会读到同一份文件吗？"
    这段程序会读到两份文件。`Path("notes.txt")` 交给操作系统，以进程的工作目录为起点。`resolveFrom` 先选定逻辑基准目录 `other`，再在其中解析同名文件。

```el
import { Path } from "el:operating-system/paths/path.el"
import { resolveFrom } from "el:filesystem/paths.el"

let localNotes = Path("notes.txt")
let otherNotes = resolveFrom("file:./other/", "notes.txt")

console.stdout.writeLine("Path → ", readFileAs(formats.Text, localNotes).trimEndChars("\r\n"))
console.stdout.writeLine("Location → ", readFileAs(formats.Text, otherNotes).trimEndChars("\r\n"))
```

在练习目录打开终端，执行 `el run compare.el`。预期输出如下。

```text
Path → 启动目录
Location → 另一个目录
```

这里的 `readFileAs` 来自默认环境。支持原生文件操作的宿主提供两套同名重载，编译器根据第二个实参的类型选择。两次调用都用 `formats.Text` 按 UTF-8 解码。

!!! example "把两次读取指向同一份文件"
    把 `resolveFrom` 的第一个实参改成 `"file:./"`，再从练习目录执行一次。两行应都显示「启动目录」。

!!! note "实现状态"
    默认环境的原生重载来自当前标准库源码，需要配套工具链。上面的输出用于核对行为，本页完整示例尚未通过 EL 编译和运行验收。

## 相对路径有两个可能的起点

| 传给文件 API 的值 | 由谁解释 | 相对名字从哪里开始 |
| --- | --- | --- |
| `Path("notes.txt")` | 宿主的原生文件层 | 进程工作目录 |
| `"notes.txt"` 或 `FileReference("notes.txt")` | 逻辑文件系统 | 调用时的逻辑工作目录 |
| `el:filesystem/paths.el` 中的 `resolvePath("notes.txt")` 得到的 `Location` | 解析时选中的 provider | 已经绑定目标，之后使用它时无需再选基准目录 |

provider 是处理一类位置的组件。比如 `file:` provider 访问本机文件，`https:` provider 读取网络资源。`Location` 保存解析后的标识和 provider 登记身份。因此 `changeDirectory("other")` 会改变当前逻辑工作目录，后续直接传入的 `"notes.txt"` 会按新目录解析。之前保存的 `Location` 仍指向原位置，`Path("notes.txt")` 仍以进程工作目录为基准。

??? note "已经解析的位置仍需有效的 provider"
    文件函数使用一个现成的 `Location` 时，会校验当前逻辑上下文是否还包含原来的 provider 登记。切换到一个使用另一份登记的上下文后，即使两份登记都叫 `file`，原位置也可能被拒绝。

## 什么时候要把 Location 转成 Path？

只有下一步明确需要原生路径时才转换，例如某个宿主接口要接收一个本机文件名。先用 `location.supports("native-path")` 查询，支持时用 `location.nativePath()` 取得 `Path`。普通本地文件位置可映射。HTTPS 位置没有原生路径，直接转换会报错。如果宿主接口需要的是本机文件，需明确把内容保存到本机，再传那个文件的 `Path`。

用默认的 `readFileAs`、`writeFileAs` 或 `openFileReader` 时，直接传已有的值即可。`copyFile` 和 `replaceFile` 有两个文件参数，原生重载要求两端都是 `Path`。用逻辑重载时，两端都用逻辑引用。

## 带走这三样

- 只接本机路径的接口用 `Path`。允许调用者指定本机文件或网络资源时，用逻辑引用。
- 需要把解析结果留到稍后使用时，保存 `Location`。需要到调用时再按逻辑目录解释时，保存文本或 `FileReference`。
- 通过 `native-path` 能力检查判断位置能否映射到本机。访问、写入和列目录各自有独立的能力要求。

## 下一站

文件找到了，读文本、字节还是 JSON？接着看[文件与网络](files-network.md)。
