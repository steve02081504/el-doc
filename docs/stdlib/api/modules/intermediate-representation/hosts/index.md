# intermediate-representation/hosts/index.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/intermediate-representation.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 外部执行宿主 {#api-afd19f49c8e8d2c0de36}

源码：`src/stdlib/intermediate-representation/hosts/index.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/intermediate-representation/hosts/index.el#L1)

宿主在进入 EL 用户模块前安装一次外部调用入口。不启动子进程，也不授予额外权限。

## HostKind {#api-1554be784c15476c66e9}

源码：`src/stdlib/intermediate-representation/hosts/index.el:13` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/intermediate-representation/hosts/index.el#L13)

标识调用宿主的种类；Native 表示直接使用原生入口。

```el-signature
export enum HostKind
```

### 示例：选择 JavaScript 调用宿主

```el
import { HostKind } from "el:intermediate-representation/hosts/"
const kind = HostKind.JavaScript
```

## ForeignHost {#api-d8c4028ec6d3bbf6880e}

源码：`src/stdlib/intermediate-representation/hosts/index.el:24` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/intermediate-representation/hosts/index.el#L24)

名称由调用库和宿主绑定约定；对象句柄只在创建它的宿主内有效。

```el-signature
export @assign(mode: "shared") @readonly(fields: t) class ForeignHost
```

### 示例：用已有的分派函数构造宿主描述

```el
import { ForeignHost } from "el:intermediate-representation/hosts/"
fn describeHost(dispatch: fn(Text, any[]): any): ForeignHost {
	return ForeignHost(.JavaScript, dispatch)
}
```

## installForeignHost {#api-da555f76f529f1195f07}

源码：`src/stdlib/intermediate-representation/hosts/index.el:45` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/intermediate-representation/hosts/index.el#L45)

只允许在宿主启动阶段、用户任务开始之前安装。Java 与 Kotlin 共用同一 JVM 调用约定。

```el-signature
export fn installForeignHost(kind: HostKind, invoke: fn(Text, any[]): any)
```

### 示例：在 JavaScript 宿主启动时接入分派函数

```el
import { installForeignHost } from "el:intermediate-representation/hosts/"
fn setupHost(dispatch: fn(Text, any[]): any) {
	installForeignHost(.JavaScript, dispatch)
}
```

## currentForeignHost {#api-97c4ac3404a77f661584}

源码：`src/stdlib/intermediate-representation/hosts/index.el:57` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/intermediate-representation/hosts/index.el#L57)

原生进程可以没有外部宿主；不根据操作系统或 PATH 猜测。

```el-signature
export fn currentForeignHost(): ForeignHost | nil_t
```

**返回类型**：[`ForeignHost`](index.md#api-d8c4028ec6d3bbf6880e) | [`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

### 示例：查询是否已安装外部宿主

```el
import { currentForeignHost } from "el:intermediate-representation/hosts/"
const installed = currentForeignHost() isnot nil_t
```
