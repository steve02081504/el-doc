# 工具链

本页按命令、参数、配置和诊断组织。实际发行支持的选项以 `el --help` 为准；语言合同见[工具链规范](https://github.com/steve02081504/el/blob/master/docs/spec/11-build-and-toolchain.md)，实现与验收的区别见[规范与实现边界](appendix/implementation-status.md)。

## 先查这张表：五条命令，各管一件事

| 我想…… | 敲这条 | 会运行程序吗 |
| --- | --- | --- |
| 改完立刻看结果 | `el run src/main.el` | 是 |
| 做一个能交给别人的文件 | `el build src/main.el -o build/app` | 否 |
| 试一个表达式 | `el repl` | 是 |
| 跑项目里写好的测试 | `el test` | 是 |
| 检查格式与可简化写法 | `el format --check src` | 否 |

`el --help` 显示当前发行支持的子命令；`el` 不带参数打印同一份摘要。未知子命令是用法错误，不猜前缀。

## `el` 和 `elc` 不是两套工具链

`el` 自带编译器源码，`el run` 和 `el build` 不依赖 `elc` 可执行文件。`elc` 只是同一编译器的单独入口，外部构建脚本、自举或排查编译链时才直接调用它。

- 同一发行、同一编译链：`elc` 的源码入口直接调用 compiler 命令模块的参数解析与编译实现，和 `el compiler` 是同一个入口，参数集与产物一致。
- `EL_ELC` 与 `el test --compiler PATH` 指定测试使用的工作编译器，默认是 `el` 自身；它们是测试选项，不是编译前提。

## 运行：`el run` 编译完立刻执行

`el run ENTRY` 编译显式入口并立即运行，临时产物在程序退出后删除：

```sh
el run src/main.el
```

入口必须是文件路径，`.el` 与 `.els` 都接受。==`el run` 要求显式入口==。要从项目配置读取默认入口，用 `el build`。

程序参数写在入口之后，原样传递：

```sh
el run src/main.el --verbose input.txt
```

`el` 自己的选项只有 `--debug`、`--release` 和 `--help`，且要放在入口之前；入口之后的 `--release` 归程序。程序的退出码就是 `el run` 的退出码。

!!! warning "常见坑：`--release` 写在了入口后面"
    现象：`el run src/main.el --release` 不报错，程序却收到了一个 `--release` 参数。`el` 只认入口之前的选项，入口之后的内容全部原样交给程序。

## 构建：`el build` 只产出文件，不运行

`el build` 编译入口。成功时把产物路径写到标准输出。指定文件或使用最近项目的 `entry`：

```sh
el build src/main.el -o build/app
el build
```

`-o` 与 `--output` 是同一个选项；输出不能等于入口文件，也不能是目录。命令行指定的相对路径以当前工作目录为基准。省略 `-o` 时先读取 `build.output`，相对路径以项目根为基准。两者均省略时，当前工作目录下的产物沿用入口的文件名，并使用目标与产物类型决定的后缀。显式输出名原样使用。`el build` 最多接受一个入口，失败返回非零并保留同路径旧产物。

### 默认 debug，`--release` 只关掉运行期检查

默认是 debug，保留索引检查、范围检查、内部状态断言与更完整的诊断；`--debug` 与 `--release` 互斥，`run` 的选项也放在入口之前：

```sh
el build src/main.el --release -o build/app
el run --release src/main.el
```

两种模式共用一条优化流水线，release 只省去标准库中防止违反调用前提的运行期安全检查，类型、借用、所有权、生命周期检查与接口承诺的失败仍在。

## 跨平台：用 `el build --target` 选择目标

`el run` 按宿主目标编译并运行。`el build` 的 `--target` 和 `--artifact` 优先于项目配置。省略两层设置时生成宿主可执行文件。输出扩展名不参与目标选择。

```sh
el build src/main.el --target linux-x64 -o build/app
el build src/main.el --artifact eir -o build/app.eir
```

`--artifact` 接受 `executable`、`shared-library`、`eir` 和 `llvm-ir`。原生目标与跨链接所需的驱动、SDK 见[原生目标矩阵](https://github.com/steve02081504/el/blob/master/docs/implementation/compiler/hosted-targets.md)。`wasm32-browser` 使用受限入口，见[网页构建](stdlib/gui.md#browser-target)。

### 模块来源也能按目标选

```el
import /.*/ as backend from @{
	windows-x64: "./backend/win.el";
	linux-x64: "./backend/linux.el"
}
```

平台映射没命中当前目标时是编译错误，并会列出已有键。

## 项目配置：用 `package.eol` 设置入口、构建和导入

项目文件名固定为 `package.eol`（文本）或 `package.eod`（进制原生数据），同一目录里两者都有时按歧义报错。

```eol
@{
	entry: "src/main.el",
	imports: {
		"app/": ["./src/"],
		"vendor/": ["https://cdn-a.example.test/el/", "https://cdn-b.example.test/el/"]
	},
	build: {
		output: "build/app",
		artifact: "executable"
	}
}
```

- `entry` 是 `el build` 省略入口时使用的文件路径，相对项目根解析。
- `imports` 将一个说明符或前缀映射到非空来源数组。相对路径以项目配置所在目录为基准。前缀映射会将余下的路径拼到每个候选目录，候选按[镜像来源](reference/language/modules.md#mirror-sources)规则获取。
- `build` 可设置 `output`、`target` 和 `artifact`。需要嵌入命令描述、校验进程实参时可用 `commandDescription` 和 `commandEntry`，对应 `--command-description` 和 `--command-entry`。
- `docs` 为 `el docs` 配置内容，例如文档根 `root` 和 Markdown 页面 `pages`。
- `el test` 通过同一份项目文件定位根目录，并按约定发现测试，见[测试](stdlib/testing.md)。项目读取器会拒绝未知字段。
- 内部格式不加版本号，也不读旧格式；项目文件是数据，不是 EL 源码。

`el test` 等命令从当前目录向上查找最近的 `package.eol`/`package.eod` 确定项目根；找不到时明确报错，不猜入口文件名。

## 测试与格式化：默认只做增量与检查

`el test` 默认增量执行：复用缓存前先通过规约门禁与源码硬审计，再按完整输入内容、工具与声明级依赖身份重跑受影响的文件与用例，复用的成功结果会明确标记；`--full` 强制全量。格式化器默认只检查，不写回；不给路径时检查当前目录，目录按字典序递归收集 `.el`，跳过 `build` 和以 `.` 开头的目录：

```sh
el format --check src
el format --write src
```

- 格式规则还包括缩进只能用制表符、模块源文件不超过 1500 行、目录命名与冗余判断——这些只报告，不都由 `--write` 自动改。
- `--write` 应用支持自动修复的规则。例如，规范要求将单项相等谓词 `items.any(item => item == target)` 改为 `items.has(target)`。改写后搜索值按普通实参规则求值一次，空数组也会求值。`--full` 关闭按上次结果跳过的优化，`--state PATH` 换一份状态文件。
- 格式化器复用编译器语义分析，对规范归给 `elf` 的确定违规（例如对 `const` 槽位重赋）报错；`elc` 不保证为这些违规报错。
- 退出码：`--check` 无待处理内容为 0，有待处理或规则违规为 1，用法/路径错误或无法安全扫描为 2。

## 缓存与清理：删缓存只丢复用，删编译器才危险

编译缓存默认开启。`el run`/`el build` 使用发行根目录下的 `.el/local/compiler/cache`；直接调用编译器入口（`el compiler`、`elc`）时默认落在当前目录下的同名路径。`ELC_CACHE_DIR` 可统一指到别处。缓存按内容寻址，删除只损失复用机会，不影响源码正确性。

```sh
ELC_CACHE=0 el run src/main.el                   # 本次运行禁用缓存读写
ELC_CACHE_DIR=/tmp/el-cache el run src/main.el   # 换缓存目录
```

清理发行目录里可重建的内容：

```sh
el clean --repo . --dry-run
el clean --repo .
```

当前发行要求显式 `--repo ROOT`（含 `build/`、`bin/`、`.el/` 的发行根或开发检出根）。默认清 `build/` 下可重建的产物，并让过期缓存载荷（默认 90 天）失效，保留工作编译器与未过期缓存这两项最贵的东西。`--all` 才会连缓存、`build/elc/` 与 `bin/` 一起收；`--keep-cache`/`--keep-compiler` 与 `--all` 同用是用法错误。`--max-age-days N` 改缓存期限，`0` 表示不看年龄；删除失败返回非零。

## 诊断与退出码：诊断进 stderr，stdout 留给程序

诊断写到 stderr，程序自己的 stdout 不被污染。默认退出码：

| 码 | 含义 |
| --- | --- |
| 0 | 成功 |
| 1 | 编译失败、运行失败、测试失败 |
| 2 | 用法错误或配置错误 |
| 3 | 工具内部错误 |

工具专属退出码不会被默认值覆盖。编译器入口（`el compiler`、`elc`）支持 `--diagnostics=json`，输出带 code、severity、message、source、span、notes 的结构化诊断；文本诊断给出文件、起始行列、期望元素与实际 token。

!!! note "实现状态：独立启动的终端宿主"
    按现行规范，Windows 上的独立交互启动可由 Runtime 的 `eterm` 接管，例如双击 CLI 程序时打开终端窗口。这是 Runtime 启用和会话交接的设计合同。已有终端时复用该终端，管道和文件重定向沿用原有输出目标。

## 其余子命令：不常用，但都要认识

| 命令 | 作用 |
| --- | --- |
| `el verify-laws --against <ref>` | 相对指定 git 引用或 `laws.lock.eod` 校验规约与法则门禁 |
| `el clean --repo ROOT` | 清理该根目录下可重建的产物与缓存 |
| `el compiler ...` | 直接调用编译器（参数同 `elc`） |
| `el shell` / `esh` | 打开交互式 shell，或执行指定命令或 `.esh` 脚本 |
| `el watch [ENTRY]` | 使用构建配置监视输入并重新构建，用 Ctrl+C 停止 |
| `el docs --dump eol -o wiki.eol` | 导出项目的 Wiki 内容对象 |
| `el eir ...` | 编译内部 ABI EIR 或处理执行 profile；见 [EIR 参考](reference/language/eir.md) |
| `el debug ...` | 检查并执行带预算的 ABI EIR，预算选项见 `el debug --help` |
| `el exec ...` | 启动外部程序 |
| `el publish SOURCE TARGET` | 发布已完成的候选文件 |

`el debug` 是否运行程序视输入而定；`el shell`/`esh` 会执行脚本，`el exec` 启动外部程序，其余不运行程序。`el shell` 与 `esh` 加载同一个 shell 前端。省略入口时进入交互式提示符，也可指定命令或脚本并传入参数。脚本语法见 [EL Shell](language/shell.md)。

扩展名约定：`.el` 源码模块，`.els` 可执行脚本，`.eol`/`.eod` 对象图的文本／进制原生形式（项目配置同名），`.eir` 低层 EIR 源码，`.edb` 数据库文件，`*.test.el` 测试源码。工具源码随发行提供，调用子命令时才编译加载，不预编成另一组对外工具；独立最小校验核 `el-kernel` 供法则与证明核验复用。

## 出问题时

| 你看到的 | 原因 | 怎么改 |
| --- | --- | --- |
| `el: command not found` | 发行目录没进 `PATH`，或终端是加 `PATH` 之前的进程 | 重开终端 |
| 找不到项目 | `el test` 等命令从当前目录向上找 `package.eol`/`package.eod` | 补项目文件，或在构建命令上显式给出入口文件。`el run` 始终要求路径 |
| 缺少编译服务 | `el run`/`el build` 需要 `src/` 与 `lib/compiler-service.eir` | 重新解压完整发行，或用 `EL_COMPILER_SERVICE` 指向现成映像；只复制 `el` 一个文件不能编译 |
| 改了源码但行为没变 | 缓存没失效，或导入了别的同名模块 | 先 `ELC_CACHE=0` 重跑，再检查导入来源 |

## 相关指南

- [第一个程序](getting-started.md)：准备工具并运行源码。
- [命令行工具](practice/cli-tool.md)：组织可交付项目。
- [测试](stdlib/testing.md)：项目配置与断言。
