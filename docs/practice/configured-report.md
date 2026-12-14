# 读取 JSON 配置并发布报告

> 每次生成报告时，标题从 `settings.json` 读取。第一次还没有配置，可以用默认标题。改坏了配置时，已经生成的报告应当留在原处。

!!! abstract "🎯 做完这个项目，你能"
    - 为可选的 JSON 配置设置缺省值，并区分文件缺失、`null` 和无效 JSON
    - 检查配置成员的类型，再用 `publishFileAs` 原子更新一份报告

    <span class="el-chip">⏱ 约 15 分钟</span> <span class="el-chip">前置：[文件与网络](../stdlib/files-network.md)</span>

## 先用默认标题生成报告

准备一个空目录，在里面创建 UTF-8 文本文件 `notes.txt`，写入一行读书记录。先不创建配置文件。

```text
今天读了 12 页。
```

把这段代码保存为同一目录的 `report.el`。如果该目录已有 `report.txt`，请换一个目录做练习。成功发布会替换同名文件。

```el
import { publishFileAs, readFileAs, readOptionalFileAs } from "el:filesystem/"
import { formats, fields, where } from "el:formats/"

fn loadTitle(): Text {
	let settings = formats.JSON.of(fields(@{
		title: where(Text, value => value.count > 0),
	}))
	let config = readOptionalFileAs(settings, "file:./settings.json")
	if (config is nil_t) return "读书记录"
	return config.title
}

let title = loadTitle()
let notes = readFileAs(formats.Text, "file:./notes.txt")
let report = title + "\n\n" + notes
discard(publishFileAs(formats.Text, "file:./report.txt", report))
console.stdout.writeLine("已发布 report.txt")
```

在这个目录打开终端，执行 `el run report.el`。预期终端显示 `已发布 report.txt`，新文件内容如下。

```text
读书记录

今天读了 12 页。
```

!!! note "实现状态"
    示例按当前文件系统与格式接口编写，预期结果尚未经过 EL 编译和运行验证。工具准备见[准备工具与第一个程序](../getting-started.md)。

## 改标题，再故意改坏配置

创建 UTF-8 文件 `settings.json`，写入下列内容，然后运行同一条命令。打开 `report.txt`，第一行应该变成“十二月读书记录”。

```json
{"title": "十二月读书记录"}
```

保留刚生成的报告，把配置内容依次换成下表的输入，每次重新运行。失败时先看诊断，再检查报告第一行。

| `settings.json` 的状态 | 预期行为 |
| --- | --- |
| 文件缺失 | 用“读书记录”发布 |
| 存在，内容是 `null` | 拒绝空根值，保留此前的报告 |
| 存在，但为空文件，或内容是 `{"title":` | JSON 解码失败，保留此前的报告 |
| 存在，内容是 `{}` | 缺少必需的 `title`，保留此前的报告 |
| 存在，内容是 `{"title": 12}` 或 `{"title": ""}` | 报告标题无效，保留此前的报告 |

!!! example "检查读取失败"
    恢复一份有效配置，把 `notes.txt` 临时改名后再运行。读取笔记失败时，程序还没调用发布函数，报告应保留上一次成功生成的内容。

## 为什么只有文件缺失时才使用默认值？

??? question "先猜 · 直接用 `readOptionalFileAs(formats.JSON, ...)` 能通过返回值区分缺失和 `null` 吗？"
    两者都会得到 `nil`。这里传入的 `settings` 要求根值是对象，所以只有文件缺失时才返回 `nil`。文件里的 `null` 会触发字段错误，空文件则会触发语法错误。权限和 I/O 错误会继续传播。

这里的[字段规则](../stdlib/typed-formats.md)要求根值是对象，必须有 `title`，而且它是非空文本。`readOptionalFileAs` 读取到文件后同时检查 JSON 语法和这份规则。`{"title": null}` 提供了错误类型，`{}` 则缺少字段，两种情况都会在发布前失败。

## 完整报告何时替换旧文件？

输入通过检查后，程序才调用 `publishFileAs`。本地文件 provider 在目标旁独占创建暂存文件，写完并确认关闭后才原子替换 `report.txt`。因此暂存写到一半时，读者从目标路径打开的仍是旧报告。发布成功后再打开，就会读到新报告。如果原本没有报告，则在发布成功后才出现这个目标文件。

普通 `writeFileAs` 有直接写入语义，中途写入失败时，目标可能已经部分更新。原子替换约束的是目标路径上新旧内容的可见性。多个进程都发布成功时，最终内容取决于替换次序。参见 [publishFileAs API](../stdlib/api/modules/filesystem/index.md#api-9ade59f34a4d7ffcf8cd)。

## 带走这三样

- 配置文件缺失时可以用默认值，坏配置应按程序定义的规则处理。
- 用一份字段规则同时检查 JSON 和标题。
- 完成输入检查和内容构建后，再原子发布整份输出。

## 下一站 · [测试输入与错误](../stdlib/testing.md)

把有效标题、缺少成员和空字符串拆成独立用例，检查下次改配置规则时哪些行为发生了变化。
