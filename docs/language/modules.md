# 模块与包

> 一个只做两件事的 `main.els`：导入 `a.el`，打印一句话。可 `a.el` 又导入了 `b.el`——程序到底从哪一行开始跑？

!!! abstract "🎯 读完这页，你能"
    - 选择按名称导入或只执行初始化，并预测输出顺序
    - 用 `export` 和 `package.eol` 把脚本拆成几个模块，并指定构建入口
    - 判断目录、`index.el`、`.el` 与 `.els` 在导入时分别意味着什么

    <span class="el-chip">⏱ 约 12 分钟</span> <span class="el-chip">前置：[函数与闭包](functions.md)</span>

## 模块就是一个文件

模块顶层可以写声明和普通语句：`let`、`const`、`fn`、`class`、`interface`、`import`、`export`。==只有标了 `export` 的声明能被别的模块看到==，没标的都是模块私有。

```el
// math.el
export fn double(value: Number) { return value * 2 }

fn helper(value: Number) { return value + 1 }   // 私有，外部看不到

export let version = 1
```

同一个模块来源在一次进程里只初始化一次，重复导入共享同一份模块状态（语言规范第 8 章）。这条规则让模块顶层成为放常量、配置表和一次性初始化的地方，而不是每次导入都执行一遍的脚本。

!!! example "动手 30 秒"
    在同一目录新建 `main.els`，写下下面两行，运行 `el run main.els`，预期看到 `1`。再删掉 `math.el` 中 `version` 前的 `export`。第二行仍然要读这个名字，编译器就会报告找不到导出。

    ```el
    import { version } from "file:./math.el"
    console.stdout.writeLine(version)
    ```

## 选名字，还是只运行初始化？

如果要调用另一个文件里的函数，选它导出的名字。如果只想让它执行顶层代码，直接写文件来源。

| 写法 | 绑定什么 | 典型用途 |
| --- | --- | --- |
| `import "file:./register.el"` | 不引入名字 | 运行注册代码 |
| `import { a, b as c } from "..."` | 具名导入，`as` 在本模块换名 | 明确知道要哪几个名字 |
| `import /模式/ from "..."` | 名字匹配模式的全部导出，绑定名就是导出名 | 按前缀取一组名字 |
| `import /模式/ as m from "..."` | 编译期命名空间，用 `m.名字` 访问 | 保留来源、避免同名冲突 |

```el
// 1. 具名导入，writeFileAs 在本模块叫 write
import { readFileAs, writeFileAs as write } from "el:filesystem/"

// 2. 正则导入：把名字匹配 /^parse/ 的导出全部绑定到当前作用域
import /^parse/ from "file:./formats.el"

// 3. 正则导入加命名空间：只在 text 上按这次选中的集合解析
import /.*/ as text from "file:./text.el"
```

模式是写在两个斜杠之间的正则字面量，只在 `import` 或 `export` 之后的名字位置成立；其它位置的 `/` 仍然是除号。名字没被任何一条 import 选中的导出，在模块外不可见。命名空间是编译期的，不是运行期对象：`text.count` 这类访问在编译期解析到具体导出，`m` 本身不能保存、传递或比较。

导入的名字只读。`math.el` 可以更新自己的 `version`，导入方下次读取就能看到新值。直接在导入方写 `version = 2` 会报错。

## `export` 可以加在任意顶层声明前

```el
export fn run() { console.stdout.writeLine("running") }

export let limit = 10

@assign(mode: "shared") export class Box { let value: Number = 0 }

export interface Named { fn name(): Text }
```

还可以把别处的导出转发出去。下面的模块自己也能用 `parse` 和 `render`。原名 `format` 改为 `render` 后，本地和下游都用新名字。

```el
export { parse, format as render } from "file:./text.el"
export /.*/ from "file:./internal.el"
```

同名函数经多条路径到达时会合并成一个重载族；其它同名但不同声明的冲突在编译期报错，用 `as` 显式改名是解决冲突的标准手段。

## 预导入（prelude）：不用写 import 的默认名字

每个模块默认导入标准库的 prelude，不需要逐个写 `import`。当前源码的默认入口是 `src/stdlib/index.el`，可见基础值 `t`、`f`、`nil`，文本与集合类型、`console`，以及 `typeof`、`assert`、`formats`、`spawn`、`parseAs`、`readFileAs` 等名字。这是当前聚合入口的导出情况，不是语言永久保证的默认名字清单；规范 SRC-18 要求默认集合限于基础能力及其实际依赖，大型便利入口应显式导入。模块需要某个具体 API 时，写出显式导入可以明确依赖，接口以[标准库参考](../stdlib/api/index.md)与真实源码为准。

