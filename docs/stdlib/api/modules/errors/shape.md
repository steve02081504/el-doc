# errors/shape.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/errors.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 集合和张量共享的形状错误 {#api-2cc7b00701d9c6334a03}

源码：`src/stdlib/errors/shape.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/errors/shape.el#L1)



## ShapeError {#api-534d6fc8f9645f123ace}

源码：`src/stdlib/errors/shape.el:29` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/errors/shape.el#L29)

表示集合的元素域、张量的形状或秩不满足操作要求。
operation 记录失败操作；actualShape 和 expectedShape 是出错时的形状副本。计数与轴字段在操作能确定相应信息时提供。

```el-signature
export @assign(mode: "copy") class ShapeError extends Error
```

### 示例：抛出形状错误

```el
throw ShapeError()
```
