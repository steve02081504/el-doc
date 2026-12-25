# mathematics/arithmetic/fin.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/mathematics.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 有界自然数索引 {#api-9258eab4a75d0042c32a}

源码：`src/stdlib/mathematics/arithmetic/fin.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/arithmetic/fin.el#L1)

定义严格小于上界 bound 的有限自然数细化类型 Fin。

## Fin {#api-d9c5996a7d37394642b8}

源码：`src/stdlib/mathematics/arithmetic/fin.el:17` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/arithmetic/fin.el#L17)

有界自然数类型：由满足 Lt(index, bound) 的自然数及其严格上界证据构成的细化类型。

```el-signature
export fn Fin(bound: Natural): Type(0)
```

**返回类型**：[`Type`](../../language/proofs.md#api-2c69e2f6858e85964893)(0)

### 示例：声明以自然数为上界的有界索引类型

```el
import { Fin } from "el:mathematics/arithmetic/fin.el"
import { Natural } from "el:mathematics/arithmetic/natural.el"
fn indexType(bound: Natural): type => Fin(bound)
```