prelude 是普通模块，显式导入和本模块自己的声明优先，可以遮盖同名 prelude 绑定；未被遮盖的 prelude 名字同样是只读导入绑定。要关掉当前模块的默认导入，写模块属性 `@module(prelude: f)`；关掉之后 `t`、`f`、`nil` 和常用类型都需要显式导入或自行定义，否则在用到的地方报编译错误。

??? note "可选 · 深入：关掉 prelude 的两种层级"
    `@runtime(prelude: f)` 是程序级关闭，它只能出现在编译根模块上，并作为硬上限：被它关掉的项没有任何模块能再打开。`@module(prelude: f)` 只影响当前模块。两者都写在模块属性位置，不是普通语句。

## 来源写法：导入的内容从哪里来

```el
import /.*/ from "file:./util.el"                 // 相对：以引用它的模块文件为基准
import /.*/ from "https://example.com/lib.el"     // HTTPS 来源
import /.*/ from "el:filesystem/"                 // 标准库来源
```

若用到 HTTPS 来源的导出，编译器会在构建期取得并编译源码。FTP 与 EL 网络的 `evil:` 位置也可以作为来源，所需 provider 由工具环境提供。程序需要在执行中再决定加载哪个 EL 模块时，使用标准库函数 `import(source)`。获取时机和当前实现见[网络导入](../reference/language/modules.md#network-imports)。

`file:` 相对路径以引用它的模块文件所在目录解析，不受进程工作目录影响。`el:` 是标准库前缀，背后是一张统一的来源映射表（项目配置的 `imports` 可以覆盖它），并不给标准库任何类型或初始化特权。

`file:` 来源指向一个目录时，等价于该目录下的 `index.el`：`import /.*/ from "file:./physics"` 与 `import /.*/ from "file:./physics/index.el"` 是同一个模块。目录里没有 `index.el` 时报读不到并给出它找的路径。

按平台选择不同来源时，把映射直接写在说明符位置，键是 `os-arch` 或目标三元组：

```el
import /.*/ as backend from @{ windows-x64: "file:./backend-win.el"; linux-x64: "file:./backend-linux.el" }
```

未命中任何键会在编译期报错并列出映射里已有的键，不会静默挑一项。

同一个文件发布在多个镜像时，用 `from @["https://cdn-a.example.test/util.el", "https://cdn-b.example.test/util.el"]` 把来源列在同一条导入上。通常优先尝试数组前面的地址，也可以并行请求后选先成功的。镜像提供相同内容，程序才能在换镜像时得到同一模块。见[多个来源提供同一文件](../reference/language/modules.md#mirror-sources)。

## 动手看初始化顺序

在空目录里保存以下两个文件。在这个目录运行 `el run main.els`。

```el
// tools.el
console.stdout.writeLine("工具就绪")
export fn double(value: Number) { return value * 2 }
```

```el
// main.els
console.stdout.writeLine("开始")
import { double } from "file:./tools.el"
console.stdout.writeLine(double(3))
```

预期输出如下。

```text
开始
工具就绪
6
```

??? question "先猜 · 把最后一行改成 `console.stdout.writeLine(6)`，还会看到「工具就绪」吗？"
    不会。程序已经用不到 `double`，只列出名字不会激活 `tools.el`。如果仍要看到「工具就绪」，把中间一行改成 `import "file:./tools.el"`。这条语句只要求初始化，不引入 `double`。

把最后一行恢复成 `console.stdout.writeLine(double(3))`，再把导入改成 `import /.*/ from "file:./tools.el"`。输出仍是三行。全匹配允许从全部公开名里查找，实际用到哪个名字仍由编译器判断。

编译时只要调用解析到了导入的函数，依赖就成立，即使调用位于本次没有执行的运行期分支里。要把某个值的计算推迟到第一次读取，可以写 `lazy const result = double(3)`。详见[按需导入与惰性绑定](../reference/language/modules.md#lazy-imports)。

## 模块没有 `main`：顶层代码就是入口

模块没有 `main` 函数。导入一个模块时，它的顶层语句按源码顺序逐条执行；执行到已激活的 `import` 时先递归初始化目标模块，目标完成后才回到当前位置继续（语言规范第 8 章）。入口模块也一样。

```el
// main.els
import { greeting } from "file:./a.el"

console.stdout.writeLine(greeting())
```

导入 `a.el` 时先执行它的顶层语句；`a.el` 里的 import 又先执行 `b.el`，如此深度优先，回到 `main.els` 后才轮到那行 `writeLine`。`el run` 要求显式指定入口；`el build` 未指定入口时使用项目配置的 `entry`；顶层结束后进程还会等待已经启动的异步活动自然结束。

??? question "先猜：`a.el` 和 `b.el` 互相导入时，还能读对方顶层声明的 `let` 吗？"
    能否读取取决于目标绑定是否已初始化。函数可以提前登记，但如果在顶层调用函数，函数间接读取尚未初始化的 `let` 也会失败。可以把跨模块读写放入函数，并在双方初始化完毕之后再调用。

## `package.eol`：项目配置

项目根用一个配置文件描述入口、构建选项和来源映射，文件名固定为 `package.eol`，二进制形式是 `package.eod`。两者同时出现在同一目录会按歧义报错。

```eol
@{
	entry: "src/main.els",
	imports: { "app/": ["./src/"] }
}
```

这里用 `entry` 指定入口，用 `imports` 给项目内的模块分配前缀，项目配置还支持 `build` 和 `docs`；测试发现由测试命令及其选项控制。例中的相对路径以项目根为基准。`el build`、`el test` 和默认调用的 `el docs` 从当前目录向上找项目文件。`el run` 编译显式入口时，从入口文件所在目录向上查找项目配置。

`.el` 是普通源码模块，后缀在 import 里必须显式写出来。`.els` 是执行入口使用的同一 EL 语言，执行命令同样接受它；import 的文件仍然只认 `.el`，目录仍然展开 `index.el`。两种入口共享 EL 的顶层语义。运行 `.els` 时，`el run` 还会按脚本的命令头校验实参。

## 目录怎么摆：一个入口，若干模块

```text
my-app/
	package.eol
	src/main.els
	src/math.el
	src/text/index.el
	src/text/format.el
	tests/math.test.el
```

几条经验：一个目录对外只通过 `index.el` 暴露入口；目录里不要让超过三个 `.el` 文件共享同一个首词或末词（格式化器会把这种情况报出来，建议改成子目录）；跨模块只通过 `export` 交流，不要靠导入顺序碰运气。

## 完整例子：两个模块相互导入

`a.el` 和 `b.el` 各导出自己的名称与一句问候。两边的问候函数都会读取另一边的名称，入口等导入完成后再调用。把下面三段分别保存到同一目录。

```el
// b.el
import { leftName } from "file:./a.el"

export let rightName = "乙"

export fn rightGreeting() {
	return rightName + " 看见 " + leftName
}
```

```el
// a.el
import { rightName } from "file:./b.el"

export let leftName = "甲"

export fn leftGreeting() {
	return leftName + " 看见 " + rightName
}
```

```el
// main.els
import { leftGreeting } from "file:./a.el"
import { rightGreeting } from "file:./b.el"

console.stdout.writeLine(leftGreeting())
console.stdout.writeLine(rightGreeting())
```

在同一目录运行 `el run main.els`。按模块初始化规则，预期输出如下。

```text
甲 看见 乙
乙 看见 甲
```

从 `main.els` 导入 `a.el` 时，先递归执行 `b.el`，建立 `rightName`，再回到 `a.el` 建立 `leftName`。入口对 `b.el` 的导入复用已经初始化的模块。两次调用都发生在双方初始化完毕之后。

!!! warning "常见坑：四个导入期的错误"
    - **写 `import *`。** EL 没有这个写法，按正则全量导入要写 `import /.*/ from "..."`。只依赖初始化时写 `import "file:./register.el"`。
    - **目录少 `index.el`。** 导入目录会报读不到，并在错误里给出它找的路径；补上 `index.el`，或把说明符写成完整文件名。
    - **把 `.els` 写进 import。** import 只认 `.el`；`.els` 只是入口约定，不改变语言语义，也不能被导入。
    - **把命名空间当值。** `m` 是编译期命名空间，不能保存、传递或比较；需要传递行为时传导出的函数或对象。

## 带走这三样

- 一个模块就是一个文件，只有 `export` 的名字对外可见；模块来源每进程只初始化一次。
- 名称导入按需激活。只想执行初始化就直接写 `import "来源"`。
- `package.eol` 的 `entry` 提供构建默认入口，`imports` 决定来源映射；`file:` 相对路径以模块文件为基准，目录自动找 `index.el`。

## 下一站：文件预处理

> 模块解决“代码怎么拆”，可同一份源码要按构建条件选择不同片段时，又该在哪一步动手？

- 主推进：[文件预处理](preprocessing.md)：在词法分析之前做条件编译、文本包含与来源信息注入。
- 想先练手：[命令行工具](../practice/cli-tool.md)：用模块和 `package.eol` 组织一个能跑的小项目。
