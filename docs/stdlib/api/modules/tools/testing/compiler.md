# tools/testing/compiler.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/tools.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 编译夹具 {#api-3bdddcd69863e9b8252f}

源码：`src/stdlib/tools/testing/compiler.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/tools/testing/compiler.el#L1)

在测试上下文中编译指定源码入口并返回可供断言检查的结果。

## compileFixture {#api-e87d6eec10bbd8634566}

源码：`src/stdlib/tools/testing/compiler.el:22` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/tools/testing/compiler.el#L22)

在当前测试服务中编译夹具入口，并返回编译结果供 check.compiles 或 check.diagnostic 检查。

```el-signature
export fn compileFixture(entry: Text, target: Text = "", mode: FixtureMode = .Inherit, timeout: TimeDiff = 60s): FixtureResult
```

**返回类型**：[`FixtureResult`](../../../types.md#api-4460c63abebb03d31a8c)

**参数**：entry 夹具入口源码路径。

**参数**：target 留空时沿用当前测试目标。

**参数**：mode 默认沿用当前测试的编译模式。

**参数**：timeout 夹具编译的超时时间。

**返回值**：编译服务产生的结果。

**失败与异常**：入口为空、超时非正或缺少运行中的测试上下文时抛 TestConfigurationError。

### 示例：编译应当成功的夹具

```el
import { compileFixture } from "el:tools/testing/compiler.el"
let result = compileFixture("fixtures/valid.el")
check.compiles(result)
```
