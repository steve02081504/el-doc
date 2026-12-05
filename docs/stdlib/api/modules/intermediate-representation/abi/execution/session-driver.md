# intermediate-representation/abi/execution/session-driver.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../../categories/intermediate-representation.md) · [模块索引](../../../../modules.md) · [符号索引](../../../../symbols.md)

## 解释器会话驱动 {#api-994048c9517d0d25afe4}

源码：`src/stdlib/intermediate-representation/abi/execution/session-driver.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/intermediate-representation/abi/execution/session-driver.el#L1)

管理解释器会话的执行、失败回执和退役。

## IrExecutionFailureLocation {#api-7088dd4b0b125909e047}

源码：`src/stdlib/intermediate-representation/abi/execution/session-driver.el:113` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/intermediate-representation/abi/execution/session-driver.el#L113)

解释器会话失败或调用回执中的 `diagnosticLocation`。存有文件名、从 1 开始的行列和单行区间长度。行列未知时为 0，执行点的长度为 0。

```el-signature
export @assign(mode: "copy") @readonly(fields: t) class IrExecutionFailureLocation
```

### 示例：构造一个诊断位置

```el
import { IrExecutionFailureLocation } from "el:intermediate-representation/abi/execution/index.el"
let position = IrExecutionFailureLocation("example.el", 3, 5, 2)
console.stdout.writeLine(position.file)
```
